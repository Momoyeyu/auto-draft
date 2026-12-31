# ops-status · Progress Sync, Handoff Boards & QA Runbooks

Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

Gives parallel engineers/QA/PM one-screen visibility into *where things stand, who is blocked, who moves next* — or a runnable acceptance procedure: multi-week integration syncs, claim boards pinning build baselines, SOPs without web UIs, cross-team handoffs with open defects/recovery commands.

| Neighbor | Choose ops-status | Prefer neighbor |
|---|---|---|
| eng-spec | Rolling build-scoped status | Durable mechanisms/contracts |
| tech-proposal | Executing claims/integration | Unbuilt selection & before/after |
| decision-alignment | Settled direction in motion | Open mutually exclusive choices |
| product-intro | Build gates & temp-env bound | Timeless value messaging |

| Subtype | Trigger | Shape |
|---|---|---|
| progress-report | Completion & next steps | Lead block + 3 H1s + offloaded appendix |
| handoff-board | Claims & baseline pinning | Definition of done → baseline/reads → claim & ruling tables → todos |
| qa-runbook | Install → acceptance → triage | Step H1s (OS H3) + triage table + acceptance checks |

## 2. Title style

`<Project> <module> integration status` (+ date across cycles), `<Module> close-out board`, `<Module> acceptance runbook` — never generic placeholders ("Test", "Doc") or stacked product/OS/stage suffixes; rename tree nodes together. Normally tag-free (`[draft]` temporary until verified; `[demo]` for demo envs; aborts stated upfront with replacement links; deprecation marker only when archived). Unnumbered, no emoji/paren stacks.

## 3. Narrative skeleton (H1 top level; H1–H3 per common-rules §0)

Drop manual "I. / 1." prefixes.

```text
Opening callout (progress/board required, runbook optional; 40–200 chars): verdict + date + 3–4 short bullets
[progress] H1 Progress & verification (H2 Verified capabilities [required] / Unverified & edges [optional])
[board] H1 Goal & definition of done (criteria + explicit exclusions) → H1 Baseline & required reads (single short SHA, in/out MRs, links)
H1 Dependencies & open items (progress/board required; eng vs product/security, H2 groups at ≥3 mixed)
[board] H1 Claims & board (claim table + settled-rulings table)
[progress] H1 Next steps (ordered list or top-level tasks w/ owner + due date, covering security/product)
[runbook] H1 Prereqs & builds (single gate) → Install & launch → (no-UI entry) kick off → connect & accept (OS H3s)
[runbook required, else optional] H1 Common failures & triage (symptom / handling table; close w/ 3–5 acceptance tasks)
[optional] Baseline & resources / appendix (offload first; body ≥60%)
```

