---
name: auto-draft
description: Write, revise, and review technical and product documents in Markdown or any rich-text document platform. Routes each task to one of 10 document templates — bugfix postmortem, feature PRD, UI alignment review, engineering spec/contract, technical proposal, decision record, research survey/benchmark, product/code teardown, product introduction, and ops/handoff/QA runbook — backed by shared writing rules, diagram and UI-prototype specs, and an executable checker. Turns rough or AI-padded drafts into documents where one diagram carries each mechanism and short sentences state tradeoffs and boundaries. Not for spreadsheet/database operations or verbatim meeting transcripts.
---

# auto-draft · Document Writing

Aim for a document that earns its reader's time: each mechanism reads clearly from one diagram, short sentences state the tradeoffs and boundaries, and every section adds something the reader uses to decide or act. A complete outline is the starting point, never the goal.

All templates and rules are tool-agnostic and written around Markdown primitives — headings, GFM tables, fenced code, mermaid blocks, callouts/quotes, task lists, links, and images. On rich-text platforms the same content maps onto native blocks (see `references/common-rules.md` §0). Where the document lives — an online link, a wiki page, or a local file — is chosen by the user at request time.

## Core Principles

1. **Route before drafting.** Pick the document type from the table below and follow its skeleton and diagram recipe. Include the elements that serve this document's readers; depth comes from evidence and clarity, not from filling slots.
2. **Carry structure in diagrams.** When content spans multi-step causality, cross-process interaction, state transitions, layered dependencies, or before/after differences, let one well-scoped diagram answer one question, with short prose explaining why and where the limits lie. Reserve ASCII art for small file-tree sketches.
3. **Keep the page current and self-contained.** State verified facts, decisions, and boundaries as the single current truth, revise in place as things change, and keep verified status ("tested", "awaiting validation", "illustrative data") explicit and accurate. Rewrite guidance, review chatter, AI disclaimers, and personal permission notes stay out of the document.
4. **Ground every claim.** Tie behavior, metrics, versions, and competitor statements to first-hand evidence with clear provenance; label estimates and inferences; redact accounts, credentials, test identifiers, and device/workspace details from screenshots and appendices.
5. **Write for scanning.** Short noun/verb headings with no hand-numbering, two-level lists, one idea per item, compact tables with crisp cells. Short atoms read faster than dense paragraphs.
6. **Check before delivering.** Run `scripts/check_doc.py`, clear BLOCK findings, inspect every rendered figure, self-review against the rubric, edit existing documents locally (preserving manual edits and comment anchors), and read back or diff the result.

## Workflow (load progressively)

1. **Identify type, readers, and inputs.** Use the routing table (borderline cases in the last column), name the decision or action the reader needs to take, and gather verified inputs — code, logs, designs, measurements, first-hand sources. Offer a labeled recommendation when an open point is well-supported.
2. **Read** [references/common-rules.md](references/common-rules.md): format mapping, quality bar, what earns space, slop patterns, diagram rules, evidence/code-locator/redaction norms, rubric, checklist.
3. **Read one type guide** in `references/types/<slug>.md`. When drafting interface prototypes or stateful interactions, also read [references/ui-prototypes.md](references/ui-prototypes.md).
4. **Plan, write, draw.** For each section, note the question it answers and its best carrier (prose, diagram, screenshot, table) before drafting. Keep `.mmd` and `.svg` sources alongside the document; embed mermaid fences or exported images where mermaid does not render.
5. **Verify and deliver.** Run the checker, resolve BLOCKs, inspect rendered figures, score against common-rules §10, apply local edits, and read back. For confirmation boundaries, turning revision feedback into edits, or coordinating writers, read [references/workflow-and-prompting.md](references/workflow-and-prompting.md).

## Type Routing

