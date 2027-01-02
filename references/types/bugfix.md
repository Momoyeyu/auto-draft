# bugfix · Defect Diagnosis, Fix & Closure

Shared rules and carrier mapping: [../common-rules.md](../common-rules.md). Lengths and densities below use density units (CJK chars at 1×, Latin words at ~1.6×; ≈0.6 words/unit), matching common-rules.

## 1. When to use & boundaries

Closes the loop on an existing defect — **root cause → fix → verification** — for reviewers, QA, and upstream/module owners. Typical triggers: config residue breaking startup after account switches, multi-device rename desync, missing fallback on upstream failures, focus-policy regressions, production crashes/resource exhaustion, update-path failures.

| Neighbor | Choose bugfix | Prefer neighbor |
|---|---|---|
| feature-prd | Fixing deviating behavior with a clear cause | Defining new capabilities/interactions |
| tech-proposal | Minimal/targeted fix for one failure | Architecture rework, selection, batch DAG |
| eng-spec | Cites only fields/behavior tied to cause | Authoring durable module contracts |
| decision-alignment | Cause settled, few decisions | Multiple equivalent options open |
| ops-status | Explaining why it failed and what changed | QA operating/acceptance runbook |

Subtypes:

| Subtype | Profile | Skeleton shift |
|---|---|---|
| Cross-module causal chain | Divergent state/metadata across sources | Standard six sections (§3) |
| Policy/rule/fallback fix | Missing or misjudging rule | Policy table; validation merged into Testing; redacted traces in Follow-ups |
| Interaction/policy adjustment | Intent sound, edges misfire | "Fix plan" → "Adjustment", isomorphic before/after pair |
| Lightweight diagram-led fix | Single race/timing skew | Symptom → current → plan → tests; paired sequences carry the story with lead-ins |
| Aborted/archived | Fixed elsewhere or withdrawn | `[abort]` prefix + one-line archival notice |

## 2. Title style

- Prefer a causal statement: `fix: <trigger> leads to <symptom> → <failure>` (e.g. `fix: stale model config after account switch breaks agent startup`).
- Short topic titles (e.g. *Focus policy adjustment*) fit policy adjustments; `<Product/Module> | <mechanism> → <impact>` also works with clean spacing and conjunctions (write "and" over "&").
- Tags: `[abort]` at the very front with an opening archival note (dropped from delivery builds); never pair with "(deprecated)". Reserve `[draft]`/`[demo]` for actual drafts/demos placed first (not stacked on `fix:`) and remove before QA. Keep titles free of numbering, emoji, stacked parentheses, and build/MR IDs.

## 3. Narrative skeleton (ordering, not slots)

```text
Opening callout [optional]: problem / key judgment / boundary (≤3 short bullets; omit for tiny fixes)
H1 Symptoms [required]: trigger conditions + ruled-out counterfactuals + concrete case (red-boxed capture / timeline)
H1 Diagnosis [required]: causal chain in inline-code symbols + rejected hypotheses
  H2 Key evidence / divergent fields [optional]: evidence or field-mismatch table
H1 Reproduction [required]: baseline builds + 3–5 steps + observable signals & non-repro boundaries (fold into Symptoms for tiny fixes)
H1 Fix plan [required]: diagram + change & invariant ("unchanged") table + known limits ("Adjustment" for policy changes)
H1 Testing [required]: one-line MR/build entry + acceptance matrix (scenario / criteria / status) + tested & untested scope
H1 Todo [optional]: 4–7 top-level checkboxes (separate build shipped / handed to QA / regression passed)
H1 Follow-ups [optional]: upstream reports, redacted traces, appendix (last)
```

H1–H2 denote document section levels (`##`/`###` under a Markdown `#` title; common-rules §0).

Merge synonymous sections ("Validation" and "Testing" into one comparison matrix). Typically 5–6 H1s (≤5 below 2k chars); H1+H2 only. Close on Todo/Follow-ups without a summary chapter or mirrored link list.

## 4. Section-by-section selection

