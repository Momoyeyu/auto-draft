# product-intro · Product / Project Introduction & Trial Guide

Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

Something installable exists and the goal is trial + first-success (download, steps, limits) plus mechanism & calibrated results for technical readers: beta launches, release highlights, user-facing front doors to deep dives, or bot usage/permission cards.

| Neighbor | Choose product-intro | Prefer neighbor |
|---|---|---|
| feature-prd | Try-able; experience & results | Specs/acceptance driving roadmap |
| tech-proposal | Formed; reporting maturity/route | Selection & MR ordering |
| eng-spec | Mechanism trust & limits | API contracts |
| research / teardown | Introducing own product | Studying external targets |

| Subtype | Trigger | Skeleton |
|---|---|---|
| tech-intro | Mechanism loop + measured gate | Position → start → loop/roadmap → mechanism → results |
| beta-promo | Acquisition & differentiation | Download → differences + shots → how it works → 3-step trial + when-not-to-use (all-H2 OK) |
| bot-card | Phrasing & permissions | Identity + sample prompts (no mechanism chapter) |

## 2. Title style

Plain product name (`NOVA`) or `Try <Product>`; versions live in body (*"New in v0.9.12"*), positioning in lead block (add `: <one-line category>` when the name leaves the directory context). Tag-free by default (leading `[draft]` only while downloads could mislead; `[demo]` snapshots; deprecation markers for archives).

## 3. Narrative skeleton (position → usable → worth using → how it runs → proof)

```text
Opening callout (positioning / download) or avatar+identity pair (bot) [required]
H1 Quick start [required]: 3 ordered steps (download link / permissions / invoke & stop) + plain boundary list (promo may place at end)
H1 Capabilities & differentiation [optional; promo required]: 3–6 bold-labeled mechanism→result items; H2 "What's new" for release delta
H1 End-to-end mechanism [tech required]: lead-in + 1 loop figure (or short list) + gates & tradeoffs
H1 Roadmap [optional]: staged status & principles (planned ≠ supported)
H1 Mechanism details [tech optional]: H2s (feature indices "1 ·", no "1.1"), table/rules beside short pseudo-code
H1 Measured results & quality gates [tech recommended close]: 5–10-row table + measurement scope & gates
```

(H1–H2 follow common-rules §0.)

Promo order *Capabilities → What's new → How it works → Trial* (all-H2 allowed, e.g. conversational H2s) closing with 3 steps, copyable block, and **when not to use** (short FAQs fold into selling points, one-line feedback never gets an H1). Bot: identity → sample prompts → one-line feedback & permission prerequisite. 3–5 H1s at 2k–3.5k (≤6), 0–1 for half-k cards; no task boxes, dividers, or reference sections.

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Lead | Platform/form/positioning+mechanism or download (version/size once) | TL;DR padding, tables in blocks, joke icons, cite piles |
| Quick start | OS/arch, 3 linked steps, honest limits & non-fit | Positional pointers ("green box above"), upside-only framing, size ×3 |
| Differentiation | `**Label:** mechanism → outcome`, release delta | "better experience" w/o data, semicolon mega-sentences, selling points repeated in mechanism, split bold |
| Mechanism/roadmap | Lead-in then gates/commands; staged status | Figure replay, figure-only terms, ASCII trees, empty captions, jargon/roadmap-as-shipped |
| Details | Dimensions defined (e.g. every axis of "3D routing"), trigger/recovery rules | Undefined labels, >30-line code |
| Results | Sample inputs, one value/scenario row, outcomes, setup & gate | State-machine/unit results as device runs, dual values in cells ("0.80 / 2.80s"), unclear endpoints (fixed VAD tail), MR logs |
| Feedback/permissions | Real channel/owner, one-time prerequisite | Permission words ×3, 140+ char block paragraphs, colleagues' real names |

## 5. Diagram recipe & density

