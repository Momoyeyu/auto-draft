# Shared Rules Across Types

This layer applies to all 10 document types. Each type guide in `types/<slug>.md` adds its own skeleton, diagram recipe, length range, and failure patterns; where they overlap, this file governs.

See [ui-prototypes.md](ui-prototypes.md) for high-fidelity SVG interface prototypes and [workflow-and-prompting.md](workflow-and-prompting.md) for confirmation boundaries and collaboration. Length and density ranges below measure prose (excluding markup, code blocks, figures, and images) in **density units** — non-whitespace CJK/ideographic characters (1 unit each) plus ~1.6 units per Latin-script word (~0.6 words/unit) — and act as working ranges or review tripwires rather than quotas.

---

## 0. Expression Map: Markdown ↔ Rich-Text Platforms

Author structure and content around Markdown primitives; when delivering to a rich-text or online document platform, translate the carrier while keeping the same content and diagram semantics.

| Construct | Markdown (default) | Rich-text / online platforms |
|---|---|---|
| Title & sections | Page/file name holds the document title (optionally a leading `#`); sections start at `##` | Page title holds the document name; body starts at top-level sections — throughout this skill H1/H2/H3 denote document section levels regardless of whether a Markdown `#` title sits above them |
| Callout / highlight | GFM alerts: `> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`, `> [!CAUTION]`; or a bold-led blockquote | Native callout/highlight block with semantic color/icon |
| Diagrams | ` ```mermaid ` fences for sequences, state, flows, DAGs; exported SVG/PNG for layered architectures, timelines, and prototypes (keep sources alongside) | Export images where mermaid does not render; keep editable sources wherever a board/canvas imports graphics |
| Blockquote | `>` for external quotes and UI-walkthrough source bars | Native quote block — keep it for quotes and source bars, not headings |
| Lists & tasks | `-` / `1.` lists; `- [ ]` / `- [x]` task lists | Native lists and top-level checkboxes |
| Tables | GFM pipe tables, compact with clear headers | Native tables with explicit column widths, light header fill, top alignment |
| Doc references & links | `[descriptive anchor](url)` (relative links within one vault/repo) | Native document mentions for internal pages; anchored links for external sources |
| Inline & code blocks | `**bold**`, `` `code` ``, fenced blocks with language tag | Native bold, inline code, code blocks with language/caption (strip stray `**` when converting) |
| Captions | One short caption line adjacent to the image (e.g. `*Fig. 1 · Handshake flow after account switch*`) or an inline lead-in | Prefer native image captions; keep alt short or empty when captions are shown |

Rules below apply directly in Markdown terms (callouts, task lists, diagrams, etc.).

---

## 1. Quality Bar

- **Strong + clean.** A good document has real strengths — a diagram that explains the mechanism at a glance, evidence that settles an argument — and no glaring weaknesses for its audience (PM, designer, engineer, QA, decision-maker, trial user).
- **Defects sink good documents.** Documents that fail review often carry real strengths alongside one disqualifying flaw: slot-stuffed outlines, prose walls where a diagram belongs, process chatter mixed into the page, contradictory status, or unverified claims stated as verified.
- **Completeness is a floor, not the goal.** A checklist of TL;DR, comparison matrices, layered diagrams, and DAGs still fails when tables bloat, cells cram numbered lists, or figures are unreadable; a TL;DR block does not immunize the rest.
- **Judge structure, not word lists.** Domain words like "closed loop" read naturally when used precisely, and parenthesis counts, literal "TL;DR" headers, or code-block counts do not predict quality. Structural signals (§3) do.
- **One current truth.** Revision leaves a single live statement of every fact, decision, and status; superseded conclusions and stale items are removed or folded into a clearly labeled archive.

---

## 2. What Earns Space

### 2.1 High-value building blocks

| Block | What it gives the reader | Shape |
|---|---|---|
| One-sentence positioning (short callout) | Instant relevance check | 1–2 sentences stating the approach and its edge: *"Cross-member sharing sends redacted snapshots only; credentials never leave the device."* |
| Minimal loop diagram + one concrete example | Turns an abstraction into one turn of the wheel | 3–5 nodes around a center example and stop condition (e.g. observe → plan → act → read back; *"highlight the loss cell in the report; halt after 2 failed checks"*) |
| Causal / timeline mechanism diagram | Explains why it broke and at which step | 3–5 stages, each *trigger → state change → visible effect* |
| Isomorphic before/after pair | Shows only the delta | Same nodes/lifelines on both diagrams, changed edges highlighted; UI reviews use one baked 3–4 column comparison image |
| Measured bad case ↔ expected behavior | Grounds interaction details in real failures | One-line observation + one-line expectation, paired with an annotated screenshot or small diagram |
| Boundaries, when-not-to-use, explicit non-goals | Prevents over-generalization | Plain statements of excluded scope and scenarios, separating unit/injection checks from live runs |
| Enforceable safety rules | Makes authorization/execution designs trustworthy | One operational rule plus where it is enforced: *"Credentials never reach the model; provenance is recorded by the host."* |
| Honest status on unfinished/unverified work | Lets readers separate fact, plan, and to-do | Concrete scope: *"reproduced handle growth, run stopped before crash"*, *"8 prototype screens pending refresh"* |
| Boundary diagram with interfaces on edges | Makes ownership and calls unambiguous | Layered boxes with interface names on connectors and a tested-vs-pending legend |
| Question-led navigation table | Keeps deep material in child pages | Columns: *Question to answer \| Page \| What it covers* |

### 2.2 What to cut or convert

1. **Poster/card-wall overviews** that copy section summaries into dense grids: replace with a mechanism diagram that answers one question (e.g. serial vs streaming overlap timeline).
2. **Data-dump tables** (parameter catalogs, 6×7 matrices, "Table 1" headers, pasted `--help` output): keep tables for relationships, tradeoffs, and mappings; link parameter catalogs to the contract or appendix.
3. **Cross-section repetition and drift:** state each fact once, reference it elsewhere, and remove duplicate or empty sections rather than pointing at them.
4. **Chronicle updates and ID floods:** baseline hashes/IDs live in baseline/test rows; merge completed items out of open lists; summarize CI trivia as links.
5. **Unsupported claims:** pair claims like "cheap to integrate", "fully compatible", "works end-to-end", "much faster" with nearby data and measurement scope, or mark them clearly as estimates/inferences everywhere they appear — prose, diagrams, tables alike.
6. **Process and dialogue residue:** state outcomes objectively ("beta channel only") instead of quoting conversations ("as you asked", "per our last call", "added as requested") or personal access issues.
7. **Stale or retracted material in live sections:** rename sections to match their content (a "Current state" section describing the new build becomes "Implementation"), separate tested / untested / not-applicable, fold retired options into a dated archive (collapsible block where supported).
8. **Append-only updates:** revise the existing structure in place and delete superseded lines in the same edit.

---

## 3. Structural Slop Signals and Mandatory Cleanups

| Pattern | Signal | Fix |
|---|---|---|
| Bloated bullets | Crisp fix/engineering drafts average ~45–65 chars per item; padded ones run 110–180+ with many items ≥120 | One idea per item (aim ≤80–100 chars, review above 120): short label + one sentence, or split/promote to a diagram |
| Prose walls for relationships | Readable paragraphs average ~50–65 chars; 120+ char explainers in sequence stall readers | Break ≥3 parallel points into lists or a 2–4 column table; keep dense explainers to short bursts |
| Slogan/outline headings | Good engineering headings run 3–8 chars/tokens; 14–30 char "Mechanism 1: X and Y (plus…)" headings scan poorly | Short noun/verb headings; move qualifiers into the opening sentence; conversational headings only for hubs/intros |
| Bold inflation | Engineering docs highlight sparsely; hubs/cards lean bolder | Bold short labels and key terms (one or two per line); in hubs/cards bold the key claim of each item |
| Wide tables & overloaded cells | Cells ≥250 chars hide content | 3–4 columns (≤5), 3–8 rows, cells ≤120–180 chars (§5.2) |
| Figure–text drift | Missing/mismatched numbering, figure-only facts, figures duplicating adjacent text | No floor on figure count — zero figures is fine where text suffices; draw causal, interactive, and state-heavy mechanisms to §7.3 |

### 3.1 Targeted cleanups

- **AI-generation disclaimers:** drop only the disclaimer line/paragraph (commonly appended to the opening callout) and keep its substantive text.
- **Targeted phrase anchors** for guaranteed removal (maintained in `scripts/check_doc.py` across English and Chinese): AI-generation banners, human-review advisories, first-person access caveats, and external-copy footnotes. Recast personal-access notes as objective verification scope: *"Verified from the public binary and official docs; items marked [unverified] were not checked."*
- **Leave honest labels and domain prose intact:** illustrative-data notes ("sample data", "for illustration"), source attributions ("per official leaderboard"), failure-branch logic ("halt on capture failure"), and version-history logic ("revert to the previous directory") are substantive content.
- **Pleasantries:** convert "feel free to comment" tails into explicit open questions, or remove them; pick semantic callout icons rather than celebratory ones.

---

## 4. Headings, Depth, and Numbering

- **Document title vs section headings:** title conventions live in each type guide; body sections start at H1 (`##` when a Markdown `#` title sits above).
- **Depth:** H1 + H2 by default; reserve H3 for three kinds of parallel sets — OS/platforms, tools/APIs, UI parts/states. Keep one top level throughout the document (all-H2 is reserved for short product intros).
- **Auto-numbering:** let the renderer/platform number headings and ordered lists; write content headings directly (`Problem diagnosis`, not `2.1 Diagnosis`). Legal numeric prefixes: screen ranges (`01–04 Main flow`), feature indices (`1 · Adaptive endpointing`), leading years, appendix letters (`Appendix A`).
- **Wording:** name the content (never `Table 1` / `Figure 3` as headings), drop trailing periods and decorative emoji, keep parenthetical stacks out of headings. Keep section vocabulary uniform within a type (UI-alignment rulings always under "Judgments", one reference-section name per type).

