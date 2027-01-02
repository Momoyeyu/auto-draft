# High-Fidelity Interface Prototype Figures

Read when a PRD or interaction design calls for **interface prototype figures** (SVG). For when and how many to include, see [types/feature-prd.md](types/feature-prd.md). This spec is tool-independent: embed or import the SVG according to the target medium, and check rendering against §Checks.

## Reference priority

1. Target product's frontend design tokens and base components (Button, Input, Dialog, Toast — colors, heights, radii from source code).
2. Existing product screens.
3. Implementation screenshots.
4. Design files (e.g. Figma).
5. Product's established visual language.

Draw UI as it actually looks: components from the real library placed inside real containers, never gray boxes, text arrows, floating orphan cards, or emoji standing in for icons.

## Canvas and panel layout (reference grid)

- Root `<svg viewBox="0 0 1440 H" width="1440" height="H" font-family="'Noto Sans SC','PingFang SC',sans-serif">` (choose font stacks matching the document's script/locale), light neutral background (e.g. `#F3F4F6`), 40px outer margin, height hugging content (bottom element + 24–40px).
- Top title outside device frames: `Moment N · Scenario name` or a topic title (20px/600, unnumbered as "Fig. N"), plus a one-line subtitle (≤48 chars, free of implementation symbols).
- Panel grid from y=112: 2 panels at 660px (x=40/740); 3 at 426px (x=40/507/974); desktop+phone 940 + 260px. Wrap past 3 panels with 40px row gaps and repeated subtitles; label panels `① State name`, connect with subtle 20px arrows clear of borders.
- Organize body sections by screen ranges `01–04` (valid heading prefix); number panels continuously across figures for one moment (①② above, ③④ below), and use paired `①-a / ①-b` for stacked sub-states of one screen.

## Real containers and consistent semantics

- Draw inside true containers: desktop windows (title bar, macOS lights, sidebar status dots, thread, composer), overlays, phone frames (status bar, Dynamic Island/notch, safe areas), OS surfaces (banners, toasts, badge caps), floating widgets with plausible occlusion.
- One color/icon per semantic state across dots, bubbles, banners, and badges; one consistent cast of demo tasks, attachments, and device names throughout.
- Typography: titles 16/600, body 14, chips 12, badges 11 bold; monospace for commands/paths.
- **Device screens show final user-facing copy only** — design notes ("steals focus"), variable names, and error codes go in numbered callouts (16px circled badges + 1px leaders) with ≤3 bottom footnotes (≤28 chars each).

## Interaction invariants (approvals, deletes, sends, payments)

1. **Button order & consistency:** desktop horizontal rows put secondary/destructive left, primary right (or follow the component library); mobile stacks primary full-width on top. Copy/tables/figures agree on button labels, count, priority, and order; explain horizontal↔vertical mapping in one line when both appear.
2. **Accidental-activation guardrails:** Enter maps to the primary action; secondary actions take modified shortcuts (`Command`/`Ctrl + Enter`); Esc cancels/rejects. Cards popping up while the user types never steal focus (shortcuts activate after click/Tab focus), with a short post-focus grace window (~500ms) swallowing stray returns. Write shortcuts as ASCII text near controls, rules in outside annotations.
3. **Timeline & queue coherence:** panels advance in real time, naming later timestamps and prior completions; queues follow FIFO (head = in-flight/locked) with inclusion rules for counts stated; edit boxes match the selected queued item; adjacent moments chain without gaps.
4. **State-table parity:** when present, one row per panel, no merged/invented IDs; panel titles carry the panel's primary rule, edge cases live in footnotes/hint strips.
5. **Render compatibility & inspection:** text lives in `<text>` sized for CJK ≈ 1em, Latin ≈ 0.6em (bold wider) plus 15–20% headroom, connectors orthogonal. Restricted renderers mangle shortcut glyphs (`⌘ ⇧ ⌥ ↵ ⏎ ⌃ ⎋ ⇥ ⌫` → use `Enter`, `Esc`, `Command + Enter`), emoji/`✓ ✕` (use 1.5px vector paths), `<tspan>`/space runs (prefer separate `<text>` at explicit coordinates), `clipPath`/`mask`/`pattern` and complex filters (single `feDropShadow` only), and matrix/skew transforms (`translate`/`rotate`/`scale` only). Pre-check with `scripts/check_doc.py --svg ...`, then inspect every figure rendered on the target medium for overflow, collisions, tofu glyphs, collapsed spaces, whitespace, numbering parity, and button order — trimming padded exports with `scripts/crop_preview.py` where needed.
