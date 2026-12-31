# teardown · Competitor / Open-Source Mechanism Teardown

Shared rules: [../common-rules.md](../common-rules.md). Highest churn risk: slot-stuffed checklists, contract table walls, and long prose where one mechanism diagram belongs — deliver judgment, not coverage.

## 1. When to use & boundaries

Gives engineers/PMs a 10-minute read of **how a system works, what its claims are worth, and what to borrow**: OSS agent/speech implementations (planning, early-stop, write paths), static binary teardowns (boundaries explicit), candidates measured against an internal prototype, or category landscapes and cross-platform pitfalls.

| Neighbor | Choose teardown | Prefer neighbor |
|---|---|---|
| research-survey | 1–3 concrete implementations | Field routes & paper landscape |
| tech-proposal | External mechanisms; own actions as candidates | Own architecture plan & MR DAG |
| decision-alignment | External mechanisms lead; routes briefly | Rulings on mutually exclusive specs |
| eng-spec | Mining external designs for tradeoffs | Own interface contracts/acceptance |

| Subtype | Trigger | Skeleton |
|---|---|---|
| source-teardown | Source/binary verification | Role & boundaries → mechanism H2s → sources (runs/comparison optional) |
| peer-teardown | Against own prototype | Overview → mechanisms → gaps → candidates → sources |
| product-teardown | Category forms/tiers | Landscape → exemplars & pitfall chains → matrix → takeaways → sources |

## 2. Title style

`Teardown: <project/product>` (full-width colon localized), one optional `(+ satellites)` for multi-repo families, `<exemplar> & <category>` for landscapes, or `<mechanism>` for mechanism-focused pieces. Builds/versions pin the opening baseline, not the title; no emoji/dates/tags by default (leading `[draft]` removed at publish). Unnumbered, single-level parens max.

## 3. Narrative skeleton

```text
Opening callout (≤150 chars) [required]: positioning + one mechanism verdict + baseline (version/commit)
H1 Positioning & evidence boundaries [required]: identity/license/method & what it can prove
  H2 Lineage & license [required for multi-repo/compliance]
H1 Core mechanisms [required]: only 2–4 decision-relevant mechanisms, H2 causal chains (short nouns: Observation & state / Planning & receipts / Safety gate & confirmations [may merge]; remainder → appendix/sources)
H1 Live runs & claim audit [optional]: tested target/setup, leaderboard/demo debunking (untested devices stated)
H1 Comparison & selection boundaries [optional]: 4–6 axes + adopt / avoid
H1 Fit to our prototype & takeaways [required for peer; optional else]: H2 gaps / H2 candidate checks in Borrow | Adapt | Skip tiers
H1 Sources & verification notes [required]: uncited additions + tier boundaries
```

(H1–H3 follow common-rules §0.)

4–6 H1s (≤7; ≤5 below 4k — ten H1s at 10k is a failure), H1s ≤14 chars, no "at a glance"/"Table 1"/hand `2.1`; sparse H3 for parallel platforms/APIs. Borrow / Adapt / Skip forces decisions better than P0/P1 lists. Checkboxes optional (peer follow-ups only).

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Callout | Role, verdict, baseline (≤150 chars) | TOC echo, triple columns, 500+ TL;DR, access complaints |
| Boundaries | Identity/license/baseline/method stated objectively | Inference as source-verified, repeated disclaimers, mount-chronicle, "four things" filler |
| Mechanisms | Causal chains, hard vs soft rules, figure-led prose, symbols w/o lines | Flat API tours, "dispatched" = "took effect", param/tool dumps, 800-char items |
| Runs | Target/setup, unrun devices, debunking (fake-UI evidence, verbatim incidents) | Video-based success extrapolation, bare issue IDs, broken timestamp alt |
| Comparison | 4–6 axes + adopt/avoid (soft rules kept) | 7-col matrices, naming pages uncited, heuristics posed as hard caps ("≤6/turn") |
| Fit (peer) | Gaps; shipped (mock/smoke split) vs candidates (memo sourced) apart; check methods | Turning into MR DAG, echoing unreviewed verdicts, 3-vs-4 MR count drift |
| Sources | Tier notes, clickable links, uncited only | Plain URLs, trailing citation mirror |

## 5. Diagram recipe & density

Replace prose with figures for streaming vs serial overlap, cross-process receipt sequences, state degradation, and GUI progression; keep mode mappings, receipt/recovery semantics, diffs/licenses in tables/lists. Never draw bibliographies, full catalogs, or title-echoing poster cards. Figure-free only for ≤4k single-/two-step mechanisms a mini-table covers; **multi-step/concurrent paths warrant ≥1 mechanism diagram**.

| Trigger | Form | Placement | Count |
|---|---|---|---|
| Streaming/concurrent speedup | Paired `flowchart LR` or isomorphic SVG | Mechanism H2 (after lead-in) | 1–2 |
| Receipt chains across parts | `sequenceDiagram` (≤5 lifelines, ≤20 steps) | Mechanism H2 | 0–2 |
| Complex degradation/retries | `stateDiagram-v2` / loop flowchart | Mechanism H2 | 0–1 |
| Live GUI run | 3-frame timeline PNG (redacted + caption) | Runs | 1 |
| Layered interfaces | SVG w/ interface labels on edges | Mechanism H1 | 0–1 |

2–4 figures at 3k–6k (**~0.4–0.8/1k chars**), each replacing ≥500 chars or a table (drop echoing figures). Strong: serial vs parallel streams with early-stop thresholds grounded in planning H2 (numbers in prose). Check pseudo-code order (barriers/fences) matches figures, figure-only timings fold back into text, command/soft-rule wording stays uniform, and edits sync figures & states (one-section-removed-one-live is a classic residue).