| Type | File | Use when | Shape and typical length | Nearest neighbor |
|---|---|---|---|---|
| Bugfix | [bugfix](references/types/bugfix.md) | Diagnosing, fixing, and closing out a defect or failure | Symptom → causal chain → fix → verification with boundaries → follow-ups; 1.8k–3.5k chars | Architectural rework → tech-proposal; QA operating steps → ops-status |
| Feature PRD | [feature-prd](references/types/feature-prd.md) | Defining a new feature, capability, or small delivery | Scenarios and interactions, mechanism/contract, prototype screens, bad cases, acceptance; 2.5k–5.5k core | Visual review of shipped UI → ui-alignment; protocol-only contract → eng-spec |
| UI alignment | [ui-alignment](references/types/ui-alignment.md) | Design-review walkthroughs, visual diff checks | Side-by-side comparison screenshots driven by per-item rulings; few diagrams/tables | New interactions alongside visuals → feature-prd |
| Eng spec / Context | [eng-spec](references/types/eng-spec.md) | Module context, runtime behavior boundaries, protocol/API contracts | Boundary diagrams with interfaces on edges, rule/contract tables, explicit implementation status; 4k–8k core | Why/how to restructure → tech-proposal; user-facing behavior → feature-prd |
| Tech proposal | [tech-proposal](references/types/tech-proposal.md) | Refactoring, migration, feasibility, implementation planning | Before/after ledger → target layers → MR batches and DAG → code locators; 2.2k–4.8k | Settled runtime contract → eng-spec; quick option decision → decision-alignment |
| Decision alignment | [decision-alignment](references/types/decision-alignment.md) | Reconciling conflicting docs/specs, recording rulings | Lean: discrepancy/current state → ruling → open items; often text/tables only; ≤5k | Multi-page architecture plan → tech-proposal |
| Research survey | [research-survey](references/types/research-survey.md) | Research hub, route/literature survey, benchmark evaluation | Hub 1.2k–2.5k with minimal-loop diagram and question map; surveys 6k–10k; benchmarks pair charts with conclusion tables | Deep dive on one product/repo → teardown |
| Teardown | [teardown](references/types/teardown.md) | Mechanism-focused breakdown of a competitor, OSS repo, or tool | 2–4 key mechanisms with diagrams, evidence boundaries, borrow/adapt/skip takeaways; 3k–5k core | Cross-project landscape → research-survey |
| Product intro | [product-intro](references/types/product-intro.md) | Product/feature introduction, beta trial guide | Value, when-not-to-use, 3-step onboarding, mechanism, calibrated measurements; 2k–3.5k | Needs review for roadmap decisions → feature-prd |
| Ops / handoff / QA | [ops-status](references/types/ops-status.md) | Progress sync, handoff board, acceptance/testing runbook | Single authoritative baseline, four-way state consistency, runnable steps and triage; updated in place | Root-cause narrative → bugfix |

Each guide details its own subtypes (for example hub / literature / benchmark in research-survey, progress / handoff / runbook in ops-status).

## Self-Check Scripts

Run from the skill directory (default install path `~/.agents/skills/auto-draft`):

```bash
# Markdown document, plus local figure sources for baked numbering and SVG render checks
python3 scripts/check_doc.py draft.md --type feature-prd \
  --svg ./moment-1.svg --diagram ./seq.mmd ./arch.svg --deny-file ./.doc-deny.txt

# Rich-text XML/JSON exports are also detected automatically
python3 scripts/check_doc.py export.xml --type bugfix

# Trim pure-white padding from exported previews/screenshots
python3 scripts/crop_preview.py preview-raw.jpg -o preview.jpg
```

Findings are graded **BLOCK**, **WARN**, and **INFO**; exit code 0 means pass (INFO never affects it), 1 means BLOCKs, input/argument errors, or WARNs under `--strict`. `--type` selects per-type thresholds, `--canonical-stage` enables stage-naming consistency, and `--json` emits a machine-readable report. The checker covers objective invariants; figure choice, readability, and factual grounding still require rubric review.
