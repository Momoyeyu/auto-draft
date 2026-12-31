# research-survey · Technical Surveys (Hub / Literature / Benchmark)

Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

Horizontal judgment and routing for readers learning a domain, choosing routes, or auditing leaderboard claims — without rollout scheduling: hub pages indexing 4–9 child teardowns, route/paper surveys (and leaderboard audits), or same-machine head-to-head benchmarks with ablations.

| Neighbor | Choose research-survey | Prefer neighbor |
|---|---|---|
| teardown | Cross-route review or suite home | Deep dive on one repo/product |
| tech-proposal | Route/paper evidence | Repo changes & MR schedule |
| decision-alignment | Surveying options/evidence | Multi-party rulings |
| eng-spec / feature-prd | Upstream feasibility input | Contracts / interaction acceptance |

| Subtype | Trigger | Shape |
|---|---|---|
| research-hub | Child-page portal | Flat 4–5 H1, no H2: loop → judgments → navigation → evidence contract → child index |
| route-literature | Routes + leaderboards + papers | Parallel route H1s (w/ H2s) → reading map → verification (6–8 H1s) |
| benchmark-eval | Matched runs + ablations | Verdict → measurements → ablations → artifact limits |

## 2. Title style

Hub: `<Category> technical survey` (e.g. *Voice dictation survey*, no parens/emoji/dates); literature: `<Domain>: technical routes & key papers` (never bare "Routes & papers" — collides and drops domain); benchmark: `<A> vs <B>: <platform> benchmark`. Prefix `Teardown:` stays for single-project teardowns ([teardown](teardown.md)). Tags removed on promotion; unnumbered.

## 3. Narrative skeleton

```text
Opening callout [required]: one-sentence definition/verdict + edge (no forced TL;DR)
H1 Minimal loop [hub required]: lead-in + loop figure (may fold latency ledger) + core tension
H1 Key judgments & recommendations [required]: short items with numbers + source tier + cost (optional H2s)
H1 Route 1..N [literature required, 2–4 parallel]: H2 approach / H2 exemplars & edges (landscape figure before route 1 or in judgments)
H1 Failure edges & leaderboard hygiene [literature optional]
H1 Matched end-to-end measurements [benchmark required]: H2 setup / H2 findings
H1 Ablations & code cross-check [benchmark optional]
H1 Paper map & reading order [literature recommended]
H1 How to read this suite [hub required; fold into lead for long surveys]
H1 Evidence tiers & verification scope [hub may merge w/ nav; literature required close]
H1 Child pages [hub close: native index or link list]
```

(H1–H2 follow common-rules §0.)

Benchmark variant: *verdict → mechanism → matched runs (+ablations) → integration limits → artifact boundaries*. Merge baselines into runs, short setups into a setup H2; hubs with ≤4 children pick nav table or index. Keep 4–5 H1/0 H2 hubs, 6–8 H1 (≤10) literature (8 H1 at 1.5k fragments), short content H1 names (year prefixes fine; no hand numbering or "Table N"). No task checkboxes (lists carry unmeasured items).

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Callout | Definition/scope or verdict+edge (hub 80–160 chars) | TL;DR padding, 250-char bold walls, disclaimer/access complaints |
| Minimal loop | Cycle + concrete case + stop rule + tension | Term drift (head/figure/text), decorative rings/card walls, node replay |
| Judgments | Number + source tier + cost + pick conditions | Slogans, untagged numbers, nav echo, hand numbering |
| Routes | One classification axis, metrics, combos, edges (natural H2 count) | Forced template H2s, history walls, pro/con card pairs, table replay |
| Cross-route failures | Trigger → degradation (e.g. 11.5% → 51.4%) → guardrail | Figure-only guardrail counts |
| Leaderboards | Pinned base model, metric, verbatim official rows, snapshot, budget | Cross-base comparisons, excerpt-as-full-board, figure-duplicate tables |
| Runs/ablations | Setup (hw/tier/concurrency/n), failures in tables, symbol attribution | Mixed text/vision TTFT, free vs paid tiers mixed, "Table N" H2s, stacked titles |
| Paper map | Linked ID + date, contribution, section pointer (ordered) | Mislabeled year ranges, hard-coded counts, "Ch. 6" w/o numbering, duplicate tables, filler dashes |
| Nav/verification | Question-led nav (full or labeled curated), tier conflicts, honest scope | Declared-then-unused tiers, approximate line numbers, mirror cites, static TOCs |

