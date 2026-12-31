# tech-proposal · Technical Proposal, Refactor, Migration & Feasibility

Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

Answers *can we reuse/extend, which layers and boundaries change, and in what order (phases/MRs)* for reviewers, owners, and implementers during architecture evolution, environment shifts, or duplicated implementation: unifying two process/file implementations behind one source (stable external contract, parallel MRs), re-platforming behind existing capabilities, evaluating feasibility (hot-update) into a concrete plan, re-splitting shell/core duties (signing, permissions, credential stores, file locks), or legacy migration boundaries.

| Neighbor | Choose tech-proposal | Prefer neighbor |
|---|---|---|
| bugfix | Proactive dedupe/migration/evolution | Single fault root-cause & minimal fix |
| feature-prd | Internals, layer boundaries, MR deps | User journeys & product acceptance |
| eng-spec | Direction/steps open at module/API grain | Fixed schemas/codes/contracts |
| decision-alignment | Layering & rollout plan lead | Ruling on mutually exclusive specs |
| research-survey / teardown | Lands repo gaps into this repo's changes | External landscape only / one system deep-dive |

| Subtype | Profile | Skeleton |
|---|---|---|
| Phased migration | Environment shift blocks direct merge | Shift → feasibility → phases → reuse → open items |
| Skeleton refactor | Stable surface, multi-MR dedupe | Before/after ledger → target layers → MR plan+DAG → risks/acceptance → locators |
| Feasibility → build | Feasibility ruling then design | Current base → constraints → selection → build & rollout (merge table axes) |

## 2. Title style

Plain titles naming subject + shift/outcome, without `feat:`/`fix:` prefixes: `<Topic>: feasibility and rollout after <change>`, `<Object> refactor: single source with unchanged <contract>`, `<Platform> support for <need>: feasibility & build`. Avoid bare labels like "Tool merge" or "X research" (names research-survey while hiding the proposal). Leading `[draft]`/`[demo]` removed on promotion; unnumbered, no paren stacks.

## 3. Narrative skeleton

```text
Opening conclusion callout [required content; short first paragraph may replace block]: ruling + invariants + route + real risks/prerequisites (40–200 chars)
H1 Baseline & shift [required]: pinned baseline (SHA/MRs), current capabilities/gaps, before/after deltas
H1 Feasibility & hard constraints [required for feasibility/phased; fold for refactors]
H1 Options vs requirements [optional: mutually exclusive A/B/C with chosen/rejected flags]
H1 Proposed design & target layers [required]: layers, interface directions, fixed boundaries (phased: Phase 1/2/3-optional H2s)
H1 Delivery plan & MR dependencies [required when multi-MR; H2 if single]: deliverables, hard deps, serial/parallel rationale, status + DAG
H1 Impact, risks & open items [required]: per-platform impact (evidence for zero-change), rollback, tagged open items
H1 Code locators [recommended; phased plans may link baseline MRs instead]
References [optional: uncited additions with semantic prefixes]
```

(H1–H2 follow common-rules §0.)

The quartet *ledger → layered figure → DAG → locators* is the backbone, yet fails without scoped tables, baselines, and verification labels. Below ~3.5k chars aim 4–5 H1s and 5–8 H2s (≤6 H1s — avoid both zero-H2 flatness and six H1s at 2.6k). Close on open items → locators or prefixed links, no summary section or dividers.

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Opening | Ruling + ≤3 short bullets (invariants/route/risks) | Outline echo, ~400-char code-crammed block, 150+ char bullets |
| Baseline/shift | Pinned SHA/MRs, sourced capabilities, causal shift | After-state mixed into before, yearless dates ("late Aug"), param piles, blanks |
| Feasibility | Prerequisites + signing/locks/permissions constraints w/ status | Theoretical feasibility as measured (AV/notarization), undirected links as topology |
| Options | Premise & cost per option, explicit pick/drop + reason | Untagged options, overlapping capability & N-axis matrices, `<br/>` numbered cells |
| Layers | Layer duties, interface directions, fixed edges **with basis** | Figure copying bullets, unexplained jargon |
| MR plan | Deliverable, hard deps, serial/parallel rationale, status (text/table/figure aligned) | Exclusion rules living only in figure callout boxes; "serial" abstract vs "parallel" table |
| Impact/risks/open | Per-OS impact (zero-change justified), rollback, tagged items | Decided items listed open, clashing "phase 1" names (program vs proposal), stale doubts |
| Locators/refs | Baseline SHA once; paths + stable symbols; new sources only | 1.5k-char multi-path rows w/ lines, "paths below are for reference" filler |

## 5. Diagram recipe & density

Draw topologies, duplication motives, interface directions, and MR deps; tables hold mappings/status; lists hold tradeoffs. Zero figures fits single-module merges (≤2 MRs, no cross-process flows). Aim **1–2 core figures** (target layers + DAG), ≤3 total, ~1:1–2.5:1 aspect (~0.4–0.8/1k chars).

| Trigger | Form | Placement | Count |
|---|---|---|---|
| Complex cross-end flows | mermaid sequence / LR flowchart | After lead-in | 0–1 |
| Duplication motive | Current-layer SVG (red dashed/converging edges) | After ledger | 0–1 |
| ≥3-layer re-split | Layered SVG (3–5 × 2–4, orthogonal) | After layer lead-in | 0–1 |
| ≥3 parallel-converging MRs | mermaid LR DAG (≤8–10 nodes, phased color/legend) | Before MR table | 1 |
| Confusable phases | Legend-tagged phased LR/SVG (no phase mixing) | Design intro | 0–1 |

