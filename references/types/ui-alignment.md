# ui-alignment · UI / Visual Alignment Walkthrough

With design files (Figma), reference builds, and a test build in hand, checks **Design / Reference / Before / After** per scenario and records rulings and verification paths. Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

Answers three questions for design/PM reviewers, engineers, and QA: *where does it differ from design, who decided each tradeoff, and which build verifies it?* Typical triggers: toolbar/menu rework diffed against design, multi-entry control parity, recording rulings beyond design coverage, or proving removed menus are intentional with verification steps.

| Neighbor | Choose ui-alignment | Prefer neighbor |
|---|---|---|
| feature-prd | Design + build available for before/after review | Scoping new value/mechanisms |
| bugfix | Works functionally; visual/rendering fidelity gap | Defect root-cause & fix |
| decision-alignment | Visual rulings backed by captures | Product/protocol spec reconciliation |
| ops-status | One-off walkthrough delivery | Recurring multi-owner status board |

| Subtype | Profile | Skeleton |
|---|---|---|
| Visual walkthrough page | ~3k–4.5k chars, ~12+ comparison images, ~0 diagrams/tables | 6–7 H1 walkthrough chain |
| Format/module hub | Routes child pages by format/module | Just "Scope" + child links + one-line coverage note |

Single question to route: *is this doc verified by screenshot comparisons?* Zero-screenshot small upgrade tickets route to [feature-prd](feature-prd.md) (mini), even inside the same doc tree.

## 2. Title style

`feat: <module> ui alignment`, `<Domain> UI Alignment`, or a localized equivalent, uniform within a suite (e.g. `feat: pdf ui alignment`, `Artifact UI Alignment`). Tags rarely needed (leading `[draft]`/`[demo]` removed before sign-off; retired drafts fold into archives rather than title suffixes). No numbering or emoji/paren stacks.

## 3. Narrative skeleton (ordering, not slots)

```text
Opening "From …" source quote bar (upstream design/ask + half-sentence purpose) [subpage convention]
H1 Scope [required]: goal, entries/formats, exclusions, Figma/PRD links (may end section)
H1 Implementation overview [required]: shipped form & baseline — name "Current state" only for pre-change pain
H1 Visual comparison [required]: one lead-in fixing column order, builds, shared fixture, light/dark, red-box convention
  H2 Short scenario name [required] (H3 only across multiple entries: entry → component)
H1 Open questions [optional]: delete once resolved
H1 Judgments [required; fold for short pages]: H2 per ruling — verdict, attribution, rationale, reference capture (uniform "Judgments", not mixed "Decisions/Questions")
H1 Archive [optional]: collapsed retired drafts + comment links
H1 Testing [required]: single baseline/MR, build links, ordered edge cases & skip reasons
H1 Todo [required, closing]: top-level task boxes for remaining items (hub: "Coverage" section)
```

(H1–H3 follow common-rules §0.)

4–7 H1s (4–5 below ~2.5k; ~8 fragments 3k docs); H2 only for single formats. Hub: Scope → child links + one coverage line. No trailing mirrored references.

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| From bar | Upstream link/mention + half-sentence purpose | Bare "From", re-cited upstream in Scope, trailing blank |
| Scope | Goal, entries/formats, exclusions, links | PRD restatement, library versions as goals, meeting meta |
| Overview | Stack/form; pre-change pain only under "Current state" | Post-change state titled "Current state", repeated menu lists |
| Comparison | Conventions lead-in; per-H2 1–2-line verdict + baked comparison + short caption | Mismatched crops/zoom (one panel jumping to 1.0), missing prerequisites, captions echoing headers, long AI alt, mixed H2 prefixes |
| Open questions | Options + lean + impact (`[Product]`/`[Eng]`) | Empty placeholders ("no open items", "4/7 archived") |
| Judgments | Verdict + attribution (design-confirmed vs dev call) + rationale + capture; deferred items flagged | Dual labels, "implemented" stated as "design-confirmed", repeated menu shots |
| Archive | Explicit retirement, collapsed block with comment links | Retired items left open, filename collisions with live images |
| Testing | Baseline once, build links, action→expectation edges & skip scope/reasons | 380-char paragraphs, 3-deep parenthetical clauses, hash scatter, CI trivia, unexplained overlapping counts, "passed" + "to retest" together |
| Todo | Honest remaining items | Checked pending GUI/device items; objectless "confirm twice" |

## 5. Figure recipe & density

**Screenshots are primary evidence:** one baked comparison PNG per scenario carries the argument, brief prose states rulings/rationale/steps. Tables/callouts usually 0, mechanism diagrams normally 0 (≤1 for genuinely convoluted branches). Child pages always need images (hub exempt). Working density: **~3–6 images/1k chars** (typically 8–20/page).

| Trigger | Form & spec | Placement | Count |
|---|---|---|---|
| Layout/menu/style rework | Baked 3-column (Design/Before/After) or 4-column (+reference) PNG: uniform headers/subheaders, thin deep-red diff boxes, identical fixture & zoom | Comparison H2 | 3–6 single-entry; 6–12 multi-entry |
| Control rulings | Split comparison PNG | Judgment H2 | ≤1/dispute (0–10) |
| Motion/multi-frame flow | 2×2 contact sheet or mp4 | Judgment H2 | 0–2 each |
| Pre-change pain / retired | Tight red-boxed crop; retired shots named `archived-*` in archive | Overview/Archive | 0–3 / 0–2 |

