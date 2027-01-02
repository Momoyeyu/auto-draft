# eng-spec · Engineering Spec, Contract & Module Context

Shared rules: [../common-rules.md](../common-rules.md); prototypes: [../ui-prototypes.md](../ui-prototypes.md).

## 1. When to use & boundaries

Direction is set and readers need **runnable, verifiable, code-locatable contracts** — protocol/runtime rules, internal/external ownership, tested vs unimplemented state — for engineers, integrators, and QA: turning PRD items into RPCs/error codes/criteria, splitting cloud runtime vs local process ownership and routing child specs, defining tool schemas/envelopes/budgets/fail-closed rules, or closing milestone deltas.

| Neighbor | Choose eng-spec | Prefer neighbor |
|---|---|---|
| tech-proposal | Selection settled; writing contracts | Comparing options / planning rework |
| decision-alignment | Converged; fixing boundaries | Decisions still open |
| feature-prd | Protocols, codes, boundaries | User value & interactions |
| ops-status | Contracts lead; status one section | Recurring status sync |

| Subtype | Profile | Skeleton |
|---|---|---|
| Module Context spec | Protocol + rules + boundaries + acceptance | Journeys (figures + rule tables) → locators → verification |
| Cross-module hub | Ownership across modules, depth routed out | Role → boundary blueprint → ownership/base → progress → routing |
| Milestone delta close-out | Delta vs baseline/default & guardrails | Delta → in-scope must-pass → acceptance edges (text-only OK) |
| Contract catalog | Full protocol/tool schema set | Capability map → shared contract → per-domain H2 (full schemas offloaded) |

## 2. Title style

Unnumbered noun names, free of emoji/dates/paren stacks: `<Domain> Context` (suite-uniform suffix, e.g. *Account Context*, *Desktop overlay & pinning Context*), Title-Case module names where idiomatic in the document's language (`Manifest Publisher`), or short verb phrases (*Support X*). Default tag-free; `[draft]` removed on promotion; `[demo]`/`[abort]` per convention.

## 3. Narrative skeleton (module Context primary)

```text
Opening: scope/boundary callout (80–260 chars) [required]
         4×2 KV block (upstream / target & branch / linked docs / one-line state) [recommended for module Context]
H1 <Journey 1> (1–3 journeys)
  H2 Mechanism: 1–2-line lead-in + sequence/loop figure
  H2 Rules & boundaries: rule table (units/error codes/ownership) + prototype/live captures
H1 Implementation & API boundaries: code locator table (symbol-based, no lines/SHAs)
H1 Delivery & verification (H2 Acceptance criteria: criterion + status column; progress = supported / to-complete)
H1 References [optional]: uncited sources only (or none when cited inline)
```

(H1–H2 follow common-rules §0.)

Hub: role → blueprint (interfaces on edges) → ownership/existing base → progress → code map → integration/blockers → references (5–6 H1s for small hubs). Delta close-out: 4 short H1s (delta, must-pass scope, acceptance edges, links). Catalog: capability map → shared protocol → per-domain H2 (tool names) → deltas/dependencies → testing, with per-tool detail split out. Keep one code-map/boundary section; ~5 H1s (≤4–5 below 5k); uniform "References" title; checkboxes optional.

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Callout + KV | Claim + hard edges; upstream, baseline, pointer to progress | >400-char block, SHA/MR stuffing, topic drift, disclaimer tail |
| Role / delta | Owns & **explicitly does not own** (*"does not replace runtime tool execution or safety checks"*), delta table | Boilerplate ("this chapter describes…"), target numbers as current, directory card walls |
| Journey flow | Message order with interfaces on edges, switch/offline degradation, tested/pending legend | >20 msgs or nested alt, unimplemented drawn live, table-copy DAGs, clipped glyphs/edges, baked numbers/MRs |
| Rule table | Thresholds with units, codes, execution/check counts; short prefixes (protocol / client / scope) | 500+ char cells, `<br/>` chains, unexplained aliases |
| Implementation | Module × repo path × stable symbols & API edges | Dozens of narrative `file:line`s, repeated SHAs, hollow quote blocks |
| Progress/verification | Contract-aligned / measured / pending bullets (env/build/values); status-tagged criteria | Unscoped "no blockers" (staging-tested ≠ merged), dispatch/ownership diaries (move out), duplicated sections |
| References | Uncited additions + inline mentions linking sections | Top/bottom mirrors, bare "see Ch. 6" strings |

## 5. Diagram recipe & density

Figures carry sequences, state loops, and boundaries (after lead-ins); tables serve lookups (thresholds, codes, locators) without copying figures; images carry UI rule cards & red-boxed captures. Delta close-outs can go figure-free (~3k+ chars) and protocol-only specs need no captures, while multi-party flows should not stay prose-only. Working density **0.6–1.8/1k chars**.

| Trigger | Form & scale | Placement | Count |
|---|---|---|---|
| ≥3 roles or ≥2 error branches | mermaid `sequenceDiagram` (sources retained) | Flow H2 | 1/journey (1–3) |
| Cross-module boundaries & base | SVG blueprint (interfaces on edges) or flowchart LR | Blueprint | 2–4 |
| State loop / fail-closed | `stateDiagram-v2` (≤10 states) or flowchart TD (skip if table suffices) | Contract H2 | 0–2 |
| UI state evidence | Rule card + red-boxed capture | After rule table | 0–3 cards, 2–12 shots |
| Multi-MR fan-out | Table first; short DAG if tangled | Delta/deps | 0–1 |