---

## 5. Lists, Paragraphs, Tables, and Callouts-Adjacent Blocks

### 5.1 Lists and paragraphs

- One nesting level by default, two at most.
- Unordered lists hold parallel points and boundaries; ordered lists hold steps and reproduction sequences.
- Use lists/figures for steps and few branches, tables for multi-object comparisons over the same axes, and short bold-led lines (`**Trigger:** …`) for small groups of labeled facts.

### 5.2 Tables

- **Size:** 3–4 columns (2 or 5 fine), 3–8 rows; split or move to appendix past ~10 rows; audit above 5 columns. Raw wide datasets belong in data appendices alongside a compact conclusion table or chart in the body.
- **Cells:** ≤120–180 chars excluding whitespace (review at ≥250); write single-line cell prose rather than nested lists or long `<br/>` chains (≤3 per cell); no merged cells.
- **Format:** GFM pipe tables in Markdown (no "Table N" title); explicit widths, light headers, and top alignment on rich-text platforms.
- **Opening KV block:** a compact 4×2 key/value block for upstream sources and baseline helps spec/Context documents; use only where it fixes a shared baseline.
- **Reusable shapes:** *Item | Core rule & boundary*; *Scenario | Pass criteria* (+ short status column); *Stage | Mechanism flaw | Direct impact*; *Module | Before | After* (split columns instead of `<br/>` lists).