## 6. Tables, callouts, links, locators

- **Tables (2–4, ≤5 cols × 4–8 rows):** avoid both table walls and all-table/0-list prose (>⅔ table text signals imbalance). Shapes: *Mode | Real cursor? | Mechanism | Fit*; *Locator | Syntax | Binding & failure semantics*; *Receipt | Meaning | Caller action*; *Module/prio | Deliverable | State & data | Verification* (mock/smoke split). Offload param dumps; break `<br/>` cells.
- **Callouts (2–4; 0 fine for short):** opening NOTE/TIP (role+baseline), 🔒 safety floors, ≤1 contrast set.
- **Links:** citations beside first comparison (no trailing dumps or zero-cite bodies); clickable arXiv/issue/LICENSE links; no mirrors.
- **Locators:** inline symbols (no line numbers); deep dives add *Module | Repo-relative path | Symbols & responsibilities* (pinned `#L` links for disputed rows), SHA/version once in baseline.

## 7. Length & formatting

Core target **3k–5k chars** (soft tripwire up to ~6k for non-repetitive verified source dives — guidance/WARN, never BLOCK; failing pieces typically ran 9k–12k). Link catalogs, split by sub-mechanism (rely on outlines rather than body TOCs), move captures to appendix; multi-repo surveys open with a short hub ([research-survey](research-survey.md)). Items ≤80 chars, paragraphs ≤90, ≥120-char blocks ≤30%, ≤2 levels (semicolon-packed mega-items split). Consistent evidence tiers (official/source/community/paper — honest attribution, real inline code rather than gray-tinted spans); figures after H2 lead-ins (none before H1 1), ≤1 grid (never all-grid sections); ≤20–30-line code blocks with lowercase language tags and meaningful/no captions, quotes for verbatim only; plain status words & one priority scheme.

## 8. Recommended shapes

1. **Source/binary dive:** lineage & license red lines first → ≤150-char role/verdict → 2–4 figure-led mechanisms (confirmation/receipt tables) → adopt/avoid → sources & scope (0 narrative line numbers).
2. **Peer fit:** overview → mechanisms → gaps → shipped (mock/smoke split) vs Borrow/Adapt/Skip candidates → sources (lists/prose balanced against tables; pseudo-code vs figures checked).
3. **Category teardown:** landscape → exemplar pitfall chains → ≤5-col matrix → tiered takeaways → sourced notes.
4. Useful local devices: demo/score debunking with verbatim sourced incidents; redacted 3-frame strips; explicit static-analysis epistemics.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Poster cards + reading-guide + orphan numbers | Card wall before H1 1 (baked "Fig. 6/8") + prose guide | Drop wall/guide; mechanisms under H2 lead-ins; text numbering |
| Table walls / mega-prose / slot dumps | 15×5 contract + 7-col matrix, "Table 1" H2, gray-span code; 10 H1s/7 tables/10 callouts | ≤5 cols × 4–8 rows, offload, inline code, ≤150-char lead, 3–5k core |
| Stale edit patches / leaked constraints | Function alive here, deprecated there; merged "public/internal" copies; another task's academic tables | Single live truth; grep before merge; brief-first scope |
| Narrative line numbers; figure/pseudo-code drift | 10+ `file:line`s per doc; figure-only ms; inverted barrier | Symbols + locator/pinned links; reverse-check & cross-check figures |
| Unbacked claims & count drift | "cheap integration / 1–2 weeks", access complaints, 3 vs 4 MRs | Scoped estimates, objective access scope, links, reconcile MRs |

## 10. Evidence & honesty specifics

1. Pin source/binary claims to version/commit; state static epistemics plainly (*"static inspection proves packaged files/strings, not runtime invocation"*).
2. Scope live metrics to version/setup (model vs tool scores); one recording proves one run; mark unrun devices.
3. Label effort/cost/benefits, memo candidates, and quoted third-party scores as estimated/unreplicated with links & setup.
4. Report external limits candidly; split ≥3 mixed internal items into gaps vs product calls.
5. Avoid figure-only numbers, unlink-less license claims, and absolutes undermined by known probes (*"never reads accessibility trees"*).
6. Redact (§9.5) avatars/accounts/tokens/IDs/home usernames.

## 11. Markdown starter skeleton

Adapt (peer adds fit section) and replace `〔…〕`.

````markdown
# Teardown: Agent X

> [!TIP]
> **Verdict:** 〔e.g. Agent X drives a constrained command stream; verified at v1.2.3〕

## Positioning & evidence boundaries

- 〔identity, license, method〕
- 〔scope — e.g. no model weights packaged; static inspection covers files/strings only〕

## Core mechanisms

### Observation & state

1. 〔causal chain — e.g. frames sent only past threshold〕
2. 〔`symbols`; re-read confirms effects〕

### Planning & execution

〔Lead-in verdict — e.g. early-stop saves ~one turn wait〕

```mermaid
sequenceDiagram
  participant P as Planner
  participant G as Gate
  participant E as Executor
  P->>G: Action rows
  G->>E: Dispatch in order
  alt Early-stop hit
    P--xE: Cancel next turn
  end
```

## Live runs & claim audit

〔Optional: target, setup, unrun devices〕

![Three frames: act → check → verify](demo.png)

## Comparison & selection

〔Optional: 4–6 axes + adopt/avoid; inline citations ([related teardown](link))〕

| Axis | X | Y |
| --- | --- | --- |
| Receipts | 〔approach〕 | 〔approach〕 |

- [ ] 〔peer follow-up — PoC check〕

## Sources & verification notes

- [Repo & LICENSE](https://example.com/repo) 〔uncited additions only〕
````
