# Collaboration, Confirmation, and Revision Workflow

Load when batching documents, editing shared online docs, coordinating with requesters/reviewers, handling pointed revision feedback, or writing with multiple agents. For single fresh drafts, [common-rules.md](common-rules.md) plus the relevant `types/<slug>.md` suffices. Tool-specific read/write commands follow the chosen document platform's own docs and tooling.

## 1. Before drafting: reader, lens, and sample-first batching

- Fix three things (asking only what cannot be inferred): **document type** (per SKILL.md routing), **audience & moment** (design review, product decision, implementation, QA, cross-platform alignment, status sync, handoff), and **lens** (product-behavior vs implementation vs research-evidence).
- **Implementation/Context specs take the implementation lens:** state what UI and logic change, which APIs/streams they bind, and which contracts are present or missing, organized as *capability → sub-feature*. (A common miss: format-complete prose that still leaves engineers unable to build.)
- For multi-doc batches, major rewrites, or a first run of a new skeleton, draft a **short alignment note / one sample section** before scaling:
  - target audience & lens; organizing axes and split/merge basis;
  - reference docs supplied by the requester and what to borrow vs adapt (§2);
  - check strength — default is one first-hand self-check plus human review, no reviewer rounds;
  - explicit requester words vs agent proposals (label each), and one-off constraints vs durable rules.
- When scope is clear or the requester supplied references/authorization, **execute directly**: skip redundant confirmations and extra sign-off gates, and report on completion. Directional approval still requires per-section completeness and diagram quality at delivery.
- Proceed on reasonable defaults with notes in the delivery note when facts are merely missing; ask concisely in one consolidated message only when truly blocked (target/permission unknown, product tradeoffs open, shared/irreversible actions).

## 2. Learning from supplied references

"Follow this doc's format/outline" misses half the ask when you copy headings only:

- Extract **selection & pacing** (recap vs depth layering, where links carry depth, how open items and validation are presented) alongside **layout habits** (list depth, table shapes, figure placement/lead-ins, reference style).
- Separate portable habits from specimen-specific artifacts (fixed slot rows, program-specific stage names, status prefixes) and confirm which layer is being borrowed: "tone/style" keeps diagram-led form where the type calls for it, while "match the exemplar's format" carries skeleton and selection together.
- Apply common-rules §10 first; a tidy specimen can carry defects that should not propagate.

## 3. Confirmation and authorization boundaries