### 5.3 Blockquotes, rules, columns, tasks

- **Blockquotes:** external quotes and UI-walkthrough source bars; state MR/baseline info in test/baseline sections, not quote bars.
- **Horizontal rules:** unnecessary below ~5k chars; reserve for major divisions in longer documents.
- **Side-by-side layouts:** ≤1 group of 2–3 parallel columns for mutually exclusive contrasts (strengths vs limits, option A vs B); bake visual comparisons into a single comparison image rather than placing raw screenshots side by side; use tables instead of raw HTML layouts in Markdown.
- **Task lists (`- [ ]`):** top-level items only; keep checkbox state aligned with prose (checked items are not described as "pending retest"; completion does not substitute for acceptance); remove or archive obsolete items explicitly.

---

## 6. Callouts, References, Captions, and Code

### 6.1 Callouts

Zero callouts is a normal document; UI reviews usually use none. Callouts hold short paragraphs and lists only (tables and nested layouts live in the body), typically 40–260 chars, splitting back into body text above ~400.

| Role | Markdown alert | Notes |
|---|---|---|
| Positioning / key conclusion (bugfix may use 🐛) | `NOTE` / `TIP` | 1–2 crisp sentences |
| Goals & scope | `NOTE` | 3–4 short items, distinct from body wording |
| Boundary / risk / security rule | `WARNING` / `CAUTION` | Real boundaries only |
| Recommended path / pass criteria | `TIP` | Condition stated plainly |
| Evidence tiers | `NOTE` (neutral) | Apply declared tiers consistently in text |
| Download entry | `TIP` | Version/size stated once |