| Section | Include | Watch out for / cut |
|---|---|---|
| Opening callout | Trigger+failure, root cause, open boundary (or none) | Outline repetition, invented "top risk", AI-disclaimer paragraph, mismatched celebratory icon |
| Symptoms | When it triggers, ruled-out confounders, red-boxed evidence | Background padding; screenshots that fail to show the claimed fault |
| Diagnosis | Location → mechanism flaw → effect with inline symbols; **product edge vs defect** separated | Narrative line numbers/SHAs; numbers printed on diagrams; "see relevant code" with no mechanism |
| Reproduction | Both/related builds, steps, non-repro statements | "Older version" vagueness; transcribing diagram steps into lists; duplicated screenshots |
| Fix plan | Core mechanism diagram, invariants/side effects/limits; synced to final diff | Stale plans after scope growth; triple coverage (diagram+table+steps); lead-in-less boards, dual titles, pseudo-code echoing code blocks, stray `**` in XML |
| Testing | Build scope, status-tagged acceptance matrix, platforms/evidence | Estimates as pass thresholds; mixing tested/untested/NA; appending CI/SHA/review logs when only asked to update build links |
| Todo | Actionable steps matching prose state | QA items checked pre-verification; "MR pending" left on archives; diaries in checkboxes |
| Follow-ups | Time windows, redacted traces, rollback steps | Trace dumps squeezing the body; empty captions; raw IDs; stray CI notes mid-thread |

## 5. Diagram recipe & density

Diagrams carry **causal chains, branching sequences, policy deltas**; red-boxed captures prove the symptom occurred; tables hold acceptance/constraints; Todo needs none. **Zero diagrams is valid** for policy fixes covered by one policy/acceptance table + one evidence capture; the failure mode is long prose-only write-ups with neither figures nor tables.

| Trigger | Form & scale | Placement | Count |
|---|---|---|---|
| Cross-device/process order & branches | mermaid `sequenceDiagram` (≤6 lifelines, ≤15–20 messages, ≤1 alt level) | Fix plan | 1 (paired: 2) |
| Policy/decision adjustment | Isomorphic before/after mermaid `flowchart TD` (8–12 lines) | Diagnosis + Adjustment | 2 (paired) |
| Dormant → trigger → blow-up arc | Timeline (SVG or mermaid LR, 3–5 stages) | Symptoms | 0–1 |
| Visible error proof | Tight red-boxed screenshot + short caption | Symptoms | 1–2 distinct |
| Latency window shift | Proportional duration bars (measured vs estimated colored & labeled) | Fix plan | 0–1 |

Working density: **0.5–1.8 visual blocks/1k chars**. Verify diagram APIs/thresholds against the final diff (`.has(` vs `.includes(`), label estimates everywhere (text/figure/table), sync legends with tables/todos, match captions to pixels, keep 4×5 relations in a table rather than line-numbered card boards, and keep figure sources editable.

## 6. Tables, callouts, links, code locators

- **Tables (1–3 recommended):** acceptance matrix near-required. Useful shapes: *Scenario | Pass criteria after fix* (+ narrow *Status*); *Stage | Mechanism flaw | Impact*; *Store | Key fields & role | Divergence cause*; *Module | Change | Design constraint*; *Evidence | Live reading | Conclusion*; *Item | Current behavior*. Separate tested from untested, list non-repros apart, note build limits beside build links.
- **Callouts (0–1, max 2):** red/warm or blue opening block for complex fixes; zero is fine. Default new/rewritten fixes to one compact conclusion block while keeping existing local edits untouched; risk blocks carry real boundaries only.
- **Links:** cite upstream pages in Symptoms/Diagnosis (no top/bottom mirrors); crash/log links in Symptoms with time windows; MR/build links atop Testing; commit-pinned `#L` links at diagnosis end/evidence tables with filename anchors.
- **Code locators:** single-point/policy fixes omit locator tables; when crossing ≥3 modules, add *Module | Repo-relative path | Symbols & responsibilities* (no lines/SHAs by default; common-rules §9.3–9.4).

## 7. Length & formatting

Target **1.8k–3.5k chars** (complex ≤4.5k; lightweight diagram-led 600–1.2k). Trim duplication and offload traces/secondary evidence when over. Single-level lists (items ≤80 chars, watch 120; paragraphs ≤90 chars). Archives state their reason in one note line; identifiers in inline code; MR links inline rather than in blockquotes; bullets as `- **Short verdict:** one sentence`; no full-cell status fills; multi-path cases (A–D) keep one order/naming throughout; code blocks carry non-empty captions or none.

## 8. Recommended shapes

