# decision-alignment · Spec Reconciliation & Decision Records

Shared rules: [../common-rules.md](../common-rules.md).

## 1. When to use & boundaries

When **two or more sources (PRD, backend/protocol specs) and code** disagree on a clause: quote originals, fix rulings and explicit non-goals, and hold one open-items list for cross-party deciders (client/backend/product) and maintainers — e.g. "read-only first" vs full client reporting, device-level grants vs per-tool prompts, pairing opt-outs, split tools vs one `shell(device_id)`, or unowned field wiring.

| Neighbor | Choose decision-alignment | Prefer neighbor |
|---|---|---|
| eng-spec | Conflicting sources need rulings | Converged specs → contracts/acceptance |
| tech-proposal | Ruling "which spec holds" | Layering & MR rollout plan |
| feature-prd | Correcting/reconciling existing PRDs | Defining new features/prototypes |
| ops-status | Discrepancy → ruling spine | Schedule/status board |

Variants: *reconciliation* (below) and *meeting record* ("Outcome summary → topics → action items").

## 2. Title style

Self-explanatory beyond its folder (avoid bare "Alignment"): `<Project> · Alignment`, `<Project> alignment: <topic area>`, `<Module> decision log · Round N` (or `· YYYY-MM`). Leading `[draft]` dropped after rulings; archives carry `[abort]`/deprecation with reason + replacement link in a callout. No numbering/emoji/paren stacks.

## 3. Narrative skeleton

```text
Opening callout (blue/NOTE, 60–180 chars) [required]: docs compared, branch@commit, check date, one-line takeaway
Reference links [optional: skip if cited inline; never mirror]
H1 <Topic A> (2–6)
  H2 Discrepancy: short quoted clauses + section-pinned citations + conflict point (merge with current state when overlapping)
  H2 Current behavior: live vs staging-only vs unmerged (inline symbols, env/date; ≤1 diagram for cross-end disputes)
  H2 Open questions [optional: drop when resolved]: tagged 【pending】/mutually exclusive options, impact, decider
  H2 Ruling: decided rule + security edge + explicit non-goals (backend-dependent lines tagged "pending backend rollout" each)
H1 Decisions & follow-ups [optional]: the doc's single open/action list (decider/owner + date/condition)
```

(H1–H2 follow common-rules §0.)

Smaller scopes (<3k chars or 1–3 topics) use two parts: *Discrepancy & current state → Ruling & open items* (or decided vs open split); settled meeting records use *Outcome summary → topics (decision & edge / basis) → actions*. Avoid mechanical 4-part splits (2.6k chars / 16 H2s reads fragmented; ≤4 H1s below 3k), keep 2–8-word topic H1s and one consistent set of H2 names, delete trailing blanks.

## 4. Section-by-section selection

| Section | Include | Cut / watch |
|---|---|---|
| Lead | Scope, `branch@commit`, date, takeaway | Vague summaries, invented risk slots, disclaimer tails, mirrored links |
| Discrepancy | Verbatim short quotes in quotes + section-tagged link/mention + conflict (equal rigor per topic) | Only topic 1 cited, paraphrase posing as quote, full pasted blocks, duplicate cites |
| Current behavior | Checked-day behavior (inline symbols), env/date, one linked line for unmerged/staging | Target posed as live, ~180-char MR/domain/paren bullets, stale "pending merge", bare SHAs, CI noise |
| Open questions | Option impacts + decider, uniform pending tag (or central list only) | Half-tagged items, answered pseudo-questions, empty "none", eng/product mixing |
| Ruling | Rule + edge + non-goals (*"no new local X tool; Y/Z unchanged"*), **closing every open sub-question** | Blanket "all supported" beside unanswered wiring/shape questions, unshipped posed live, question echo |
| Close | Single open/action list (owner + date/condition) synced with checks | Dual lists, trailing empties |

## 5. Diagrams & density

**Text-first:** comparison tables + short lists + inline citations suffice (0 figures normal, ~0–0.4/1k chars) — no card walls or hidden figure-only thresholds. Draw only when words tangle: sequence disputes (≤20 msgs, 0–2, after lead-in), exclusive states (`stateDiagram-v2`, ≤8 states, 0–1), paired before/after (0 or 2). One lead-in naming the dispute (*"they diverge on step-2 approval"*), short captions, unbaked numbers. Verify diagram branches honor security rulings (never draw unsigned devices allowed), symbol/number parity, and staging/unmerged status + checked section numbers.

## 6. Tables, callouts, links, locators