### 6.2 References and links

- **Cite in place:** link or mention referenced documents at the claim (relative links within a vault/repo, native mentions on doc platforms). A body that already cites inline plus an opening KV block leaves only *new* sources for any closing reference section — never mirror lists top and bottom, and link section references (`see §6`) instead of naming bare chapter numbers.
- **Own the explanation:** write the mechanisms and conclusions the reader needs here; links extend depth rather than substitute for it.
- **External sources:** research/teardown docs link papers (arXiv ID as anchor), official docs, releases, issues, and licenses directly rather than pasting bare URLs.
- **Line-permalinks:** keep `#L` permalinks pinned to a commit in evidence/locator tables, out of narrative sentences.
- **Mentions:** reserve @-mentions for owner columns in coordination tables.

### 6.3 Captions and alt text

- One short caption (~10–40 chars) stating what to look at or where the difference is; skip a separate caption when the lead-in already says it. On platforms with native captions prefer them (captions and alt are mutually exclusive on some); in Markdown pair a caption line with concise alt.
- Alt text stays empty or a ≤40-char factual noun phrase — long generated descriptions frequently misread layouts and numbers.
- Captions match the image (labeling a running app as "install failed" is a shipping blocker).

### 6.4 Inline styling and code blocks

- Bold (`**…**`) and inline code (`` `…` ``) via native formatting; keep inline code in real code styling rather than tinted backgrounds, and strip Markdown `**` when moving into XML/rich-text bodies.
- Tinted labels serve evidence tiers (consistent meanings) or short status words (passed / failed / untested; text color over filled cells); in plain Markdown use consistent short words (`official`, `measured`, `inferred`).
- Code blocks hold the ≤20–30 lines needed to explain the mechanism; move full schemas, traces, and payloads to appendices/contracts with links. Tag languages with consistent lowercase names (`javascript`, `json`, `bash`), add a content+verification caption only when informative, and keep JSON/tool examples compact under their tool sections with a reading hint.

---

## 7. Diagrams First: Selection, Scale, and Text Coupling

### 7.1 Principle

Draw the relationship first when the content involves multi-step causality, cross-process/cross-device interaction, state transitions, layered dependencies, or before/after deltas — then write short sentences for rationale and boundaries. When one sentence covers it, prose is enough. Every figure earns space by replacing prose, not echoing it. Interface prototypes: [ui-prototypes.md](ui-prototypes.md).

### 7.2 Picking a figure by relationship