## 5. Diagram recipe & density

Figures carry loops, latency-timing causality, route architectures, trends; tables hold exact values/indexes; lists carry tiered edges. Definitions, tiers, a few numbers, and navigation stay text/tables. Benchmarks often show 2–4 script-generated telemetry PNGs; hubs need ~1 mental-model figure (or 0 without loops — skip concept card walls).

| Trigger | Form | Placement | Count |
|---|---|---|---|
| Multi-step loop | mermaid LR or SVG ring | After loop lead-in | 0–1 |
| Compute timing drives speed | Loop + latency-ledger gantt (SVG) | Minimal loop | 0–1 |
| ≥3 heterogeneous routes | Isomorphic SVG pipelines (no star ratings) | Route split | 0–1 (params → table) |
| Cross-version score drops | Slope chart (snapshot & endpoints labeled) | Leaderboard | 0–1 |
| Mechanism gap / metric trend | Split SVG / script chart PNG | Mechanism / runs | 1; 2–4 PNGs |

~1–4 blocks/doc (0.3–0.7/1k chars). Strong: 4-node ring with center case & stop rule (no later replay) or loop+ledger with numbers grounded in text and axes covering maxima. Lead with 1–2-line conclusion, number in prose (`**Fig. 1** · …`), short PNG captions (alt ≤40 chars or empty). Verify node terminology, matching widths/full-range axes, bar=row parity (or stated exclusions), same-source deltas, cross-figure consistency, readable failure-ratio encodings (avoid dup tables), text-matched ranges and calibrated bars.

## 6. Tables, callouts, links, locators

- **Tables:** hub ~1, literature 2–4, benchmark 3–5. Shapes: *Question | Page | What's inside* (citations + "·" bullets); *Layer | Approach & works | Key numbers | Boundary*; *Work | ID·year | One-line contribution | Why read*; *Route | Paper (arXiv·date) | Contribution/numbers | Section* (offload long tables). Split 8–10-col merged tables into ≤5-col effect/efficiency tables; keep E2E/server latency columns; contribution cells = clause + 1 number; plain status text colors, top-aligned.
- **Callouts:** hubs may carry many short blocks (exempt from the 6 cap) with ≤1 layout grid; long docs 2–5 (0 allowed), fixed semantics (blue mechanism / green effective / orange cost / purple frontier).
- **Links:** hub links in nav table; literature scopes upfront + inline citations; benchmarks link artifacts — no mirrors. Anchor arXiv IDs with links (no inline-code wrapping or dash fillers).
- **Locators:** hubs/surveys none; benchmarks touching ≥3 files add *Module | Relative path | Stable symbols* (pinned `#L` links only), SHAs in baseline/artifact lines, relative paths only.

## 7. Length & formatting

| Subtype | Range |
|---|---|
| research-hub | **1.2k–2.5k chars** (offload past 3k) |
| benchmark-eval | **4.5k–8k** (offload wide tables) |
| route-literature | **6k–10k** (to ~12k with big tables; 22k + 7 wide tables buries the line) |

Offload detail into children with nav, full bibliographies/leaderboards/wide tables to appendix pages (6–10 highlighted rows in body), long traces to appendix (5–20-line blocks in body). Items ≤80–100 chars, paragraphs ≤100–120, bold ≤10–12%, ≤2 levels. Lead directly (quotes hold examples only); ≤2 grids (never per-route pro/con cards); badges/tags beside numbers distinct from status colors; config stated once; plain dashes (no inline-code wrapping); H1+H2 only; ordered steps; merge split bold runs.

