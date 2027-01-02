# feature-prd · Feature Specification (PRD)

Shared rules: [../common-rules.md](../common-rules.md); UI prototype figures: [../ui-prototypes.md](../ui-prototypes.md).

## 1. When to use & boundaries

Defines scope, interaction, and acceptance of a new feature/capability for product, design, engineering, and QA: demo bad cases turned into interaction rules and tool contracts, early concept/authorization drafts, permission/flow redesigns, integrated demo specs, or mini delivery tickets.

| Neighbor | Choose feature-prd | Prefer neighbor |
|---|---|---|
| bugfix | Defining new behavior | Fixing a defect (`fix:`) |
| tech-proposal | Scenarios, interactions, acceptance | Refactor/migration plans & MR DAGs |
| eng-spec | Interaction with key contracts | Schemas, error codes, runtime contracts |
| ui-alignment | UI designed alongside new mechanism | Visual diff walkthrough of existing UI |
| ops-status / product-intro | Defining intended behavior | QA/rollout sync, or promotional intro |

Subtypes:

| Subtype | Profile | Skeleton emphasis |
|---|---|---|
| AI capability / tool PRD | Tool contracts + measured bad cases | Interactions + bad cases → tool contracts (H3) → prototypes |
| Early concept / authorization draft | Decisions & safety rules first | Decisions → interactions → mechanism & red lines → negative prototypes → open items → acceptance |
| Permission/flow redesign | Least-privilege model & unified prompts | Problem → permission model → unified flow → impact → testing |
| Integrated demo PRD | Product + tech/progress together | Core + technical plan & progress sections |
| Mini delivery ticket | Small upgrade/fallback tweak | Context → changes (completed tense) → testing (screenshot walkthroughs → [ui-alignment](ui-alignment.md)) |

## 2. Title style

`feat: <module capability>` (e.g. `feat: workspace handoff flow`, `feat: voice dictation focus & shortcuts`) or a plain feature name consistent within a suite. Optional single leading tag: `[draft]` until decisions/diagram alignment/blockers close; `[demo]` marks a value-validation demo and pairs with explicit non-goals and platform limits (body never explains the tag; removed on formal release). `[abort]`/deprecation only for archives. Unnumbered, no emoji or parenthesis stacks.

## 3. Narrative skeleton (ordering, not slots)

```text
Opening value callout [required; optional for mini]: 1-sentence value + key boundary (40–80 chars/words of equivalent density)
H1 Context [required]: pain point & cost, scenarios, core decisions (drafts may open with Decisions), scope & non-goals
H1 Behavior & interactions [required]: H2 per journey/capability; permission/failure negatives; measured bad cases → expected [optional]
H1 Mechanism & contracts [required; fold into interactions for short specs]: sequence/state/permission rules & safety red lines; tool contracts (H3) for AI capabilities
H1 Prototypes [optional]: H2 by screen ranges (01–04 happy path, 05–08 negatives; happy path required when section exists)
H1 Impact surface [required]: repos/modules, platform limits, rollout/rollback, compliance/NOTICE
Progress [optional]; H1 Acceptance & testing [required]; Open items [optional]
Follow-ups (ordered list) or Todo (task boxes) [optional]; New references [optional]
```

(H1–H3 follow common-rules §0.)