| Question | Preferred form | Scale | Notes |
|---|---|---|---|
| How does a concept loop work? | 3–5 node ring (mermaid flowchart or SVG) around a center example | 3–6 nodes, ≤2 lines each | §2.1 |
| What is the interaction/sequence across parties? | mermaid `sequenceDiagram` | ≤5–6 lifelines, ≤15–20 messages, ≤1 nested alt (3–4 branches) | Past scale: main-path diagram + exception table |
| Why/how did it fail over time? | Horizontal timeline / staged causal diagram (mermaid LR or SVG) | 3–5 stages: trigger → state change → effect | §2.1 |
| What changed behaviorally? | Isomorphic before/after mermaid pair or split SVG | ≤5 highlighted deltas | Before diagram shows baseline only |
| How are layers/modules divided? | Layered SVG (orthogonal edges, interfaces on edges) | 3–5 layers × 2–4 modules | Cross-layer edges routed cleanly |
| What is the MR/build order? | Short DAG (mermaid LR or SVG), nodes = stages/MRs | ≤8–10 nodes, every non-start node's in-edges match listed prerequisites | Check edges render and sequence language agrees |
| How do states move? | mermaid `stateDiagram-v2` | ≤8–10 states, short triggers, terminal/error states shown | — |
| How do options trade off? | ≤5-column comparison table or ≤3 short contrast blocks | 2–3 options × 3–5 axes | Figure optional |
| How does UI look before/after? | Single baked comparison PNG (3–4 columns or split), centered + short caption; short mp4 for motion | Uniform headers/subheaders, thin deep-red diff boxes, consistent crop and zoom | Column order: Design \| Before \| After (+ reference build) |
| How do metrics compare? | Script-generated chart PNG from source data + compact conclusion table | Facet tags (a)(b) and legend only inside the chart | Conclusions in caption/prose |

Mermaid drafting defaults: stick to standard types (`sequenceDiagram`, `flowchart`, `stateDiagram-v2`); short labels without `<br/>` (some renderers/platforms degrade or drop blocks); verify arrow directions; title diagrams with topic names rather than numbers; replace ≥3-level nested `alt`/`par` with flowcharts or staged diagrams.

### 7.3 Six coupling rules