Figures show loop causality and GUI claims, tables map/cost, lists carry steps/prompts — skip TOC card walls. Promo works with 0 mechanism figures (screenshots) and tech intros with 0 screenshots (figures + tables); bot cards need no figures (avatars decorate, don't evidence).

| Trigger | Form | Placement | Count |
|---|---|---|---|
| Loop + recovery | mermaid LR or SVG infographic | Mechanism lead-in | 0–1 |
| Maturity stages | LR flowchart or SVG | Roadmap | 0–1 |
| Branchy states (≤3) | `stateDiagram-v2`/TD or table+code | Details H2 | 0–2 |
| GUI claims | Synthetic-fixture PNGs (one dataset) | After claim | 1–4 |
| Multi-part interaction | Sequence (≤15 msgs) | Mechanism | 0–1 |

~0.8–1.3 (tech) and 0.8–1.5 (promo) figures/1k chars (blocks/tables excluded). Strong: parameterized loop figures with feedback paths & risk/recovery colors (moderate node counts, terms echoed in text) or staged roadmaps replacing prose (unclipped, jargon explained). Audit positional words ("above/below"), shot placement (with its claim, matching version, localized captions), empty alt on avatars, figure/text order dependencies (wake prefix before speak), device-vs-sim labels with endpoints synced to gates, and button-state/caption match.

## 6. Tables, callouts, links, locators

- **Tables (0–2):** *Route/signal | Trigger | Behavior*; *Scenario | Sample input | E2E latency | Outcome* (+ setup); *Capability | Concrete delta | Applies when*. One scenario/row, cells ≤120–180 chars.
- **Callouts (1–3; 0 allowed):** lead positioning/download, upgrade WARNING, permissions note.
- **Links:** ≤1 explained cite in lead, others beside claims; download link 1–2 places (size once); public links clickable; no mirrors/empty refs.
- **Locators:** symbol-only narrative (no lines/SHAs/MRs); symbol-based 3-col table only for ≥3-module extensibility notes.

## 7. Length & formatting

| Subtype | Range |
|---|---|
| tech-intro | **2k–3.5k chars** |
| beta-promo | **2k–3.2k** |
| bot-card | **400–800** |

Offload derivations (linked), >10-row logs/data (appendix), old changelogs (linked), >20-line prompts/JSON (keep ~copyable excerpts). Items ~35–75 chars, paragraphs ≤120, bold 5–8%, ≤2 levels. No lead blockquotes, ≤1 side-by-side pair, uniform label syntax with merged bold runs, quoted button/prompt styles, inline commands, code blocks for copyables/short code only (trees → lists), native-language headings (no mixed punctuation), clauses over stacked parens.

## 8. Recommended shapes

1. **tech-intro (~2k–3k):** crisp lead → 3 linked steps → loop figure → principled roadmap → axis-defined details → endpoint-scoped measured table (one scenario/row, device-vs-sim labeled).
2. **beta-promo (~2k–3k):** 📦 block → 3 same-dataset synthetic shots behind claims → short FAQ → mechanism → 3 steps + copyable prompt + non-fit (one home/claim; scoped load statements).
3. **bot-card (~500):** identity (empty alt) → placeholder-named prompt list → one prerequisite line + feedback line.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Cross-section repeats/contradictions | Old idle-CPU claim ×2 extrapolated to "dozens low-cost" vs "no background process"; size ×3 | One home/claim, version/idle scope, pending-load label, precise daemon-vs-idle wording |
| ASCII/pre trees; bad pointers & shot drift | Fenced trees; "green box above" below; stale shot near CTA | Lists/diagrams; inline links; shots beside claims/version-matched |
| Undefined figure-only terms; sim-as-device | Unexplained "3D routing"; dual cell latencies | Define axes in text; row/scenario w/ device/sim & endpoint labels |
| Unbacked superiority; long cards/real names/long alt | "better UX"; one-line headings; 140+ char cards ×3 perms | Data or objective deltas + links; short bullets, placeholder names, folded feedback, empty/≤20-char alt |

## 10. Evidence & honesty specifics

1. Version/OS/date on sizes/arch/gates/latencies; thresholds/endpoints checked in code; device-tested claims linked or narrowed; figure numbers traceable.
2. Label untested platforms, load extrapolations, unmatched comparisons, and roadmap items (and honor declared legends).
3. Default no open-items H1; split/tag ≥3 mixed; missing features framed as scope, not bugs.
4. Watch TTFT-as-E2E, idle-CPU-to-scale claims, AI-invented alt numbers (keep checked captions).
5. Redact (§9.5) internal download hosts (token-free), workspace/usernames (crop or synthetic — mask truly when claimed), names/MR IDs ("colleague A", placeholders).

## 11. Markdown starter skeleton

Adapt (bots drop mechanism/roadmap/results; promo may flatten to H2); no task boxes; replace `〔…〕`.

````markdown
# NOVA

> [!TIP]
> **What it is:** 〔positioning + mechanism, not a TOC〕

## Quick start

Supported: 〔OS/arch; bots switch to sample prompts〕

1. Download the [beta build](https://example.com/download) — 〔version/size once〕
2. Grant 〔permission〕
3. Invoke with `command`

**When not to use:** 〔non-fit scenarios〕

## Capabilities

- **〔Point〕:** 〔mechanism → result〕

![Localized short caption](demo.png)

## How it works

〔Lead-in: main path & recovery loop〕

```mermaid
flowchart LR
  U[Input] --> R[Route]
  R --> G[Gate]
  G --> X[Run & verify]
  X -->|error| R
  X --> O[Feedback]
```

### Routing axes

〔Axis definitions; see [dev log](link)〕

## Roadmap

〔Optional; drop when unphased〕

## Measured results

| Scenario | Sample input | E2E latency | Outcome |
| --- | --- | --- | --- |
| 〔scenario〕 | 〔input〕 | 〔value〕 | 〔evidence〕 |

**Setup & gates:** 〔device/sim, endpoints〕 · **Feedback:** 〔channel〕
````
