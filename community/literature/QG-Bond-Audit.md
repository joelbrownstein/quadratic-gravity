# Claude Code task · Quadratic gravity bibliography audit

Use the authorized Valency Bond MCP in the local joelbrownstein/quadratic-gravity checkout. Determine whether important older works, recent papers, objections, corrections or revisions are missing. Give priority to renormalization and the proposed perfect-square measurements in Paper I. Keep the broad teaching spaces. Make no manuscript, bibliography, guide, roster or Confluence edits. Do not push or merge. Use public metadata in queries. Keep private text and credentials out of external requests and logs.

## Prepare

Read references.bib, BOND_SEARCH_LOG.md, LITERATURE_MAP.md and the three specialist reading maps. Read community/literature/index.csv, guide.txt, leads.csv, audit-checks.csv and QG-Coverage-2026-12-19.md. The latter is an independent shortlist to challenge. Read the relevant manuscript sections, particularly parent_theory, model, numerics and observables. Work from the repo root. Record the starting Git commit and local date in your memo.

Run the following commands, choosing a fresh output name if a report exists. Use the current date for the end of the window. Keep the 1 November 2026 overlap on the first pass. On later runs, start at least 30 days before the last verified coverage date. Reopen unresolved items from the previous memo regardless of date.

```bash
python3 community/literature/build.py --check
python3 community/literature/audit.py init community/literature/inbox/BIB-01.json --since 2026-11-01
```

If the baseline check fails, explain the discrepancy before relying on the generated index. Never replace an existing report. The JSON includes one pair of tasks per current teaching topic, three checks per space, and specific candidates. These are review obligations. A single well-documented query can cover multiple tasks. Preserve the generated hints, dates and baseline. Save progress after each space.

## Search in passes

1. Discover the actual Bond tools and filters available. Record source, coverage, date semantics and latest verifiable indexing date. Test known positives by ID and by exact title. Use 1502.01028 versus 1508.00010, 2403.02397 and 2608.12210. Check the known pre-arXiv Stelle pair by DOI at the publisher or INSPIRE. A retrieval failure is a coverage problem. Do not infer absence.
2. **Foundations.** For each topic, identify a relevant review and an independent primary source. Examine their references if accessible, using another authorized resource when Bond lacks reference lists. Search for original methods, alternate conventions and credible counterarguments. For QGL include finite-size step scaling and HMC. For QGR separate the two-coupling metric theory from the conformally restricted scalar. For QGC distinguish the scalaron from the PS field. Keep ghost literature proportionate to claims about states.
3. **Recent work.** Run date-bounded searches by topic using both exact terms and synonyms. Include uncited papers and authors outside the current network. Screen nearby theories for genuine overlap. Distinguish first submission from last revision and journal date. Check corrections, replies and withdrawals. Document any interval newer than the demonstrable index horizon as unverified. Check 2612.29383 and 2612.13401 explicitly even if Bond lags.
4. **Citation and revision checks.** Use representative seeds in every space and revisit every seed in leads.csv. Include Anderson:2026, Holdom:2024, Holdom:2026UVIR, Buccio:2024, BuccioGauge:2025, Tzanavaris:2024, Liu:2026 and both December leads. Retrieve all available forward pages for these seeds or mark the task partial. The prior 2403.02397 result showed only 50 of 56. Reconcile all five unmatched leads. Check versions for the baseline arXiv records in batches where supported. Record untouched IDs. Cross-check DOI-only sources, older journal material and the two LVK notices using official records. Do not assume a citation establishes support.
5. **Triage.** Match version-stripped arXiv IDs, DOI, normalized title and author/year. Associate published versions with preprints. Keep genuinely distinct papers distinct. Separate a missed source for a manuscript claim from a useful seminar reading. Identify exactly which equation, figure, test or paragraph each high-priority paper could change. Require the inspected primary passage for a manuscript recommendation. Metadata-only leads stay unresolved until verified.

## Record evidence

Fill the generated JSON, using one query ID per actual call. Record failures and partial pages. The examples below illustrate field names only. Replace every example value. If tools are unavailable, say so and leave gaps open. Never fabricate search results or evidence.

- Set bond_coverage and limitations to meaningful strings. Include actual cutoffs, uncertainty and all inaccessible sources.
- In queries, use IDs such as q001. Each value is an object with string fields provider, tool, arguments, outcome and status. Use provider Bond for the MCP and the real source name otherwise. Include exact public query terms, IDs, dates, filters, offset and limit in arguments. Summarize totals, retrieved pages and candidate IDs in outcome. Status is done, partial or blocked.
- For each task, set status to done, partial, blocked or pending. Set queries to the supporting query IDs and note to a brief account of what was checked, what was excluded and what remains. A pending task may retain empty fields. For a checkpoint explicitly name its identifier and disposition in the note. Incomplete pagination, failed controls or missing time coverage require partial or blocked. Use an independent source for journal checks.
- In papers, record each unique proposed paper or meaningful revision once. Cite all relevant query IDs. Keep the original arXiv version where known. Use these values for recommendation — bibliography, manuscript, update, covered, defer, exclude or unresolved. Evidence is record, abstract or text. Each report needs at least one stable ID per paper. For a lead with no stable ID, use the task note and memo. A single item may be relevant to more than one group. Select a primary space and name cross-links in reason.

```json
{
  "space": "QGR",
  "seed": "Buccio:2024",
  "title": "Exact title from the source",
  "arxiv": "identifier including version if known",
  "doi": "",
  "url": "https://...",
  "queries": ["q001"],
  "evidence": "abstract",
  "locator": "version and abstract or exact section and equation",
  "recommendation": "defer",
  "reason": "Specific teaching or manuscript use, relevant assumptions and remaining caveat"
}
```

## Deliver

Write only the completed JSON and community/literature/inbox/BIB-01.md. Lead the memo with the few changes most likely to affect Paper I. Include a five-space coverage table, evidence for and against inclusion, distinct lists for older omissions and recent developments, revisions of existing keys, a reason for each exclusion, and outstanding coverage limitations. Link primary records. Recommend at most ten immediate additions, with further candidates in JSON. Zero is acceptable. Never certify exhaustiveness.

```bash
python3 community/literature/audit.py check community/literature/inbox/BIB-01.json
git status --short
```

Fix structural errors. Exit 2 with OPEN lines is a valid partial result and should remain visible if searches are incomplete. Report the output and the two paths to Joel. Keep any open issues explicit for independent review.
