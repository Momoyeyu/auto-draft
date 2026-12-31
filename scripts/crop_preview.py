#!/usr/bin/env python3
"""Trim pure-white padding from exported previews/screenshots (bottom-only by default).

Avoid `sips -c`: it crops around the center and can clip titles or add black borders.

Backend selection (--backend auto):
1. Pillow when installed (decode/save directly).
2. On macOS, fall back to built-in `sips` for JPEG <-> lossless BMP conversion while Python scans
   uncompressed rows (no JPEG codec logic here).

Usage:
  python3 crop_preview.py preview-raw.jpg -o preview.jpg
  python3 crop_preview.py preview-*-raw.jpg --out-dir ./cropped --suffix ""
"""

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

SIPS_FORMATS = {".jpg": "jpeg", ".jpeg": "jpeg", ".png": "png", ".tif": "tiff", ".tiff": "tiff", ".bmp": "bmp"}


def compute_crop_box(width, height, bbox, edges, margin):
    left, top, right, bottom = bbox
    new_left = max(0, left - margin) if edges == "all" else 0
    new_top = max(0, top - margin) if edges == "all" else 0
    new_right = min(width, right + margin) if edges == "all" else width
    new_bottom = min(height, bottom + margin)
    return new_left, new_top, new_right, new_bottom


def has_pillow():
    try:
        import PIL.Image  # noqa: F401
        return True
    except ImportError:
        return False


def has_sips():
    return shutil.which("sips") is not None


def pick_backend(requested):
    if requested == "pillow":
        if not has_pillow():
            raise RuntimeError("Pillow is not installed: run `python3 -m pip install Pillow`, or use --backend sips on macOS")
        return "pillow"
    if requested == "sips":
        if not has_sips():
            raise RuntimeError("sips not found (bundled with macOS); install Pillow and use --backend pillow")
        return "sips"
    if has_pillow():
        return "pillow"
    if has_sips():
        return "sips"
    raise RuntimeError("cropping needs Pillow (`python3 -m pip install Pillow`) or macOS sips")


def crop_with_pillow(src, dst, edges, margin, threshold, quality):
    from PIL import Image, ImageChops

    with Image.open(src) as img:
        rgb = img.convert("RGB")
        width, height = rgb.size
        r, g, b = rgb.split()
        min_channel = ImageChops.darker(ImageChops.darker(r, g), b)
        mask = min_channel.point(lambda v: 255 if v < threshold else 0)
        bbox = mask.getbbox()
        if bbox is None:
            if src.resolve() != dst.resolve():
                shutil.copyfile(src, dst)
            return {"width": width, "height": height, "new_width": width, "new_height": height, "all_blank": True}
        box = compute_crop_box(width, height, bbox, edges, margin)
        cropped = rgb.crop(box)
        save_kwargs = {}
        if dst.suffix.lower() in (".jpg", ".jpeg"):
            save_kwargs = {"quality": quality, "subsampling": 0}
        cropped.save(dst, **save_kwargs)
        return {
            "width": width,
            "height": height,
            "new_width": box[2] - box[0],
            "new_height": box[3] - box[1],
            "all_blank": False,
        }