Red dashed boxes converging on duplicate paths expose motives well when counts ("158 duplicate lines") and unwired/dead symbols are grounded in text and after-state elements stay out of before diagrams. Classic defects: edges landing on borders (double/zero in-edges), 16:1 strips, mixed-phase unlabeled graphs, dropped subgraph-bound dashed loops, wide figures crushing titles. Check: serial/parallel agreement everywhere; each non-start DAG node's in-edges = listed prerequisites (point at nodes, render-verify); baseline-only before figures; phase legends matching H2s; figure counts/exclusions present in body.

## 6. Tables, callouts, links, locators

- **Tables (2–4):** *Module | Before | After*; *Axis | Today | Target need | Verdict* (≤8–10 rows); *Namespace | Tool | Before entry | After entry | Change* (≤5 cols); *MR | Scope | Prerequisites | Mode | Status*; *Module | Reuse mode | Notes*. One file per locator row; lists live in body rather than `<br/>` cells.
- **Callouts (0–2):** opening `NOTE`/`TIP` (40–200 chars), optional `WARNING` for irreversible/security edges; bare lead paragraph is fine.
- **Links:** inline upstream citations; clickable MR & doc links; closing refs prefixed (`Original plan:`) with uncited additions only.
- **Locators:** *Module | Repo-relative path | Symbols & responsibilities* (no lines/SHAs; pinned `#L` links for history), baseline SHA once upfront; phased plans link baseline MRs + module names; narrative inline symbols only.

## 7. Length & formatting

Phased migration **2.2k–3.2k chars**, refactor **2.8k–4.2k**, feasibility→build **3.2k–4.8k** (cap ~5k; table share ~⅔+ flags duplication). Offload schemas, fold locator detail, split empirical studies. One-level lists mainly (items ≤80 chars, watch 120; paragraphs ≤120–150). Phase H2s use short single-level bullets (*Scope / Out of scope / Entry*), optional phase labeled explicitly; uniform inline-code discipline; plain short verdict words; qualify "Phase 1/2" as proposal phases vs program phases.

## 8. Recommended shapes

1. **Phased migration (~2.5k–3k):** risk-flagged opening bullets → delta table ending in impact → feasibility → legend-tagged phases → reuse mini-table → tagged disambiguated open items → prefixed links with inline code/baseline links.
2. **Refactor (~3k–4k):** clean quartet with pinned baseline, zero narrative paths/lines, unbaked numbers — completed with risk/rollback/open sections and trimmed file-row locators.
3. **Feasibility → build:** verified constraint list, tagged options, ≤200-char abstract naming baseline and hard blockers (e.g. missing signing/verification).

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Complete quartet, runaway density | 6 tables + 3 diagrams, "momentum ready" abstract w/o baseline/labels/cites, list-packed cells, untagged option B | 3–4 tables, body lists, orthogonal layered SVG, abstract ≤200 chars w/ baseline & real risks |
| Serial/parallel mismatch; polluted before/mixed phases | Abstract serial vs parallel table; new code in before figure; unlabeled phase mix | Reconcile three places; baseline-only before; phase legends |
| Bad DAG edges/aspect; figure-only rules | Zero in-edges, lost loops, ultra-wide/flat, isolation rules only in figures | Auto-layout + edge-by-edge render audit; rules & counts in body |
| Missing baseline/risks; locator bloat | No rollback/risk, clashing phase names, mixed open list; 1.6k locator table w/ missing files | Pin SHAs/dates; add risk/rollback; tag items; symbol-only row-per-file |

## 10. Evidence & honesty specifics

1. Back current capabilities, duplicate counts, runtime floors, and MR states with symbols/paths/links.
2. Mark permissions inheritance, credential storage, signing/notarization/AV, cost & latency as untested/estimated — swap "naturally supported", "minimal cost", "ready to ship" for facts; figures follow the same discipline (dashed estimates, real versions/counts).
3. Split engineering gaps (mechanism evidence + completion condition) from product calls (owner + options) via groups/tags.
4. Watch target state drawn as current, drawn loops presented as working paths, fabricated gains, unverified upstream assertions.
5. Redact (§9.5) home paths, internal domains/auth configs in figures, codenames — use repo-relative paths and neutral terms.

## 11. Markdown starter skeleton

Adapt by subtype (sample ruling: *"External tool surface unchanged; A and B refactor in parallel, C integrates serially"*); replace `〔…〕`.

````markdown
# 〔Topic〕: feasibility & rollout after 〔shift〕

> [!TIP]
> **Ruling:** 〔verdict + top risk〕
>
> - **Invariants:** 〔commitments〕
> - **Route:** 〔path〕

## Baseline & shift

〔Causal shift〕 ([upstream plan](link))

| Axis | Before | After |
| --- | --- | --- |
| 〔item〕 | 〔fact〕 | 〔verdict〕 |

## Feasibility & constraints

〔Refactors fold into above; tag verification state〕

- **Constraint:** 〔mitigation〕

## Proposed design

〔Phase H2s for phased; layered figure lead-in〕

### Fixed boundaries

- **Boundary:** 〔basis〕

## Rollout & open items

〔Execution table for multi-MR aligned with DAG〕

```mermaid
flowchart LR
  M0[Baseline] --> M1[A]
  M0 --> M2[B]
  M1 --> M3[Integration]
  M2 --> M3
  M3 --> M4[Close-out]
```

1. [Product] 〔decision〕
2. [Eng] 〔alignment〕

- [ ] 〔action〕

## Code locators

Baseline: 〔SHA once〕 — paths & symbols (no line numbers).
````
