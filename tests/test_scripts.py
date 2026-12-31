import contextlib
import importlib.util
import io
import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check_doc = load_module("check_doc", ROOT / "scripts" / "check_doc.py")
crop_preview = load_module("crop_preview", ROOT / "scripts" / "crop_preview.py")


def make_svg(panel_titles, extra="", viewbox="0 0 1440 800"):
    texts = "\n".join(f'<text x="40" y="98" font-size="14">{t}</text>' for t in panel_titles)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}">\n{texts}\n{extra}\n</svg>\n'


def write_test_bmp(path, width, height, content_box):
    """写 24 位未压缩白底 BMP，在 content_box=(x0,y0,x1,y1) 内填深灰。"""
    x0, y0, x1, y1 = content_box if content_box else (0, 0, 0, 0)
    row_size = ((24 * width + 31) // 32) * 4
    pad = b"\x00" * (row_size - width * 3)
    rows = []
    for y in range(height):
        row = bytearray()
        for x in range(width):
            if x0 <= x < x1 and y0 <= y < y1:
                row += bytes((40, 40, 40))
            else:
                row += bytes((255, 255, 255))
        rows.append(bytes(row) + pad)
    crop_preview.write_bmp(path, width, 24, row_size, rows)


def bmp_size(path):
    width, height, _, _, _ = crop_preview.read_bmp(path)
    return width, height


CLEAN_DOC = """<title>示例产品需求文档</title>

<callout emoji="⚡">
**TL;DR**
- **解决什么**：打通桌面发起、云端执行到手机审批的闭环。
- **核心判断**：首帧前用胶囊挂起；追加消息统一走服务端队列。
- **待拍板**：通知唤起后的已读时机等 2 项。
</callout>

# 用户旅程与高保真原型

## 时刻 1：快捷发起

按下快捷键后展开输入框，拖入文件即可发送。本期支持桌面端，后续版本扩展到移动端。

<whiteboard token="tok_board_1"></whiteboard>

| 分屏状态 | 触发条件 | 上屏表现 |
|-|-|-|
| **① 选择目标** | 唤起输入框 | 显示目标设备胶囊 |
| **② 首帧等待** | 点击发送 | 底部胶囊显示「排队 \\| 1 条」 |

## 时刻 2：后台完成

任务完成后发送系统横幅，点击唤起主窗。

<whiteboard token="tok_board_2"></whiteboard>
<whiteboard token="tok_board_3"></whiteboard>

| 分屏状态 | 触发条件 | 上屏表现 |
|-|-|-|
| **① macOS 横幅** | 后台完成 | 右上角横幅 |
| **② 点击气泡前** | 挂件置顶 | 气泡浮于主窗之上 |
| **③ 点击气泡后** | 唤起主窗 | 主窗压过气泡左侧 |
"""

CLEAN_XML = """<title>录音整理入口优化 · 问题复盘</title>
<callout emoji="💡"><p><b>结论</b>：延迟来自状态回调丢失，已在监听层补齐重订阅。</p></callout>
<h1>现象与影响</h1>
<p>录制结束后面板停留在「整理中」，需切回页面才刷新。</p>
<whiteboard type="mermaid">sequenceDiagram
  participant UI as 面板
  participant Svc as 监听服务
  Svc--&gt;&gt;UI: 断开未重订阅
  Note over UI: 卡在整理中
</whiteboard>
<h1>根因</h1>
<p>会话恢复时未重新注册状态监听，修复点为 <code>AudioSessionService</code> 的重订阅入口。</p>
<whiteboard type="svg" path="@/abs/fix-flow.svg"></whiteboard>
<p>仅作示意；异常文案以 UIUX 为准。</p>
<h1>修复与验证</h1>
<ul><li>一期场景已补齐重订阅，单测覆盖断线重连。</li></ul>
<h1>代码定位</h1>
<table><tr><th>模块</th><th>符号</th></tr><tr><td>录音服务</td><td><code>AudioSessionService.resubscribe</code></td></tr></table>
"""


class CheckDocTest(unittest.TestCase):
    def run_check(self, args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = check_doc.main(args)
        return code, buf.getvalue()

    def run_check_json(self, args):
        code, out = self.run_check([*args, "--json"])
        return code, json.loads(out)

    def write(self, tmp, name, text):
        p = Path(tmp) / name
        p.write_text(text, encoding="utf-8")
        return str(p)

    def block_checks(self, report):
        return {f["check"] for f in report["findings"] if f["severity"] == "block"}

    def test_clean_xml_passes_without_tldr_stage_or_disclaimer_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.xml", CLEAN_XML)
            code, report = self.run_check_json([doc, "--type", "bugfix"])
            self.assertEqual(code, 0, report)
            self.assertEqual(report["blocks"], 0)
            self.assertEqual(report["format"], "xml")
            info_checks = {f["check"] for f in report["findings"] if f["severity"] == "info"}
            self.assertIn("honesty_note", info_checks)

    def test_missing_tldr_is_not_a_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.md", "# 正文\n\n没有摘要，也提到一期与首版，直接写结论。\n")
            code, report = self.run_check_json([doc])
            self.assertEqual(code, 0, report)
            self.assertEqual(report["blocks"], 0)
            code, report = self.run_check_json([doc, "--canonical-stage", "本期"])
            self.assertEqual(code, 0, report)
            self.assertIn("stage_terms", {f["check"] for f in report["findings"] if f["severity"] == "warn"})

    def test_panel_alignment_with_multi_board_md_doc(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.md", CLEAN_DOC)
            s1 = self.write(tmp, "b1.svg", make_svg(["① 选设备", "② 5s 胶囊", "③"]))
            s2 = self.write(tmp, "b2.svg", make_svg(["① macOS 横幅"]))
            s3 = self.write(tmp, "b3.svg", make_svg(["② 点击前", "③ 点击后"]))
            code, report = self.run_check_json([doc, "--svg", s1, "tok_board_2=" + s2, s3])
            self.assertEqual(report["blocks"], 0, report["findings"])
            self.assertEqual([len(t["labels"]) for t in report["metrics"]["panel_tables"]], [2, 3])

    def test_sub_split_labels_align_with_single_board(self):
        doc_text = CLEAN_DOC.replace(
            "| **① 选择目标** | 唤起输入框 | 显示目标设备胶囊 |\n| **② 首帧等待** | 点击发送 | 底部胶囊显示「排队 \\| 1 条」 |",
            "| **①-a 流式回复** | 生成中 | 逐字输出 |\n| **①-b 追加入队** | 点击排队 | 进入队列 |\n| **② 稍后时刻** | 队首锁定 | 显示发送中 |",
        )
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.md", doc_text)
            s1 = self.write(tmp, "b1.svg", make_svg(["① 流式与排队", "② 稍后时刻"]))
            code, report = self.run_check_json([doc, "--svg", "tok_board_1=" + s1])
            self.assertEqual(report["blocks"], 0, report["findings"])
            self.assertEqual(report["metrics"]["panel_tables"][0]["labels"], ["①-a", "①-b", "②"])

    def test_fetch_json_and_stdin_input(self):
        payload = json.dumps({"ok": True, "data": {"document": {"content": CLEAN_XML}}})
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "fetch.json", payload)
            code, report = self.run_check_json([doc])
            self.assertEqual(code, 0, report)
        old_stdin = sys.stdin
        try:
            sys.stdin = io.StringIO(CLEAN_XML)
            code, report = self.run_check_json(["-"])
            self.assertEqual(code, 0, report)
        finally:
            sys.stdin = old_stdin

    def test_bad_xml_flags_blocks_and_warns(self):
        bad_xml = """<title>问题文档</title>
<callout emoji="💡"><p>结论</p><callout emoji="📌"><p>嵌套</p></callout></callout>
<callout emoji="📌"><p>声明</p><p>内容由 AI 生成（AIGC），请谨慎甄别。</p></callout>
<h1>一、现象</h1>
<h3>跳级小节</h3>
<p>按上次讨论修改：TODO 补充；外部同步版不含细节。</p>
<p>按最新代码，修复在 src/audio/session.ts:142 与 listener.go:88，commit 见 9f3a1b2c 与 7e1d4c5a 以及 2a8b6c1d。</p>
<p>图 2 · 时序总览</p>
<p>如图 1 与图 2 所示。</p>
<ul><li><ul><li><ul><li>三层嵌套</li></ul></li></ul></li></ul>
<pre lang="js" caption="&#xA;">const x = 1;</pre>
<p>外层（内层（更深）说明）。外层（内层（更深）说明）。</p>
<whiteboard type="mermaid">flowchart LR
  A --&gt; B
</whiteboard>
<whiteboard type="svg" path="@/abs/x.svg"/>
"""
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "bad.xml", bad_xml)
            code, report = self.run_check_json([doc, "--type", "bugfix"])
            self.assertEqual(code, 1)
            blocks = self.block_checks(report)
            for expected in ("callout_structure", "meta_commentary", "heading_numbering", "figure_numbering", "list_depth", "whiteboard_syntax"):
                self.assertIn(expected, blocks, f"missing {expected}: {report['findings']}")
            warn_checks = {f["check"] for f in report["findings"] if f["severity"] == "warn"}
            for expected in ("prose_refs", "pre_format", "nested_parens", "heading_levels"):
                self.assertIn(expected, warn_checks, f"missing {expected}")
            info_checks = {f["check"] for f in report["findings"] if f["severity"] == "info"}
            self.assertNotIn("honesty_note", blocks)

    def test_secrecy_ascii_and_svg_rules(self):
        bad_md = """# 测试记录

见 192.168.1.10 与 ssh root@build-host，路径 /Users/alice/work，密钥 sk-abcdefghijklmnop，password=SuperSecret123，代号 FalconTeam，联调泳道 LaneAlpha99，验证码 482913，手机 13612345678。

```text
+-----------+
|  灰框原型  |
+-----------+
```

| 分屏状态 | 触发条件 |
|-|-|
| **① 正常** | 条件 |
| **②③ 合并行** | 条件 |
| **⑤ 跳号行** | 条件 |
"""
        tree_md = """# 目录说明

```text
src/
├── audio/
│   └── session.ts
└── ui/
    └── panel.tsx
```
"""
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "bad.md", bad_md)
            tree = self.write(tmp, "tree.md", tree_md)
            deny = self.write(tmp, "deny.txt", "# 注释\nFalconTeam\nLaneAlpha99\n")
            svg = self.write(tmp, "a.svg", make_svg(["① 正常", "图 2 流程"], extra='<clipPath id="c"/><text>按 ⌘ 📎</text>'))
            mmd = self.write(tmp, "b.mmd", "flowchart LR\n  A[图 3 概览] --> B\n")
            code, report = self.run_check_json([doc, "--deny-file", deny, "--svg", svg, "--diagram", mmd])
            self.assertEqual(code, 1)
            blocks = self.block_checks(report)
            for expected in ("secrecy", "ascii_art", "panel_alignment", "svg_lint", "baked_fig_number"):
                self.assertIn(expected, blocks, f"missing {expected}")
            msgs = "\n".join(f["message"] for f in report["findings"])
            self.assertIn("FalconTeam", msgs)
            self.assertIn("LaneAlpha99", msgs)
            code_t, rep_t = self.run_check_json([tree])
            self.assertNotIn("ascii_art", self.block_checks(rep_t), rep_t)

    def test_placeholders_and_loopback_do_not_fail(self):
        doc_text = CLEAN_XML + "<p>配置示例：token=&lt;doc-token&gt;，password=xxx，路径 /Users/&lt;name&gt;/draft，本地服务 127.0.0.1。</p>\n"
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.xml", doc_text)
            code, report = self.run_check_json([doc, "--type", "bugfix"])
            self.assertEqual(code, 0, report)
            self.assertEqual(report["metrics"]["secrecy_hits"], 0)
            code_strict, _ = self.run_check_json([doc, "--type", "bugfix", "--strict"])
            self.assertEqual(code_strict, 1)

    def test_malformed_xml_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "broken.xml", "<title>x</title><h1>标题</h1><p>未闭合")
            code, report = self.run_check_json([doc])
            self.assertEqual(code, 1)
            self.assertIn("xml_parse", self.block_checks(report))

    def test_mermaid_br_and_markdown_bold_residue_warn(self):
        doc_text = CLEAN_XML + (
            '<whiteboard type="mermaid">flowchart LR\n  A["节点<br/>换行"] --&gt; B\n</whiteboard>\n'
            "<p>修复**重订阅逻辑**后观察匹配 <code>src/**/*.ts</code>，普通段落也写 src/**/x.ts 与 a/b。</p>\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            doc = self.write(tmp, "doc.xml", doc_text)
            code, report = self.run_check_json([doc, "--type", "bugfix"])
            self.assertEqual(code, 0, report)
            warns = [f for f in report["findings"] if f["severity"] == "warn"]
            self.assertTrue(any("degrade" in f["message"] for f in warns), warns)
            bold_hits = [f for f in warns if "Markdown bold residue" in f["message"]]
            self.assertEqual(len(bold_hits), 1, warns)

    def test_english_markdown_checks_and_title_normalization(self):
        good = (
            "# fix: stale listener drops updates\n\n"
            "## Symptoms\n\nThe panel stops updating after resume while the service stays alive.\n\n"
            "> [!NOTE]\n> Root cause: resume path skips re-subscription on `AudioSessionService` (illustrative data).\n\n"
            "## Diagnosis\n\n"
            "- **Cause:** session resume re-opens the stream before listeners bind, so early events drop silently without retry.\n"
            "- **Guardrail:** fail-closed check aborts stale epochs before dispatch reaches the executor queue on the device.\n\n"
            "**Fig. 1** · Resume order before and after the guard\n\nFig. 1 shows the gate placement.\n"
        )
        bad = (
            "# Draft\n\n## 1. Symptoms\n\n"
            "> [!TIP]\n> As you requested, we updated the flow. AI-generated content: please review carefully. "
            "Feel free to comment. TODO wire up.\n\n"
            "Verification code: 482913\n\nFig. 2 · Flow\n"
        )
        svg = make_svg(["① Before", "Figure 3 after"])
        with tempfile.TemporaryDirectory() as tmp:
            g = self.write(tmp, "good.md", good)
            _, rep = self.run_check_json([g, "--type", "bugfix"])
            self.assertEqual(rep["blocks"], 0, rep["findings"])
            self.assertEqual(rep["metrics"]["callouts"], 1)
            self.assertEqual(rep["metrics"]["headings"]["h1"], 2)
            self.assertEqual(rep["metrics"]["fig_captions"], [1])
            self.assertNotIn("fat_list", {f["check"] for f in rep["findings"]})
            self.assertIn("honesty_note", {f["check"] for f in rep["findings"]})

            b = self.write(tmp, "bad.md", bad)
            s = self.write(tmp, "bad.svg", svg)
            code, brep = self.run_check_json([b, "--diagram", s])
            self.assertEqual(code, 1)
            checks = {f["check"] for f in brep["findings"] if f["severity"] in ("block", "warn")}
            for expected in ("heading_numbering", "meta_commentary", "figure_numbering", "secrecy", "baked_fig_number"):
                self.assertIn(expected, checks, brep["findings"])

    def test_all_type_skeletons_pass(self):
        import re
        for f in sorted((ROOT / "references" / "types").glob("*.md")):
            text = f.read_text(encoding="utf-8")
            blocks = re.findall(r"(?m)^(`{3,4})markdown\n(.*?)^\1\s*$", text, re.DOTALL | re.MULTILINE)
            self.assertTrue(blocks, f"{f.name}: missing Markdown skeleton")
            fence, skeleton = blocks[-1]
            if "```mermaid" in skeleton:
                self.assertEqual(len(fence), 4, f"{f.name}: 3-backtick fence wraps mermaid")
            self.assertGreaterEqual(len(re.findall(r"(?m)^## ", skeleton)), 1, f"{f.name}: skeleton lacks sections")
            self.assertIsNone(re.search(r"[一-鿿]", skeleton), f"{f.name}: skeleton should be English")
            with tempfile.TemporaryDirectory() as tmp:
                doc = self.write(tmp, f"{f.stem}.md", skeleton)
                code, report = self.run_check_json([doc, "--type", f.stem])
                self.assertEqual(report["format"], "markdown", f"{f.stem}")
                self.assertEqual(report["blocks"], 0, f"{f.stem}: {report['findings']}")


class CropPreviewTest(unittest.TestCase):
    def test_compute_crop_box(self):
        self.assertEqual(crop_preview.compute_crop_box(2560, 2560, (40, 0, 1400, 2306), "bottom", 24), (0, 0, 2560, 2330))
        self.assertEqual(crop_preview.compute_crop_box(2560, 2560, (40, 10, 1400, 2550), "all", 24), (16, 0, 1424, 2560))

    def test_crop_bottom_and_all_blank_pillow(self):
        if not crop_preview.has_pillow():
            self.skipTest("Pillow 未安装")
        from PIL import Image

        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "in.bmp"
            dst = Path(tmp) / "out.jpg"
            write_test_bmp(src, 200, 200, (0, 0, 200, 120))
            info = crop_preview.crop_with_pillow(src, dst, "bottom", 24, 248, 92)
            self.assertEqual((info["new_width"], info["new_height"]), (200, 144))
            with Image.open(dst) as img:
                self.assertEqual(img.size, (200, 144))

            blank_src = Path(tmp) / "blank.bmp"
            blank_dst = Path(tmp) / "blank-out.bmp"
            write_test_bmp(blank_src, 64, 64, None)
            info = crop_preview.crop_with_pillow(blank_src, blank_dst, "bottom", 24, 248, 92)
            self.assertTrue(info["all_blank"])
            self.assertEqual(info["new_height"], 64)

    def test_crop_bottom_and_all_edges_sips(self):
        if not crop_preview.has_sips():
            self.skipTest("非 macOS，无 sips")
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "in.bmp"
            dst = Path(tmp) / "out.jpg"
            write_test_bmp(src, 200, 200, (0, 0, 200, 120))
            info = crop_preview.crop_with_sips(src, dst, "bottom", 24, 248, 92)
            self.assertEqual((info["new_width"], info["new_height"]), (200, 144))
            probe = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(dst)], check=True, capture_output=True, text=True).stdout
            self.assertIn("pixelWidth: 200", probe)
            self.assertIn("pixelHeight: 144", probe)

            src_all = Path(tmp) / "inset.bmp"
            dst_all = Path(tmp) / "inset-out.bmp"
            write_test_bmp(src_all, 200, 200, (50, 30, 150, 120))
            info_all = crop_preview.crop_with_sips(src_all, dst_all, "all", 10, 248, 92)
            self.assertEqual((info_all["new_width"], info_all["new_height"]), (120, 110))
            self.assertEqual(bmp_size(dst_all), (120, 110))

    def test_cli_refuses_output_for_batch(self):
        if not (crop_preview.has_pillow() or crop_preview.has_sips()):
            self.skipTest("无可用图像后端")
        with tempfile.TemporaryDirectory() as tmp:
            a = Path(tmp) / "a.bmp"
            b = Path(tmp) / "b.bmp"
            write_test_bmp(a, 20, 20, (0, 0, 20, 10))
            write_test_bmp(b, 20, 20, (0, 0, 20, 10))
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                code = crop_preview.main([str(a), str(b), "-o", str(Path(tmp) / "x.jpg")])
            self.assertEqual(code, 1)
            self.assertIn("--out-dir", err.getvalue())


if __name__ == "__main__":
    unittest.main()
