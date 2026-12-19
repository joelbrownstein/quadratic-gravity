# BIB-02 · Follow-up for Claude Code with Valency Bond

Work from the repository root after v10. Read the [decision record](BIB-01-Review.md) and the search methodology in [the original brief](QG-Bond-Audit.md). Use the new filenames below. If available, consult the unmodified BIB-01.json and BIB-01.md in the local `valency bond/` directory or in community/literature/inbox/. Keep the prior files intact.

## Begin with a new snapshot

```bash
python3 community/literature/build.py --check
python3 community/literature/audit.py init community/literature/inbox/BIB-02.json --since 2026-11-01
```

Use the current run date as the requested end. Record the actual per-source coverage date. Repeat the recent searches with an overlap covering at least 18–19 December 2026 and later indexing delays. Check the new ten records and eleven added identifiers. Use title variants, citations and references as independent routes. Include negative results, pagination limits, missing works and unresolved matches.

## Priority questions

1. Find an explicit calculation of a finite-volume amputated cubic coupling for the interacting perfect square, or document the nearest difference. Search beyond the two Buccio papers. Record the external fields, zero-mode subtraction, relevant tuning, renormalization scheme and exact equation. Do not infer a coefficient from an abstract.
2. Revisit the partial and blocked forward queries q032 and q036. Trace the unresolved massive-scalar threshold title in q042. Verify the citing direction with a source locator before recommending a citation. For 2612.29383 compare the RG scale prescription to the inflationary observable. For 2612.13401 and 2612.10236 compare backgrounds, parity sectors and boundary conditions.
3. Finish the following carry-over tasks. Use the **new** seed lists from the generated template. Recheck existing tasks on the changed baseline. Record unrun items as pending. Never copy a done status without corresponding evidence.

| Prior state | Task |
|---|---|
| partial | QG / Three routes into quadratic gravity / foundations |
| partial | QG / Three routes into quadratic gravity / recent |
| partial | QGR / States and reconstruction / foundations |
| pending | QGL / Inference and calibration / foundations |
| partial | QGL / Inference and calibration / recent |
| pending | QGL / Emulators as controlled approximations / foundations |
| partial | QGL / Emulators as controlled approximations / recent |
| pending | QGB / Horizons, radiance and entropy / foundations |
| partial | QGB / Horizons, radiance and entropy / recent |
| partial | QGB / Existence, stability and the exterior solution / foundations |
| pending | QGB / Interior proposals and boundary conditions / foundations |
| pending | QGB / From a mode to a catalog constraint / foundations |
| partial | QGB / From a mode to a catalog constraint / recent |
| partial | QGC / The initial state and its contour / foundations |
| pending | QGC / Time, histories and anisotropy / foundations |
| partial | QGC / Time, histories and anisotropy / recent |
| partial | QGC / The de Sitter saddle under scrutiny / foundations |
| pending | QGC / What expansion data can identify / foundations |
| partial | QGC / What expansion data can identify / recent |
| pending | QG / forward citations |
| partial | QGR / forward citations |
| partial | QGR / journal checks |
| pending | QGL / forward citations |
| partial | QGB / forward citations |
| partial | QGB / journal checks |
| partial | QGC / forward citations |
| partial | QGC / journal checks |

## Return for review

Complete the generated JSON with query logs and candidate dispositions. Write a short companion memo to community/literature/inbox/BIB-02.md. Separate teaching additions, manuscript suggestions with primary text locators, corrections and unresolved questions. Do not modify other files, publish, commit or push.

```bash
python3 community/literature/audit.py check community/literature/inbox/BIB-02.json
```

Record the exit code and open items. Exit 2 documents gaps. Exit 1 requires correcting the input. A zero exit does not prove the literature is complete.