## 8. Recommended shapes

1. **Hub (~1.4k–2k, 5 H1/0 H2):** definition → loop (+ledger) → tagged judgments naming real pitfalls (e.g. permission prompts) → full or labeled-curated question nav → evidence contract → child index, zero filler.
2. **Route survey:** one split axis → 2–4 parallel routes → same-base snapshotted leaderboards → linked dated paper map → verification scope; bulk offloaded.
3. **Benchmark:** verdict → mechanism contrast → matched runs (setup + failures tabulated, charts & tables from one script) → ablations/code check → artifact boundaries (counterexamples kept).

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Buried main line | 22k chars, 7×500+ cells, 20 callouts, pro/con grids | Split literature/board pages, drop cards, ≤5 cols |
| Leaderboard mismatch | Old base vs new base; excerpt called board-best | Pin base/snapshot; "best within excerpt" |
| Baked/orphan numbers; nav drift | Baked numbering from Fig. 2/8; 5/9 children linked as full set | Text numbering; full nav or "curated" |
| Zero links/tags; figure-text mismatch | No external links; 9 rows vs 8 bars, −78% vs 77% alt, mixed tiers/modalities | Anchored links & beside-number tags; one script + assertions, split by source |
| Broken pointers / homonyms / drifting metrics | "Ch. 6" on unnumbered sections; identical titles; callout ≠ table numbers | Section names, domain-prefixed titles, re-verify numbers; older papers in foundations table |

## 10. Evidence & honesty specifics

1. Tag metrics, pricing, licenses, ablations, and platform claims inline with links + full setup (hw/tier/quant/concurrency/n/snapshot); quote official boards verbatim.
2. Label extrapolation/inference with basis and scope ("best in excerpt"); issues serve as corroboration only.
3. **Verification claims equal work done:** don't claim per-paper checking without it; note reused material ("not re-verified this pass").
4. Group/tag ≥3 mixed open items (gaps/to-verify vs product).
5. Guard against invented figure numbers/unanchored scales, solid-drawn estimates (dashed + labeled), and unscoped "low cost".
6. Redact (§9.5) home paths & internal endpoints/credentials in setup listings, private fields in reverse captures, and full-screen avatars/notifications (crop to target window).

## 11. Markdown starter skeleton

Adapt by subtype (hubs drop the routes/runs section; surveys use parallel route H1s + paper map; benchmarks expand runs/ablations); no task checkboxes; replace `〔…〕`.

````markdown
# 〔Category〕 technical survey

> [!TIP]
> 〔Definition & scope — e.g. systems that observe context, call tools, and verify outcomes〕

## Minimal loop

〔Lead-in — e.g. gaps show up in read-back verification more than single-step generation〕

```mermaid
flowchart LR
  A[Observe] --> B[Plan]
  B --> C[Act]
  C --> D[Read back]
  D -->|fails| A
  D -->|done| E[Done]
```

## Key judgments

- **Judgment 1:** 〔claim + number + source tier + cost〕

## Routes & measurements

〔Hubs drop this section; surveys split into parallel route sections〕

| Route | Key metrics | When to avoid |
| --- | --- | --- |
| 〔A〕 | 〔verified figures〕 | 〔boundary〕

![Matched comparison](bench.png)

Sources: [arXiv:XXXX.XXXXX](https://arxiv.org/abs/XXXX.XXXXX), [Teardown: A](link).

## How to read this suite

〔Question nav table for hubs; fold for long surveys〕

## Evidence tiers & verification scope

- **Official / papers:** snapshot, link, setup
- **Source / community:** stable symbols; issues as corroboration

## Child pages

〔Link list or native child index〕
````