Synonyms (Context/Background, Mechanism/Tech plan, Testing/Acceptance) — pick one set, never duplicate. Organize by journeys/capabilities rather than a fixed "UI / API / missing APIs" triad. H1 counts: ~4–6 below 2.5k chars, 6–8 at 3k–7k, 8–9 near 9k (splitting a 1.5k draft into 8 H1s feels fragmented); split H2 past ~600 chars or ≥3 sub-scenarios; H3 for tools/APIs/platforms/UI parts. Close with follow-ups, task boxes, or new citations only (rely on platform navigation).

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Value callout | 1-sentence value + 1–2 edges (tens of chars is plenty) | Forced TL;DR padding, invented risks, AI-disclaimer tail (remove that line only) |
| Context/decisions | Cost of pain, user scenarios, settled choices, inline upstream links | Buzzwords, meeting chatter, "comments welcome" tails |
| Interactions | Scope/non-goals, journey H2s, failure negatives, measured bad→expected pairs | Re-listed symptoms of one issue (merge) |
| Mechanism/contracts | Sequence/state figures, permission sets, rollout/fallback, safety rules (*credentials stay out of model context; host records provenance*), 5–20-line key snippets | Narrative file:line/SHAs, 300+ char bullets, full schema dumps (move 10+ JSON blocks to contracts) |
| Prototypes | Lead-in noting state & mock data, happy + negative screens, nearby design links | "Pending redraw" sticky notes in finals, second screen-numbering layer, screen copy contradicting rules |
| Benchmark (optional) | 1 pinned competitor version + difference figure/mini table | Spec copy-paste, unpinned lists |
| Impact | Modules, platform exclusions, rollout/rollback, compliance | Listing unsupported platforms as available |
| Progress (optional) | Baseline commit, builds, scoped measurements & limits | Mixing planned/done tense, build logs, stale dates |
| Testing | Entry links, steps, negative criteria, current tested state | Unverified items as must-pass (state prerequisites), tests for unadapted builds, gate-only checklists |
| Open/follow-ups/todo | Verification method or option recommendation per item; honest unchecked items | Mixing engineering gaps with product preferences; checking "replace later" boxes |

## 5. Diagram recipe & density

Mermaid for sequences/handshakes; prototype SVGs for multi-state UI (replacing state enumeration); tables for fallback/platform/acceptance matrices; red-boxed live captures for bad cases and short mp4 for motion. Shipped builds warrant at least one live capture; zero figures is fine for minimal tweaks without new UI/flows. Aim **0.8–2.0 visual blocks/1k chars**.

| Trigger | Form & scale | Placement | Count |
|---|---|---|---|
| Handshake / single mechanism | mermaid `sequenceDiagram` (main ≤15–20 msgs; local 4–10 + Note) | Mechanism / tool H3 | 1–3 main; 2–6 local |
| ≥5 confusable states | `stateDiagram-v2` (≤8–10 states) | Mechanism | 0–1 (dedupe vs tables) |
| ≥3 UI states | Prototype SVG per [ui-prototypes.md](../ui-prototypes.md), badges matching IDs | Screen-range H2 | 1–2 draft, 2–6 formal |
| Measured bad cases | Red-boxed live screenshot + short caption | Inline with item | 0–6 |

Reconcile sequence gates/states and prototype copy against rules (no post-send running states skipped, invented timestamps, or stray replies); captures show the claimed symptom; mock data is labeled (kept and explicit); render/prototype images are never presented as live test evidence; figures carry no baked "Fig. N" or second screen IDs; oversized graphs (8 branches / 25 msgs) split into main flow + exception table.

## 6. Tables, callouts, links, code locators

- **Tables (0–4):** relational data only; zero-table drafts often read best. Shapes: *Scenario | Mac default | Windows default | Behavior*; *Action | Minimum permissions | Prompt style*; *Scenario | Handling | User feedback*; *Module | Change | Code reference*; *Scenario | Pass criteria*. Cells ≤180 chars (split above ~340); opening 4×2 KV only for shared baselines.
- **Callouts (1–2 typical):** opening `NOTE`/`TIP` (40–200 chars), `WARNING` for exclusions/risks; 0–1 for short/mini specs.
- **Links:** upstream at Context (at most one "From …" quote bar), sub-scopes inline, design links per prototype group (no link dumps or bolded native mentions); commit-pinned `#L` links inside tables with descriptive anchors; clickable official links; no mirrors.
- **Locators & hashes:** locator table optional; multi-module work may add *Module | Repo-relative path | Symbols & responsibilities* (no lines/SHAs; never mock paths). Symbols inline; hashes/build numbers confined to baseline/testing (`Build #949 (macOS)`, distinct from MR IDs).

## 7. Length & formatting

Core target **2.5k–5.5k density units** (CJK chars / ~0.6 words per unit; density of new info governs length): AI capabilities 5k–9.5k, early drafts 1.2k–2.5k, permission/flow 2.5k–5.5k, integrated demos 5k–9k (dedupe & offload contracts first), mini 0.8k–1.5k. Over budget: replace prose with diagrams, state thresholds once, move schemas to contracts, split sub-PRDs. Items average 40–80 units; ≤2 list levels. Screen H2 prefixes `01–04`; tool H3 names (figure + list + short snippet, no H4); `- **Label:** short clause`, quoting UI copy per the product's own style; quotes stay quotes; plain status words; embed previewable videos with type metadata.