1. **Policy-fix loop (no diagrams):** short callout → symptoms → missing rule → repro → policy table → testing separating injected/constructed checks from live runs, rollback/retention noted (1.8k–3k).
2. **Cross-module causal chain:** divergence table + sequence diagram explaining why lower layers stay untouched + ~7-row acceptance matrix (callout optional; include untested modes/offline caveats).
3. **Compact timeline (~2k):** TL;DR + failure arc timeline + constraint table, with figures, table, and todos covering the same scenarios.
4. **Edge-policy adjustment:** explicitly framed as a design-edge refinement with an isomorphic pair and safety boundaries matching final behavior.
5. **Lightweight fix (~500–1k):** paired sequences + 3-scenario table, each figure introduced and test links attached.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Triple-told mechanisms | 7k+ chars, ~180-char items, figure/list/steps repeating | 2.5k–3.5k, one carrier per mechanism (duration bars + main diagram + exception table) |
| Estimates posed as measured | "17s → 1–2s" / "≤3s" stated as achieved, caveat only in footnote | Mark estimated in text/figure/table with basis; align status column with todos |
| Oversized sequences / stacked boards | 40+ line sources, ultra-tall canvases, clipped notes | ≤15–20 steps; main path + exception table |
| Figure/diff or caption drift; duplicate images | `.has(` vs `.includes(`; "install failed" over running UI | Diff-check figure symbols; dedupe images and verify captions |
| Status drift / flat heading soup | Callout "needs regression" vs closing zero recurrence; H2-only | Sync callout/tables/todos on state change; H1 skeleton |
| Unstructured evidence | 0 tables/figures/inline code, 5 inline SHAs, stray CI notes | SHAs to baseline, add observation table, move notes to links (keep candid "reproduced growth, stopped before crash") |

## 10. Evidence & honesty specifics

(General hygiene in common-rules §9.5.)

1. Ground causes in symbols, snapshots, or logs; mark inferences; match figure APIs/thresholds to final diff.
2. Record both builds/environments for repro; state where crashes were not reached; keep non-repro lists separate from tested ones.
3. Give same-basis measurements; label estimates everywhere and keep figures from introducing unstated gains.
4. Pair "fixed/verified" with method, platform, build (injected vs device, unit vs physical); note local-only testing without CI; QA handoff ≠ acceptance passed.
5. Note log windows/timezones (don't sum overlaps), label rollback checks as such, admit unretained logs, avoid file mtimes as exact event times.
6. List side effects under known limits; split mixed ≥3 open items into engineering gaps vs product choices, or write "None".
7. Frequent leaks here: real user/install/workspace IDs in JSON appendices, account chrome/full desktops in captures, credentials in URL queries.

## 11. Markdown starter skeleton

Trim `[optional]` parts by subtype and replace `〔…〕` with verified content.

````markdown
# fix: stale config after account switch breaks startup

> [!NOTE]
> - **Problem:** 〔trigger + failure; drop block for tiny fixes〕
> - **Root cause:** 〔one-line cause〕
> - **Open items:** 〔remaining items or none〕

## Symptoms

〔Trigger, ruled-out confounders, concrete case〕

![Red-boxed error](err.png)
*Error surface on account switch*

## Diagnosis

- **〔Root cause〕:** 〔location → mechanism → effect using `symbols`〕

### Key evidence

| Evidence | Reading | Conclusion |
| --- | --- | --- |
| `config.json` | 〔residual value〕 | 〔attribution〕 |

Related: [Upstream investigation](link)

## Reproduction

1. 〔baseline build/commit〕
2. 〔steps〕
3. 〔observed signal & non-repro boundary〕

## Fix plan

〔Lead-in for diagrams; keep figure numbers in prose〕

```mermaid
sequenceDiagram
  participant U as Client
  participant S as Local service
  participant D as Remote store
  U->>S: Update request
  alt Valid and remote ready
    S->>D: Write & confirm
    S-->>U: Broadcast new state
  else Not ready / failed
    S-->>U: Keep old value + reason
  end
```

- **Invariants & side effects:** 〔what stays unchanged, limits〕

## Testing

**MR:** [!123](https://example.com/mr/123) 〔build links; tested/untested platforms〕

| Scenario | Pass criteria | Status |
| --- | --- | --- |
| 〔scenario〕 | 〔criteria〕 | Measured |

## Todo

- [x] Fix verified locally
- [ ] Regression acceptance

〔Optional follow-ups: redacted trace ≤30 lines with caption〕
````