Strong figures make main paths and revoke/refresh/reject loops obvious with explicit legends (conditions repeated in text) or solid-green tested / dashed-amber pending / gray guarded styling; six-box table-copy DAGs with stretched aspect and broken glyphs should become a table. **Always keep sources with the doc** — imported/converted boards rarely yield editable code back. Lead-ins (`**Live capture (new UI):** …`) can replace captions; cite figures in prose (`**Fig. N** · …`). Verify branch order/codes against tables, sync legends with captures, and fold figure-only limits (e.g. "first 20 items") back into text or drop them.

## 6. Tables, callouts, links, locators

- **Tables:** ~4–6 (module), 1–2 (hub/delta), 5–8 (catalog; >10 invites repetition). Shapes: *Module | Core paths | Symbols & responsibilities (or API edges)*; *Capability/Scenario | Core rule & boundary*; *Scenario | Pass criteria* (+ status); *Axis | Default/baseline | Current mode*; *Source | Input/filter | Exported form | Consumers & state*. Watch cell bloat closely (≤180 chars, split rows/tables).
- **Callouts:** one opening 🎯/💡 block usually suffices (+0–1 for security floor); tables live outside.
- **Links:** heavy inline routing to child specs; opening KV → inline → closing additions only; check same-title IDs; commit-pinned line links in locator/evidence tables.
- **Locators:** recommended (*Module | Repo-relative path | Symbols & responsibilities*, noting lines/SHAs omitted for refactor resilience); inline symbols in mechanisms; SHAs/MRs in baseline/progress.

## 7. Length & formatting

Module Context **4k–7k chars**, hub **4.5k–8k** (dispatch logs excluded), delta **2.5k–4k**, catalog **6k–10k cap** (18k+ overloads). Offload full schemas (keep 5–20-line samples), per-tool child specs, dispatches to task/test docs, and folded merged MRs; progress reads supported/to-complete. Trim items to ≤80–100 chars and paragraphs to ≤120 (≤2 levels). H1 by journey (name H2s after journeys instead of repeated "Full flow"); distinguish *protocol-unimplemented (Unimplemented)*, *in-scope design*, and *pending re-verification*; prefer supported/to-complete over ambiguous "Phase 1/2" wording; text+legends over tinted fills; omit empty code captions and dividers under 5k.

## 8. Recommended shapes

1. **Cross-module hub:** positioning block (no TL;DR label needed) → interface-labeled blueprint → code map → ~20+ inline citations to children; move dispatch/QA logs out and itemize blockers.
2. **Module Context:** opening 🎯 + 4×2 KV → legend-tagged figures + rule tables → symbol locator table → status-tagged acceptance matrix, progress centralized.
3. **Milestone delta (~3k, text-first):** delta table → must-pass → ~4 acceptance guardrails with observations kept in their own section.
4. **UI-bearing contracts:** rule table + protocol-unimplemented color-coded figure + paired redacted captures aligned across queue/acceptance/progress.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Dangling refs / absolute completion lines | "see §5.3" → "no blockers" (unmerged); "to-complete" starting with shipped item; verbatim duplicate sections | Progress as single state source; sweep "see X"/status words after edits; scope blockers; drop empty sections |
| 20k+ per-tool stacking | 10 mirrored tool blocks, unimplemented drawn live, "none pending" vs pending list, 10+ line numbers, source-less boards | Per-tool children, schemas offloaded, sources kept, planned labels, drop absolute lines |
| Mirror citations / drift / bloat | Repeated top/bottom lists; figure order vs table mismatch; "masked" caption over unmasked handles; 500+ char cells | Inline citations w/ links only; reverse-check figure facts; truthful captions; split cells/lists |

## 10. Evidence & honesty specifics

1. Attach source/schema/proto/measurement provenance to thresholds, timeout **units** (ms vs s drifts), codes/order, zero-execution rules, and unimplemented behavior.
2. Dev/staging verification ≠ release-build/mainline verification and branch deploys ≠ merges — scope statements explicitly rather than declaring "no blockers"; mark unchecked items as unobserved, keep estimates dashed; criteria ≠ passed (no untested present-tense claims).
3. Tag `[Eng]`, `[Current scope]` (non-blocking), `[Product]`; keep product open items in text (never baked footers), split/prefix when mixed, no empty tables.
4. Watch figure-only numbers, absolute completeness lines, unlabeled unreleased tools in sample JSON, mocks as real, fabricated alt numbers.
5. Redact (§9.5) fully-masked account tags matching captions; scrub internal domains/build links/record IDs from external copies.

## 11. Markdown starter skeleton (module Context)

Adapt by subtype (§3) and replace `〔…〕`.

````markdown
# 〔Module〕 Context

> [!NOTE]
> 〔Core approach + boundary — e.g. route all sessions through the cloud spine and abort in-flight work on account switch〕

〔Optional 4×2 KV block〕

## Message lifecycle

### Submit & accept

〔Lead-in: actors and branches〕

```mermaid
sequenceDiagram
  participant C as Client
  participant G as Gateway
  C->>G: Submit (epoch)
  G-->>C: Reject stale epoch
  alt Accepted
    G-->>C: Receipt
  end
```

| Scenario | Core rule & boundary |
| --- | --- |
| 〔scenario〕 | 〔rule with units/codes/owner〕

![Live state capture](state-01.png)

## Implementation & API boundaries

| Module | Repo-relative path | Symbols & responsibilities |
| --- | --- | --- |
| 〔module〕 | 〔path〕 | 〔symbols & API edges; no lines/SHAs〕 |

## Delivery & verification

- **Contract alignment:** 〔version〕
- **Measured:** 〔env/build + numbers〕
- **Pending:** 〔re-checks〕

## References

- [Integration test guide](link)
````