Check each image's pixels support its section verdict (no missing tabs, obscuring subtitles, or shuffled order); keep crop/zoom/mode consistent (flag platform copy differences), avoid >6:1 strips, and keep figure-only assertions and baked numbers/outcomes out. Captions: 1–2-line lead-in + centered image + short caption on every comparison (`scenario · focus`, 10–30 chars, single line, no header echo); alt empty or ≤40 chars (never generated scene essays); no grid side-by-side raw shots; consecutive numbering only if used.

## 6. Tables, callouts, links, locators

- **Tables (0, ≤1):** split 200–380-char paragraphs into lists rather than wide tables; compact summary shape *Scenario | Default & trigger | Verification status*.
- **Callouts (normally 0):** opening From bar + `**Test steps:** …` lead-ins; at most one `WARNING` (≤120 chars) for blocking risk.
- **Links:** upstream once in From bar; design/PRD/reference links ending Scope (uncited only); clickable MR/build links in Testing.
- **Code/SHAs:** no locator table; narrative omits `file:line`/SHAs (commit appears once at comparison baseline or Testing); extensions/thresholds inline-code.

## 7. Length & formatting

2.2k–3.5k chars per single format/entry; 3k–4.5k multi-entry (watch term/list duplication); hub 100–200 chars with coverage note. Offload retired drafts/comments to collapsed archive, shared rules to hub, CI logs to links, formats to child pages. Items ≤80–100 chars, paragraphs ≤120 chars, ≤2 levels, ~short headings. Verdict format: `**Verdict:** … (design-confirmed)` (single tag); UI copy quoted, extensions/thresholds inline-code, units uniform (`1080px`); main clauses carry prerequisites; matched centering/scale; no tinted badges/@mentions.

## 8. Recommended shapes

1. **Standard walkthrough page:** From bar → scope (with exclusions) → overview → comparisons (uniform zoom/crop, captioned) → 7–10 attributed judgments with captures (deferred items open) → multi-platform builds + ~6 edge steps → honest todos.
2. **Multi-entry walkthrough:** entry H2 → component H3; collapsed archive with comment links; skip reasons & build hashes in Testing.
3. **Format/module hub:** Scope/Coverage headings + child links + one summary line, no empty blocks.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| All-checked todos / conflicting counts | "Both OSes verified" then "GUI pending", 6/6 checked; "7 items" vs "10 judgments" | Condition-separated results, unchecked pending, single authoritative count |
| Inconsistent composite specs | Zoom jumping to 1.0, mixed light/dark | Script compositing with fixed width/scale/fixture |
| Captures contradict verdicts | Missing controls, stale shots post-fix | Re-shoot after changes and verify per image |
| Hallucinated alt / header-echo captions | 200-char alt miscounting columns; copied headers | Short `scenario · focus` captions; empty/short alt |
| Misnamed sections / empty open slots / spec repeats | Post-change "Current state", empty open section, 5× menus, triple parens | Rename by content, drop empty sections, single source of truth, ordered lists |

## 10. Evidence & honesty specifics

1. Design-aligned claims carry version/commit-tagged comparisons; uncollected modes (dark mode) stay unchecked and pending.
2. "Unsupported capability" cites SDK/source; **implemented ≠ design-confirmed** (attribute rulings, linking comments).
3. Pass rates/hashes come from real runs; note skips and separate differing-scope counts; green CI ≠ GUI sign-off; label demo-workspace data.
4. Deferred items stay unchecked; engineering gaps (with completion conditions) separate from product questions (options + lean) when ≥3 mix.
5. Image claims traceable in text; unmeasured gains labeled estimated in text only. High redaction exposure: bottom-left/top-bar account & avatar, sidebar workspace names, real filenames — crop or mask deterministically and caption truthfully.

## 11. Markdown starter skeleton (single-format page)

Trim optional blocks (default: From bar, zero callouts/diagrams/tables); replace `〔…〕`.

```markdown
# feat: viewer-x ui alignment

> From [Upstream design spec](link) — 〔half-sentence purpose〕

> [!WARNING]
> **Boundary:** 〔optional, blocking risk only〕

## Scope

〔Goal, entry, exclusions — e.g. collapse viewer X toolbar to one tab row〕

## Implementation overview

〔Shipped form & baseline〕

## Visual comparison

〔One lead-in: column order, builds, fixture, red-box convention〕

### Default state

〔1–2-line verdict〕

![Default · compact pill](cmp-01.png)
*Default · compact pill*

## Judgments

### "Edit" hosts markup

**Verdict:** markup folds into the pill and restores on exit (design-confirmed).

- **Rationale:** 〔≤80 chars〕

## Testing

MR: [!663](https://example.com/mr/663) (baseline commit appears here once).

1. 〔action → expectation, e.g. narrow window `< 1080px`〕
2. Enter/exit markup and verify toolbar restores.

## Todo

- [x] Captures collected
- [ ] Windows GUI walkthrough
```
