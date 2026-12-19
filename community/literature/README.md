# Quadratic gravity reading groups

The [BIB-01 review](BIB-01-Review.md) adds ten teaching readings to the 76 in v9. See the [BIB-02 brief](BIB-02-Claude.md) for the follow-up. The v9 instructions below remain useful for replay on the original commit.

Begin with [the reading paths](../pages/refsqg.md) or filter [the complete inventory](index.csv). The five pages are generated from the project's own sources. The first edition uses snapshot aa39aa6e865b92fb3e04544558a0e21237bf73bc. It contains 76 records, including one uncited background review. Each record has one teaching home and may lead across fields.

## What the labels mean

- **Text** means a project note reports inspecting at least a relevant passage. Follow the label for the scope and version.
- **Abstract** means the cited project note identifies an abstract check.
- **Record** is the conservative default. It only relies on a bibliographic record, even where the reading list offers commentary.

First use refers to the first explicit citation in the section files in main.tex order. The manuscript [references.bib](../../references.bib) remains authoritative for those citations. The [course supplement](references.bib) holds teaching-only additions. [metadata.json](metadata.json) supplies reviewed identifiers and journal years for the course. The original BibTeX links show the source before these additions. The supplement and review use GitHub main links and become available once merged. Other source links remain pinned to revision.txt.

## From Valency Bond to GitHub

[leads.csv](leads.csv) transcribes 13 reported forward edges from lines 27, 30, 31, 36 and 39 of the [November search log](../../BOND_SEARCH_LOG.md). The reported citing ID points **to** the seed. No citation context has been inferred. Five IDs initially lack an exact eprint match. Check DOI and title before adding anything.

| Order | Group | Question for the next discussion | Starting point |
|---|---|---|---|
| 1 | QGR-01 | What finite-volume prediction could independently fail for the perfect square? | [Claude brief](QGR-01-Claude.md), leads 2605.29047 and 2606.18349 |
| 2 | QGR-02 | Which logarithms remain after matching gauge, physical scale and external states? | 2403.02397, lead 2602.21285 and the three replies in the log |
| 3 | QGL-01 | What can a conventional sampler already resolve per independent sample, including tuning? | 1904.12072 and 2105.12481, request matched comparisons and failures |
| 4 | QGB-01 | Which perturbation boundary conditions would distinguish a horizon from a proposed mirror? | 2412.09558, leads 2601.10806 and 2606.18128 |
| 5 | QGC-01 | Which assumptions about the inflationary saddle change when the Euler coupling runs? | 2510.18733, 2609.24912 and 2609.26827, seek a derivation and objections |

Open the QGR-01 brief in Claude Code with the local repository. The requested return is a Markdown decision memo plus a JSON search record. The inbox is excluded from the publisher. Review the filenames, contents, query logs and any repository visibility concerns before committing. Confirm that no credentials or private exchanges are present. From the repository root, after Claude has saved the two files, run

```bash
python3 community/literature/review.py community/literature/inbox/QGR-01.json
git add community/literature/inbox/QGR-01.{md,json}
git diff --cached --stat
git diff --cached -- community/literature/inbox/
```

Use your usual GitHub branch and review process. To bring the results back to a session without GitHub access, attach both files or make a small archive from the reviewed commit.

```bash
git archive --format=zip -o QGR-01-return.zip HEAD community/literature/inbox/QGR-01.{md,json}
```

The checker compares normalized DOI and version-independent arXiv IDs. CHECK MANUALLY can indicate a missing cross-identifier, spelling variant or preprint of an existing paper. A valid report still needs a human check of versions, assumptions and quoted equation locations.

## Accepting a reading

1. Resolve title and identifiers against the primary source. Keep an existing BibTeX key when possible. Add teaching records to community/literature/references.bib. For manuscript promotion move the record to the root file and remove any redundant metadata overlay in the same change. Update the relevant evidence map with precise locators and limitations.
2. In [guide.txt](guide.txt) place one row per key under a heading of the form `# SPACE | Topic | lesson-slug`. Use `key | T L21 | question`. Grades R, A and T denote record, abstract and text. Optional source codes L, A, B and H denote LITERATURE_MAP, AI_RESEARCH_MAP, BLACK_HOLE_READING_LIST and HARTLE_COSMOLOGY_READING_LIST, followed by the line number. V denotes BIB-01-Review.md. A and T grades require a source. Recheck affected locators when editing a map.
3. After committing the source files, put that source commit ID in revision.txt before regenerating. This pins the links to the right BibTeX and TeX line numbers. The builder handles this repository's brace-delimited BibTeX fields, explicit section inputs and cite commands. Check new TeX macros, nested inputs and changed file formats manually.
4. Build, test and inspect the generated changes. The offline reader supports per-paper search. Confluence gets static pages with the same readings and internal lesson links. Its native page search remains available.

```bash
python3 community/literature/build.py
python3 community/literature/build.py --check
(cd community && python3 -m unittest -q)
python3 community/bridge.py preview --out community/preview.html
git diff -- community/pages community/literature/index.csv
python3 community/bridge.py bibliography-plan
python3 community/bridge.py bibliography
```

Review the live plan before typing PUBLISH. Review the five guides, then run the overviews and site scopes for changed reading counts. It keeps QGM outside the operation. Use the current bridge for future deployments so older versions do not remove the new overview links.

## Original v9 audit with Claude Code and Valency Bond

Begin with the [independent first pass](QG-Coverage-2026-12-19.md) and give Claude Code the [audit brief](QG-Bond-Audit.md). Run this in a checkout that contains the v9 audit files and has access to your existing Valency Bond MCP. The offline checker derives the work list from index.csv, leads.csv and audit-checks.csv. Adding a topic to guide.txt and rebuilding the index adds its historical and recent searches on the next run. Add known missing or disputed papers to audit-checks.csv as desired. Once matched by identifier they drop out of the separate checklist.

A report covers a particular bibliography snapshot. The checker verifies its fingerprint, task set, query references, required fields, normalized identifiers and potential title collisions. Review the notes for actual search quality. A clean check cannot establish the absence of unseen papers. The checker does not contact Bond, import records, edit the manuscript or publish pages. Exit 0 indicates no open task flags, 1 invalid input and 2 documented open checks for a valid invocation.

The repository owner can review and share the two returned files from the root of the checkout. Substitute the chosen report number if needed. Check that no unrelated files are staged before committing.

```bash
python3 community/literature/audit.py check community/literature/inbox/BIB-01.json
git add -- community/literature/inbox/BIB-01.md community/literature/inbox/BIB-01.json
git diff --cached --stat
git diff --cached -- community/literature/inbox/
```

After reviewing the evidence, record it on your working branch. For independent review in a session without GitHub access, share the resulting ZIP.

```bash
git commit -m "Record Valency Bond coverage audit BIB-01"
git push -u origin HEAD
git archive --format=zip -o BIB-01-return.zip HEAD community/literature/inbox/BIB-01.md community/literature/inbox/BIB-01.json
```

Review additions separately using the acceptance steps above. Treat cross-field works as a single bibliographic record with multiple teaching uses. Preserve unresolved queries and recheck them even when their publication date falls outside the next search window.