def read_bmp(path):
    data = Path(path).read_bytes()
    if data[:2] != b"BM":
        raise RuntimeError("sips output is not a valid BMP")
    offset = struct.unpack_from("<I", data, 10)[0]
    width, raw_height = struct.unpack_from("<ii", data, 18)
    bpp = struct.unpack_from("<H", data, 28)[0]
    compression = struct.unpack_from("<I", data, 30)[0]
    if bpp not in (24, 32) or compression != 0:
        raise RuntimeError(f"unsupported BMP format: bpp={bpp}, compression={compression}")
    top_down = raw_height < 0
    height = abs(raw_height)
    row_size = ((bpp * width + 31) // 32) * 4
    rows = []
    for y in range(height):
        src_y = y if top_down else height - 1 - y
        start = offset + src_y * row_size
        rows.append(data[start:start + row_size])
    return width, height, bpp, row_size, rows


def write_bmp(path, width, bpp, row_size, rows):
    height = len(rows)
    image_size = row_size * height
    offset = 54
    header = bytearray(offset)
    header[0:2] = b"BM"
    struct.pack_into("<I", header, 2, offset + image_size)
    struct.pack_into("<I", header, 10, offset)
    struct.pack_into("<IiiHHIIiiII", header, 14, 40, width, -height, 1, bpp, 0, image_size, 2835, 2835, 0, 0)
    with open(path, "wb") as fh:
        fh.write(header)
        for row in rows:
            fh.write(row)


def bmp_row_is_blank(row, width, step, threshold):
    data = row[:width * step]
    if step == 3:
        return min(data) >= threshold
    return min(data[0::4]) >= threshold and min(data[1::4]) >= threshold and min(data[2::4]) >= threshold


def bmp_content_bbox(width, height, step, rows, threshold, edges):
    row_blank = [bmp_row_is_blank(row, width, step, threshold) for row in rows]
    content_rows = [y for y, blank in enumerate(row_blank) if not blank]
    if not content_rows:
        return None
    top, bottom = content_rows[0], content_rows[-1] + 1
    if edges == "bottom":
        return 0, 0, width, bottom
    left = 0
    while left < width and all(min(rows[y][left * step:left * step + 3]) >= threshold for y in range(top, bottom)):
        left += 1
    right = width
    while right > left and all(min(rows[y][(right - 1) * step:(right - 1) * step + 3]) >= threshold for y in range(top, bottom)):
        right -= 1
    return left, top, right, bottom


def run_sips(args):
    subprocess.run(["sips", *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def crop_with_sips(src, dst, edges, margin, threshold, quality):
    with tempfile.TemporaryDirectory(prefix="crop-preview-") as tmp:
        tmp_in = Path(tmp) / "in.bmp"
        tmp_out = Path(tmp) / "out.bmp"
        run_sips(["-s", "format", "bmp", str(src), "--out", str(tmp_in)])
        width, height, bpp, row_size, rows = read_bmp(tmp_in)
        step = bpp // 8
        bbox = bmp_content_bbox(width, height, step, rows, threshold, edges)
        if bbox is None:
            if src.resolve() != dst.resolve():
                shutil.copyfile(src, dst)
            return {"width": width, "height": height, "new_width": width, "new_height": height, "all_blank": True}
        left, top, right, bottom = compute_crop_box(width, height, bbox, edges, margin)
        if left == 0 and right == width:
            cropped_rows = rows[top:bottom]
            out_w = width
        else:
            cropped_rows = [r[left * step:right * step] for r in rows[top:bottom]]
            out_w = right - left
            if bpp == 24 and (out_w * 3) % 4:
                pad = b"\x00" * (4 - (out_w * 3) % 4)
                cropped_rows = [r + pad for r in cropped_rows]
            row_size = len(cropped_rows[0])
        write_bmp(tmp_out, out_w, bpp, row_size, cropped_rows)
        out_format = SIPS_FORMATS.get(dst.suffix.lower(), "jpeg")
        sips_args = ["-s", "format", out_format]
        if out_format == "jpeg":
            sips_args += ["-s", "formatOptions", str(quality)]
        run_sips([*sips_args, str(tmp_out), "--out", str(dst)])
        return {
            "width": width,
            "height": height,
            "new_width": out_w,
            "new_height": bottom - top,
            "all_blank": False,
        }


def resolve_output(src, args, multi):
    if args.in_place:
        return src
    if args.output:
        if multi:
            raise RuntimeError("-o/--output accepts a single input; use --out-dir for batches")
        return Path(args.output)
    out_dir = Path(args.out_dir) if args.out_dir else src.parent
    suffix = args.suffix
    ext = src.suffix if src.suffix.lower() in SIPS_FORMATS else ".jpg"
    if not out_dir.exists():
        out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / f"{src.stem}{suffix}{ext}"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Trim pure-white padding from exported previews/screenshots (Pillow or macOS sips)")
    parser.add_argument("inputs", nargs="+", help="input image paths (one or many)")
    parser.add_argument("-o", "--output", help="output path for a single input (.jpg or .png)")
    parser.add_argument("--out-dir", help="batch output directory (default: same as input)")
    parser.add_argument("--suffix", default="-cropped", help="filename suffix for batch output (default -cropped; may be empty)")
    parser.add_argument("--in-place", action="store_true", help="overwrite input files in place (keep originals first)")
    parser.add_argument("--edges", choices=("bottom", "all"), default="bottom", help="bottom: trim bottom padding (default); all: trim all edges")
    parser.add_argument("--margin", type=int, default=24, help="white margin kept around content in px (default 24)")
    parser.add_argument("--threshold", type=int, default=248, help="min channel value treated as pure white, 0-255 (default 248)")
    parser.add_argument("--quality", type=int, default=92, help="JPEG quality (default 92)")
    parser.add_argument("--backend", choices=("auto", "pillow", "sips"), default="auto", help="image backend (default auto)")
    parser.add_argument("--json", action="store_true", help="emit JSON results")
    args = parser.parse_args(argv)

    try:
        backend = pick_backend(args.backend)
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    cropper = crop_with_pillow if backend == "pillow" else crop_with_sips
    results = []
    multi = len(args.inputs) > 1
    for item in args.inputs:
        src = Path(item)
        if not src.is_file():
            print(f"error: input file not found: {src}", file=sys.stderr)
            return 1
        try:
            dst = resolve_output(src, args, multi)
            info = cropper(src, dst, args.edges, args.margin, args.threshold, args.quality)
        except (RuntimeError, subprocess.CalledProcessError, OSError) as exc:
            print(f"error: failed on {src}: {exc}", file=sys.stderr)
            return 1
        record = {"input": str(src), "output": str(dst), "backend": backend, **info}
        results.append(record)
        if not args.json:
            if info["all_blank"]:
                print(f"{src} -> {dst}: blank image, not cropped (backend={backend})")
            else:
                cut_bottom = info["height"] - info["new_height"]
                print(
                    f"{src} -> {dst}: {info['width']}x{info['height']} -> {info['new_width']}x{info['new_height']}"
                    f" (trimmed {cut_bottom}px bottom, backend={backend})"
                )
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