| Situation | Default action |
|---|---|
| Clear or already authorized work (editing one's own designated doc, running an agreed checklist) | Execute and report once — no extra switches or approval rituals |
| Exploration ("discuss first", "show me after editing") | Keep output in draft/discussion; wait for an explicit go before coding or syncing outward |
| Open design/cross-team tradeoffs, others' or shared canonical docs, irreversible/external actions (publish, delete, overwrite) | One concise message: bottom line, options, recommendation, impact; proceed once approved without re-asking |
| Routine derivable items, already-decided questions, temporarily unreachable dependencies | Take the simplest reversible default and note it; surface genuine decisions in a dedicated, explicit ask rather than burying them under "default adopted" |

**Three admission questions for open/blocker lists** (filters out invented blockers):
1. Do first-hand contracts, PRDs, code, decision logs, or comments already settle it (explicitly or by derivation)? → State it and link.
2. Is it *defined but unimplemented*, or *not yet specified* — and can the client handle it locally? → Say which and note what was checked.
3. Only real, owner-decided items are listed: one short block each with current vs proposed behavior, crisp options or yes/no with recommendation and impact, and evidence. Once decided, fold into the body/decision log and close.

State "None" plainly where none exist (keep fixed section names), and delete empty placeholder sections. Keep requester-mandated conventions (deliberate tags, ordering) in force, and re-check the original brief periodically to prevent drift.

## 4. Revision discipline for shared and long-lived documents

- **Write to the live destination:** author into the actual document system with editable sources/diagrams rather than disposable side artifacts. Use private scratch drafts for exploration or bulk audits, then merge via **one owner serially** — concurrent block edits by multiple agents collide on revisions/IDs.
- **Keep only durable content:** current facts/plans/decisions/status, upcoming work, and evidence readers need; route review notes, debugging diaries, edit trails ("previously…", "not X but Y"), quoted instructions, and disclaimers into revision actions instead of the page (block rules in common-rules §2–§3).
- **Handling superseded content:** rewrite or drop retired/invalid statements in place (keep version history when requested); fold mistaken-but-real discussion batches into an end-of-doc dated archive when context matters, noting effective counts separately. Pull the latest revision before editing and use local/block edits so manual headings, comments, comment-anchored blocks, and adjusted captions survive (move rather than delete commented blocks; never resurrect human deletions or wholesale overwrite). Pause and ask if a page was created in the wrong shared space.
- **Content contrasts vs edit history:** migrations/refactors/design evolutions *do* present before→after ledgers, comparison tables, layer diagrams, and DAGs (that is the content). Version history itself lives in git/platform revisions — relay edit summaries to the requester directly and link deep diffs rather than narrating edits or creating diff-tracker docs.
- **Consistency on every edit:** integrate changes where they belong rather than appending chapters, and avoid parallel "internal/external" copies of sections. Grep shared facts/status across the doc after editing and commit local/block changes back.
- **Durable body, rolling status:** keep requirements/contracts/target state independent of current commit and stage; hold rolling builds, MR trackers, and test results in one compact status section (latest package + link). Small fixes live in their MR/PR description rather than spawning docs.
- **Todos vs follow-ups:** track implementation steps as top-level tasks and update the PRD body once verified/agreed so QA reads what shipped (keep empirical notes in test/handoff artifacts unless asked to update the spec). Out-of-scope or upstream-blocked items go under follow-ups labeled defined-but-unimplemented vs unspecified.
- **Hubs and child pages:** hubs hold recap, boundaries, ownership, and routing; children hold depth and rolling updates without restating background; each blocker lives once; cite/link each reference once and rely on platform outlines/indexes over static body TOCs.
- **Split and merge by real deltas:** follow upstream boundaries and behavioral differences — merge similar flows with alt branches, delta tables, or side-by-side panels, splitting only when differences are substantial (balance against overly long monoliths without inventing arbitrary domains).
- **Handoffs and sync docs:** lead with recap (stage, dependencies, next actions), give owners explicitly (neutral narration elsewhere), and write handoffs so a successor can operate independently — goals, context, links, state, branches/MRs, deliverables (work facts rather than agent meta-rules).

## 5. Review and verification

- **Default chain (no reviewer rounds):** single-pass first-hand grounding → `check_doc.py` → rendered figure/screenshot inspection → read-back/diff → human review/spot check. Formal cross-review adds hallucinations and format-focused churn; add rounds only when explicitly requested, verifying against code/contracts/facts.
- **Layering:** BLOCK covers red lines and structural invariants (secrets, disclaimers/meta notes, hand-numbered headings, ASCII art, figure numbering, deep lists, malformed callouts/XML, SVG hazards, panel parity); WARN/INFO cover style heuristics (do not bend accurate content or mandated formatting to zero out WARNs, nor require `--strict` by default).
- **0 BLOCK ≠ good content:** review with common-rules §10 for lens, completeness (links, entry points, edges, data), figures that genuinely carry mechanisms, and verified claims — opening every exported figure/screenshot to inspect.

## 6. Turning pointed revision feedback into edits

Feedback works through its concrete violation and demanded artifact, not its intensity. When criticized, locate the violation and repair it without debate; generalize into principles and diagnostic questions rather than brittle bans.

| Feedback pattern | Root issue | Repair / habit |
|---|---|---|
| "So much text, yet the key links/info are missing" | Length without must-have anchors/artifacts | Lead with core deliverables (before→after ledger, layered/flow diagram, links); audit each section for lost decisions; 1-minute self-test on the core questions |
| "You wrote my instructions / role chatter into the doc" | Dialogue/process leakage | Filter fact vs conversation; restate neutrally in current-tense terms |
| "Unreadable headings / walls of text" | Slogan headings, unlayered structure, unapproved scope/schedules | Short noun headings; organize along data/capability flow with diagrams; exclude unapproved commitments |
| "Don't fob me off with ASCII/gray boxes" — or mis-split diagrams | Low-fidelity graphics; drawing for volume across invented domains | Pick per common-rules §7 with high-fidelity SVG/mermaid from code/designs; merge sibling flows with branches; keep brief recaps; inspect renders |
| "Deletions keep coming back / you overwrote hand edits" | Stale pulls, wholesale overwrites, resurrecting deletions | Pull & compare first, edit locally/blocks, learn selection alongside format |
| "Claimed done without checking" | Stale figures, mock presented as real, unverified claims | Ground each claim and base ref; label gaps honestly (static vs live, mock vs real); sync figures/data |
| "Fake blockers/decisions; renamed blocker sections; defensive padding" | Unread sources, dressed-up unknowns | §3 admission questions + checked-scope notes; keep section names and plain "None" |
| "Format passed, content wrong; review rounds went haywire; over-splitting" | Slots treated as content, format-only reviews | Fix lens first; default no reviewer rounds; split on real deltas |
| "Why re-confirm / overcomplicate / stall" (or the opposite overreach) | Extra gates vs unauthorized moves | Apply §3 table |
| "Written too rigidly / overfit to one template" | Post-critique hard quotas/bans | Write principles and diagnostics; keep task-local constraints out of shared templates |

## 7. Precedence, calibration, and one-off constraints

- **Authority order:** requester's own words & explicit directives > type-specific guidance > general habits. Relayed task sheets often turn preferences into quotas (summary length caps, zero parentheses, forced slots); attribute authorship honestly and label agent-chosen thresholds as recommendations.
- **Contain one-off constraints:** one-time-delivery mandates, pinned SHAs, or per-task ordering stay in the brief rather than entering shared rules.
- **Keep conditionals explicit:** brevity vs completeness, recap vs survey depth, splitting vs merging, symbols vs locators, tables vs figures, review vs single-pass all branch on context above.
- **Observation vs invariant:** sparse heading emoji is a style signal (INFO), vector-safe SVG content protects renderer output (checked strictly), and preserving commented/manual blocks is a collaboration invariant.

## 8. Writing with multiple agents

- **Plan the DAG first:** estimate parallelism, merge overhead, and determinism — optimize quality and wall-clock rather than agent count. Parallelize scanning/research slices; serialize authoring/merging of each doc under one owner; freeze shared skeletons/contracts before parallel branches.
- **Roles and verification:** doc owner drives structure/editing, engineers supply/confirm code facts, QA validates independently against the original ask and delivered build; coordinators sample outputs and guard diagram quality rather than rubber-stamping.
- **Dispatches & relay:** give self-contained briefs (goal, verified input excerpts, constraints, verification, destination, handback format) within tool rate limits; specify reader questions and contracts rather than "be thorough" or component quotas (note any `file:line` evidence requests as for working notes, rendered as symbols in prose). Relay verified facts and verbatim directives only, labeling unverified items.
- **Start from canonical artifacts:** pull verified conclusions and requirements from linked documents and read-only retrieval rather than replaying prior sessions' transient constraints.
- **External comments/MRs/issues:** when authorized, reply tersely on technical merits near the thread, check audience and irreversibility before posting, and follow the requester's/team's current collaboration rules.