1. **One question per figure + a 1–2 sentence lead-in or caption** (`**Fig. 1** · …` in prose, not both verbose titles).
2. **Diagrams explain relations; tables hold exact values.** Add deltas, parameters, and boundaries rather than restating the flow.
3. **No figure-only facts.** Every number, threshold, version, interface, or MR shown also exists in verified text/source; cross-check figures against the text before delivery.
4. **Keep numbering in document text, not baked into images/SVGs** (prototype screen IDs like `01–24` excepted). Renumbering baked figures breaks on splits and rewrites (lone figures labeled "Fig. 6", gaps starting at Fig. 2). When numbering in prose, number consecutively from 1.
5. **Keep figure status/legends synced** with verification tables after the last status change (a tested-vs-pending legend is valuable when maintained).
6. **Placement:** below the relevant heading after its lead-in — after the first heading, not before it (a research hub's minimal-loop figure opens section one). Size SVG `viewBox` snugly; trim fixed-square export padding (`scripts/crop_preview.py`) when inspecting previews.

---

## 8. Length and Layering

Quality tracks new information per section: a focused 9k-char document can outperform a padded 10k-char one. Budget in two layers:

- **Core narrative** (conclusions, mechanisms/interactions, captions — read in one pass): typically 1.5k–6k chars; above ~6k–8k replace prose with diagrams or split into a hub + child pages.
- **Offloaded depth** (schemas/contracts, raw tables, traces, historical logs): appendices, contract files, or child pages linked in place.

Per-type ranges live in `types/<slug>.md`.

---

## 9. Evidence, Honesty, Code Locators, and Redaction

1. **Calibrate evidence to type.** Engineering docs mark verification status (measured / awaiting integration test / not reproduced / n/a) with scope (platform, build, case counts) behind every "fixed"/"passing" claim. Research/teardown/benchmark docs distinguish official/papers, source-verified behavior, community/author reports, and inference, with traceable citations near numeric claims.
2. **Separate target contracts, engineering gaps, and product choices.** Label unmerged/unaccepted capabilities as target state; when ≥3 open items mix categories, group them into engineering gaps (with unblock conditions) and product open questions (options + recommendation).
3. **Place identifiers deliberately.** Narrative uses stable symbol names (functions, classes, config keys); hashes, MR/PR IDs, and build numbers collect in baseline/test rows or single lead-ins with links.
4. **Code locator tables:** recommended for eng-spec, tech-proposal, and cross-module work; optional elsewhere. Columns: *Module | Repo-relative path | Key symbols & responsibilities* — symbol-based without line numbers/SHAs by default, using commit-pinned `#L` links only for disputed historical lines in evidence tables.
5. **Screenshot and data hygiene:**
   - Crop tightly to exclude unrelated windows, sidebars, and account regions.
   - When sensitive regions must remain, mask all of them (names/handles, avatars, device/workspace names, secrets, phone numbers, OTPs) and describe masking accurately — captions reflect what is actually visible.
   - Substitute real user/device/workspace IDs and home paths in traces/payloads; credentials, OTPs, and internal hostnames stay out of documents entirely (describe how to obtain them instead).

---

## 10. Self-Review Rubric

Check disqualifiers first, then score:

- **Disqualifiers (any hit caps the score below 70 until fixed):** inconsistent figure numbering/captions; core mechanisms left to prose walls, geometric narration, or ASCII art (or missing contextual screenshots in UI reviews); slot-stuffing (outline-style headings, paragraph bullets, field-dump tables, process/meta notes); dishonesty (unverified stated as verified, fabricated data/citations/lines, blurred gap-vs-decision, unseparated first/second-hand claims); structural incoherence (wrong genre, duplicated sections, off-topic). Honest "illustrative data" notes are not defects; parenthesis counts, missing literal TL;DRs, or alt length alone are not disqualifiers.
- **Dimensions (100 + up to 10 bonus):** A. Reader efficiency & selection (30) · B. Diagrams & clarity (30) · C. Structure & formatting (20) · D. Credibility & actionability (20); bonus 0–10 for standout strengths (causal diagram clarity, prototype coverage, evidence tiers & navigation, candid boundaries).
- **Bands:** ≥85 strong and clean; 80–84 solid with local gaps; 70–79 notable weakness; ≤69 disqualified. No minimum figure count.
- **Division of labor:** `scripts/check_doc.py` enforces objective invariants; models/reviewers apply this rubric for choice of diagrams, comprehension, and factual grounding.

---

## 11. Pre-Delivery Checklist

1. Run `scripts/check_doc.py` with `--type` (plus `--svg`/`--diagram` for sources and `--deny-file` for project-sensitive terms), clearing BLOCKs and resolving each WARN.
2. Remove disclaimers (only the disclaimer paragraph), dialogue residue, and quoted revision instructions; keep verified-status and illustrative-data labels explicit.
3. Headings: no hand-numbering, uniform depth/vocabulary, no "Table N"/"Fig. N" headings; figures rendered and visually inspected for overflow, broken glyphs, clipped notes, and stray baked numbers.
4. Consistency sweep (`removed`, `deprecated`, `unimplemented`, `pending`, `tested`, `passing`): align opening callout, figures, tables, prose, and task boxes.
5. Figure/text/table reconciliation: figure details traceable to verified text/source, consecutive figure references matching images, no duplicate images.
6. Tighten cells/blocks (no nested lists or `<br/>` chains in cells; callouts free of tables; lists ≤2 levels; code blocks tagged; converted XML free of stray `**`).
7. References deduplicated (no top/bottom mirrors) and external links clickable; screenshots/appendices redacted with captions matching pixels; edits applied locally (diff on files, block-level edits on online docs) and verified by read-back.
8. Score with §10 and write a 3–5 line delivery note (length/figure counts, WARN resolutions, open verification items).