Merge repro into prereqs, reads into baseline, next steps into progress for short notes; stable vocabulary. 3–5 H1s (≤6 incl. appendix) at 2k–4k (avoid 8 H1 at 1.5k). Task boxes reflect real executable/pending items synced to prose (never point readers to unchecked lists that don't exist).

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Lead | Verdict + date + 3–4 bullets (~200 chars) | Invented "top risk", >400 chars, hash piles, stale 700–850-char blocks, minute logs |
| DoD | Checkable criteria, order, exclusions (*"mainline merge out of scope this cycle"*) | Visions as criteria, inline SHAs, lead duplication |
| Progress | Layer (unit/mock/live), OS, baseline, date; verified vs unit-only; inline symbols | Blanket "all green", triple-told wins, 7-arrow items |
| Dependencies | Unblock conditions (eng) vs options/lean/decider (product); security intact | Decided items still open (or dropped), SHA repeats, stale deploy state |
| Baseline | **One short SHA**, clickable in/out MRs, source links | 4 SHAs/branch, dozens of inline SHAs, stale blocks, 101s |
| Claims/next | Claim rules, latest verdict+link, owner/date (incl. security/product) | 1k-char progress cells, retired bug text under merged items, 3-level lists |
| Runbook/triage | Single gate→artifact link; prereqs; captioned well-tagged command blocks; pass rules; error fingerprints | Old build links under new gates, broken manual list restarts, mixed language tags, stale player-control demo captures |

## 5. Figures & density

Tables, step lists, and command blocks lead: **0 figures / 0–0.5 per 1k chars is normal** — boards & CLI runbooks may have none; GUI runbooks add 1–2 tight red-boxed entry shots.

| Trigger | Form | Placement | Count |
|---|---|---|---|
| Tangled cross-end paths | mermaid LR (≤10 nodes) or SVG | Progress lead-in | 0–1 |
| Many connection states | `stateDiagram-v2` (≤8) | Connect/verify | 0–1 |
| Hard-to-find GUI entry | Red-boxed crop + short caption (account-free) | After step | 0–2 |
| Scenario replays | Static PNG (no player chrome) + preview link | Appendix/progress | 0–1 set |
| Tangled MR deps | LR DAG | Baseline | 0–1 |

**Pull figures that contradict current text before re-exporting** (text "10/10 both ends" vs image "dispatch unreached"); GUI runbooks fail the opposite way without entry shots. Check prose/table/checkbox/figure alignment, denominator-matched counts, MR parity with shipped builds, caption-box alignment, clean captions, short/empty alt.

## 6. Tables, callouts, links, locators

- **Tables (0–3; progress 0–1, board 1–3, runbook 1):** *Item | Owner | Status | Latest* (≤8 rows, split past), *Item | Current | Ruling* (date in lead-in), *Symptom | Handling*; optional *Branch/build | Short SHA | Includes & status*. Progress cells stay ≤180 chars (verdict + link; history offloaded).
- **Callouts:** 1 opening block (lead para + 3–4 bullets, TL;DR label optional); runbooks 0 (+1 WARNING for costly env traps); ≤3 total mid-doc, **retired as items close**.
- **Links:** 3–5 grouped reads/baselines (read/edit access noted), no mirrors, nearby MR links (lists over slash-joined strings), @mentions only in Owner cells, explicit links instead of "item 3 above".
- **Locators/SHAs:** locator table only for cross-repo handoffs (3 symbol cols); no `file:line` in prose/blocks; SHAs only once in baseline (MR links elsewhere).

## 7. Length & formatting

| Subtype | Range |
|---|---|
| progress-report | Core **1.2k–2.5k chars**; ≤4.5k total with core ≥60% (appendix bloat is common) |
| qa-runbook | **2k–4k** |
| handoff-board | **2.5k–5k** (watch 6k; append-only churn hits ~18k) |

Offload causes/logs to linked child pages (no body replay), scripts to repos, folds for retired baselines only. Items ≤60–80 chars, paragraphs ≤120, ≤2 levels. Real H2/H3 headings instead of bold pseudo-headings (merge split bold); complete lists before command blocks (no manual restarts); ≤3–4 inline arrows; uniform short status labels (no rainbow fills); sentences over stacked parens.

## 8. Recommended shapes

1. **progress-report (1.2k–2.5k core):** ~200-char lead → verified/edges lists → split eng vs product/security items → owner/dated next steps → single-SHA baseline & MR links (dated linked addenda; lean appendix).
2. **handoff-board:** DoD + exclusions → baseline/reads → ≤8-row claims + plain-language rulings table → verification-tier notes (*unit-only / UI-automation-unreachable*), merged items out of fix lists.
3. **qa-runbook:** single gate→artifact → install → entry-shot-guided connect/verify (symmetric OS H3s) → exact commands/credential lifetimes & pass rules → symptom/handling → 3–5 acceptance checks.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Append-only churn | One section ~80%, merged rows keep old bugs, 800-char blocks cite absent checkboxes, 4 SHAs/dozens inline | Close-and-delete lines, 1 baseline SHA, ≤8-row split claims (merged out), retire stale blocks, offload causes |
| Plaintext test accounts/OTPs/tokens | Credentials printed in body | Acquisition method + lifetime only; scan pre-write/delivery |
| Figure/progress mismatch & bloated appendix | "10/10" (undated/unlinked) vs "unreached" demo; >50% appendix; missing security items | Linked dated addendum + re-export/pull shot, halve appendix, align next steps |
| Old/new build stacks & formatting rot | Old link under new gate, title/node mismatch, odd tags/restarts | Single gate→artifact, sync names, fix blocks, add shots, flag unverified |
| Color soup & giant cells | One hue = 4 meanings; 1k cells | Fixed labels/colors; ≤180 chars |

## 10. Evidence & honesty specifics

1. Four-part progress claims: verification layer, OS, baseline, date; merged ≠ QA-accepted; partial ≠ whole (dispatch ≠ pairing done).
2. Backfilled "since verified" notes link/date themselves and update or remove conflicting images/HTML (never call unre-exported HTML current).
3. Split/prefix eng vs product items without claiming full sign-off.
4. Runbook voice: confirmed → fix; hypothesis → possible cause + check; unverified behaviors → flagged pending.
5. Verify included-MR lists against builds/MRs rather than memory.
6. **Highest redaction bar (§9.5):** test accounts/OTPs, console tokens, trace/device IDs, internal hosts, sidebar handles — describe retrieval & expiry only (no real values), crop tightly, mask before claiming.

## 11. Markdown starter skeleton (progress-report base)

Swap H1 spine for runbooks; add DoD/baseline/claims for boards; keep 0 figures unless paths tangle; replace `〔…〕`.

````markdown
# 〔Module〕 integration status

> [!TIP]
> **Status (〔date〕):** 〔verdict — e.g. client unblocked; awaiting backend staging deploy〕
>
> - **Scope:** 〔target & platforms〕
> - **Verified:** 〔layer + counts〕

## Progress & verification

### Verified capabilities

- 〔layer / OS / baseline / date + result〕

〔Optional figure only for tangled paths〕

```mermaid
flowchart LR
  C[Cloud] --> A[Desktop]
  A --> B[Executor]
  B --> D[Store]
  D --> C
```

## Dependencies & open items

- **[Eng]** 〔gap + unblock condition〕
- **[Product]** 〔options/lean + decider〕

## Next steps

1. 〔action — owner, due date; include security/product〕

- [ ] 〔executable/acceptance item synced with prose〕

## Triage

![Red-boxed GUI entry](entry.png)

| Symptom | Handling |
| --- | --- |
| Device offline | 〔check & restore〕 |

## Baseline & resources

- 〔single short SHA, MR links, [design doc](link)〕
````