## 8. Recommended shapes

1. **Capability/tool PRD:** scenarios → scope → interactions & measured bad-case pairs → pinned comparison → tool diagrams + contract summaries → screened prototypes → impact → acceptance → explicit exclusions (cross-user/cross-platform); fix numbering and screen-vs-rule parity, offload full JSON.
2. **Early draft (~1.5k):** crisp value block → decisions → interactions → negative prototypes → sequence & red lines → honestly-labeled open items → acceptance, at 5–6 H1s with no stale notes.
3. **Permission/flow PRD:** problem → permission model → unified sequence → code-anchor table (commit-pinned anchors) → acceptance, annotating any design-annotation conflicts.
4. **Integrated demo PRD:** core + tech/progress sections + cross-platform/fallback tables with progress, impact, and tests reconciled (§9).

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Platform testability contradictions | Windows entry closed / arm64-only build yet Windows install required in tests | Split "testable now / after adaptation"; reconcile impact/progress/tests |
| Planned vs completed tense mix | Changes planned while oversized validation section logs done + impl | Past-tense changes, validation folded into testing, checkbox sync, hashes to baseline |
| Prototype/sequence drift | Invented screen lines; renders passed off as live captures; all-done todos | Screen/gate audit, mock labels, honest capture labels, uncheck pending |
| Overloaded single figure | Ultra-tall 8-branch / 25+ msg diagram repeating text | ≤20 msgs; main diagram + exception table |
| Disclaimers / bloated entries / hash scatter | AI tail in value block; >100-char items, skipped numbers; inline SHAs | Drop disclaimer line; trim & number cleanly; SHAs to baseline/testing |

## 10. Evidence & honesty specifics

1. Source platform availability, permission/OS behavior, text-processing semantics, API fields, and pinned competitors (with official links).
2. Mark type-declaration-only capabilities, untested devices, and latency estimates (with sample/network basis, small samples flagged non-SLA) and prerequisite-bound acceptance items; avoid blanket "fully compatible".
3. Group or prefix ≥3 mixed open items (`[Eng]`/`[Product]`) for readability without disguising engineering gaps as taste calls.
4. Frequent overreach: prototypes presented as shipped/verified behavior, invented sequence gates, "all reproduced" without actors. Keep mock labels and mock paths out of locator tables.
5. Redact (common-rules §9.5) out-of-box names/accounts, real internal demo hosts/identifiers, and unnecessary @mentions.

## 11. Markdown starter skeleton

Drop unused blocks (e.g. Prototypes when no UI changes) and replace `〔…〕`.

````markdown
# [draft] feat: workspace handoff flow

> [!TIP]
> **Value:** 〔who gains what, where — e.g. confirmed execution on cross-workspace handoff〕

## Context

- **Gap:** 〔pain & cost〕 ([upstream ask](link))
- **Scope & non-goals:** 〔boundaries〕

## Behavior & interactions

### Initiate & receive

1. 〔trigger steps, UI copy quoted〕
2. 〔permission feedback〕

![Bad case capture, red-boxed](badcase.png)

## Mechanism & contracts

```mermaid
sequenceDiagram
  participant U as User
  participant S as Service
  U->>S: Initiate handoff
  alt Authorized
    S-->>U: Receipt
  else Denied
    S-->>U: Reason
  end
```

| Scenario | Handling | User feedback |
| --- | --- | --- |
| Unauthorized | Refuse write, keep draft | "Not handed off" |

## Prototypes

### 01–04 Happy path & negatives

〔Prototype exports with one lead-in each; mark mock data〕

## Impact surface

〔Modules, platforms, rollout/rollback, compliance〕

## Acceptance & testing

〔MR/baseline + acceptance matrix〕

## Follow-ups

1. 〔direction; tag [Eng]/[Product] when mixed〕

- [ ] 〔unfinished item matching prose state〕
````
