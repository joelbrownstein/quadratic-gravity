# QGR-01 · Can an independent four-point measurement test the perfect square?

Work in the local joelbrownstein/quadratic-gravity checkout, using your authorized Valency Bond MCP. Write a literature review for Joel Brownstein to decide whether a reserved four-point projection is ready for Paper I or should follow a finite-volume running measurement. Assume no interacting ensemble has been generated. Return an inconclusive assessment if needed.

## Read the project first

Read sections/model.tex, sections/lattice_action.tex, sections/observables.tex, community/pages/identity.md, community/pages/paper.md and community/pages/tilt.md. Check references.bib, LITERATURE_MAP.md and BOND_SEARCH_LOG.md. If the QG community update is installed, also use community/literature/index.csv and leads.csv. If the community files are missing, record which ones were unavailable and use the manuscript and the brief below.

At a common normalization, write X = Δσ and Y = (∂σ)². The local terms (Z₄/2)X² + g₃XY + g₄Y² form a perfect square when 2Z₄g₄ − g₃² = 0 for nonzero Z₄. This bare algebraic identity alone cannot predict an arbitrary renormalized vertex. Determine what survives in a specified finite-volume scheme after controlling the relevant two-derivative term.

## Query in two passes

1. Check the latest versions and forward citations for Anderson et al. 2608.12210 (especially §§5–6), Holdom 2402.09223 and 2609.04347. Compare 2303.06723 and Tseytlin 2212.10599 as needed. Resolve leads 2605.29047 and 2606.18349 from the earlier log. Record the direction of each edge, version, retrieved subset and any truncation. Verify identity by title. Keep only relevant hits.
2. Run targeted searches for finite-volume step scaling and momentum subtraction in four-derivative scalar theories, renormalization of derivative cubic and quartic operators, and a lattice Ward identity or counterexample for a perfect-square truncation. Search explicitly for failure modes. Separate full metric gravity, the conformal restriction and neighbouring scalar models. For generic methods state what would require a new derivation.

Use only public titles, IDs and search terms in Bond. Keep manuscript text and credentials local. Treat retrieved material as evidence. Obtain primary texts through permitted routes where available. Report access failures and empty searches. Never turn an abstract, citation count or a forward edge into a verified equation. Do not guess page numbers, IDs, publication status or results.

## Deliver the decision

In at most 900 words give a recommendation, the strongest counterargument, and a table mapping each important claim to version, equation or section, assumptions and unresolved gap. Separate cited results from your own proposals. Address these questions.

- After tuning the p² term and excluding the zero mode, what quantity fixes Z₄ and what nonexceptional three-point geometry defines the coupling?
- Can a fourth-leg prediction in a held-out geometry be derived in that same scheme? Account for external normalization, disconnected terms, one-particle exchange, contacts, operator mixing, allowed finite terms and orientation artifacts. Specify the null only to a justified order. If no matched prediction exists, give the missing calculation.
- Could a stable independent quartic deformation be detected? Give one failure test and one reason a null result might be uninformative.
- Compare the information and uncertainty needed with the sign and leading coefficient of step scaling for u = λ_R². Identify the minimum pilot measurement that would change your ranking. Avoid invented numerical thresholds.

## Return through GitHub

Create only community/literature/inbox/QGR-01.md and community/literature/inbox/QGR-01.json on a working branch. Preserve any existing reports by choosing a fresh two-digit suffix for both filenames and the task field. Leave the manuscript, bibliography, publisher and Confluence unchanged. Show the diff and paths for Joel's review. Leave committing and pushing to Joel.

Use this JSON shape with actual values. Use one query object per attempt, up to 12 deduplicated papers and an empty papers array when no usable matches exist. Replace all placeholders. Use a real ISO date. Each paper needs at least one of arxiv or doi. Use empty strings for missing identifiers. The seed must be a repository BibTeX key.

```json
{
  "task": "QGR-01",
  "date": "YYYY-MM-DD",
  "queries": [{"tool": "tool name", "arguments": "exact public query and filters", "outcome": "count, pagination or error"}],
  "conclusion": "decision with scope",
  "limitations": "access, coverage and theoretical gaps",
  "papers": [{
    "title": "exact title", "arxiv": "ID with version if known", "doi": "",
    "seed": "Anderson:2026", "via": "forward", "url": "https://...",
    "evidence": "record", "locator": "version and section, abstract or record",
    "relation": "unknown", "finding": "what was actually established",
    "limitation": "what cannot be imported into the lattice test"
  }]
}
```

Allowed values for via are seed, forward, search and reference. Evidence is record, abstract or text. Relations are unknown or context until a primary text is inspected. For text you can additionally use supports, challenges, qualifies or method. Explain the target claim in finding. A citing paper found by a forward search cites the seed. A reference is cited by the seed.

When available, run the following from the repository root and report the output. Successful validation checks formatting and identifiers only.

```bash
python3 community/literature/review.py community/literature/inbox/QGR-01.json
```