- **Tables (0–4):** *Doc & section | Quote | Conflict* (3 cols); *Clause | PRD | Backend | Current behavior*; *Capability | Client | Backend | Verification*; *Open item | Options | Decider | Date*. Cells ≤120–180 chars, one conflict/row; tool catalogs linked to contracts.
- **Callouts (0–2):** opening NOTE 📌; mid-doc only security/retraction notes; table-free.
- **Citations:** inline mentions/links with sections (`§5`, `§8, §25`) copied from sources (never guessed URLs/IDs); repeat cites across distinct clauses are fine; no mirrors; linked MRs/papers. Quote inside quotation marks rather than blockquote stacks. Comments aren't visible in exports — don't cite them as consensus ("comment exists" at most).
- **Locators:** normally symbol-only (3-col symbol table if needed); baseline commit in lead; MR/staging in a current-state line/column; pinned `#L` links for history.

## 7. Length & formatting

**2k–5k chars** (core 2k–4k); past 5k dedupe four-part loops, >6 topics split hub+brief children, offload catalogs, fold retired rulings dated, drop debate transcripts. Single-level lists (≤2), items ≤80–100 chars (split at 120) or 30–90-char verdict paragraphs. Uniform heading numbering/alignment, unordered lists for non-steps, promote decided items out of pending tags promptly, rewrite long parentheticals as sentences, skip tinted fills/dividers.

## 8. Recommended shapes

1. **Reconciliation (~2.5k–4k):** lead (commit/date/takeaway) → ~4 topics each with quote-conflict table, live/staging/backend-pending separation, single-level bullets, and item-by-item rulings → single owner+date open list, uniform tags/citations.
2. **Compact two-part:** state+discrepancy → ruling+open (for 2–3 topics).
3. **Meeting record:** outcomes → per-topic decision/edge & basis → owner+deadline actions.

## 9. Failure patterns & fixes

| Pattern | Looks like | Fix |
|---|---|---|
| Blanket rulings leaving questions unanswered | "ship everything, no phasing" without wiring/switch answers | Close each sub-item ("decided X / pending Y"); two-part small topics |
| Uneven citation / tag & style drift | Topic 1 cited, 2–4 bare; half-tagged items; odd auto-number/right alignment | Per-topic section-pinned quotes; one tag rule; uniform headings |
| Undated status bullets, missing close | ~180-char domain/MR/paren bullets, bare SHAs, no open list | Live vs unmerged w/ links + dates + owners; SHAs to lead; one open list |
| Generic title / fragmented H2s / filler | "Alignment", 16 tiny H2s, decorative figures | Topic-named title, merge, 0 figures welcome |

## 10. Evidence & honesty specifics

1. Section-pinned citations + check date; live/verified claims give `branch@commit`, env, date (else "untested").
2. Pending tags on undecided items; backend-dependent rulings each marked pending rollout (not just the last); estimates labeled pending re-measurement.
3. Separate engineering gaps (conditions/schedule) from product calls (options/lean): group at ≥3 mixed, prefix few.
4. Rulings ≠ shipped state ("closed by decision" vs "pending merge"); current behavior reflects the check date.
5. Watch spliced quotes, fabricated links/sections, figure-only thresholds, comment-as-consensus.
6. Redaction (§9.5) focus: dev/staging hosts, commenter avatars/sidebar names (prefer links over shots), real `device_id`/tokens/OTPs (field placeholders only).

## 11. Markdown starter skeleton

Drop Open-questions/diagrams when not needed; sample ruling: *"Grant and per-call approval decouple; unsigned devices receive no local tools."* Replace `〔…〕`.

````markdown
# [draft] 〔Project〕 alignment: 〔topic〕

> [!NOTE]
> **Baseline & takeaway:** 〔docs compared, branch@commit, date; one-line ruling〕

## 〔Topic A〕

### Discrepancy

| Source | Quote | Conflict |
| --- | --- | --- |
| [Backend spec](link) §〔n〕 | "〔verbatim excerpt〕" | 〔conflict〕 |

### Current behavior

- 〔live behavior using `symbols`, env & date〕
- 〔unmerged [!1](https://example.com/mr/1) / staging line〕

〔Optional diagram only for sequence disputes〕

```mermaid
sequenceDiagram
  participant C as Cloud
  participant L as Device
  C->>L: Tool call
  L->>L: Check grant
  alt Granted
    L-->>C: Result
  else Not granted
    L-->>C: Denied
  end
```

### Open questions

- **Pending:** 〔options, impact, decider〕

### Ruling

- 〔decided rule + non-goals; suffix "pending backend rollout" where applicable〕

## Decisions & follow-ups

1. 〔open item + decider + date〕

- [ ] 〔action + owner〕
````
