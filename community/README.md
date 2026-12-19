# Quadratic Gravity · Research commons

[Start at the blackboard](pages/commons.md) · [Paper I discussion](pages/paper.md) · [Opening seminar](pages/seminar.md) · [Stewardship](pages/management.md)

This directory accompanies the [manuscript repository](https://github.com/joelbrownstein/quadratic-gravity) and [Overleaf project](https://www.overleaf.com/project/6aefb5e8dc9b295019a794b5). Based on the 18 December 2026 manuscript. The proposed tilt calculation extends Appendix A. Run python3 research/tilt.py with NumPy (tested with 2.3.5) to reproduce the finite sums in research/tilt-results.txt. The bridge itself needs only the standard library. No production simulation is included. Worked examples are independent teaching exercises. AI assisted in drafting the guides and publisher.

| Key | Where to start | First contribution |
|---|---|---|
| QG | [Commons](pages/commons.md) | Challenge one claim |
| QGR | [Quantum field theory](pages/theory.md) | Translate one coupling convention |
| QGL | [Lattice field theory](pages/methods.md) | Reproduce a free-mode check |
| QGB | [Gravitation](pages/gravity.md) | Estimate a waveform error floor |
| QGC | [Cosmology](pages/universe.md) | Identify a matching assumption |
| QGM | [Stewardship](pages/management.md) | Review assignments privately |

## QQG site home

The [QQG Overview](https://quadratic-gravity.atlassian.net/wiki/spaces/QQG/overview) is the entrance to the collection. The [QG Commons](https://quadratic-gravity.atlassian.net/wiki/spaces/QG/overview) remains the introductory course. The site directory links to each academic Overview, first lesson, worked example and bibliography. It also links to BIB and to the QGM Overview for authorized stewards. Member information stays outside the landing page.

From the repository root with Python 3.11 or newer, run

```bash
python3 community/bridge.py preview --out community/preview.html
python3 community/bridge.py site-plan
python3 community/bridge.py site
```

The offline reader opens on the new site home. Use the title in the header to return there. The local search and styling are specific to the reader. Confluence receives native page links, tables and headings. The directory and counters reflect the teaching sources in this release. Update the course guides and reading lists first if you have an older installation.

The two site commands target only the existing QQG homepage. The plan checks its ID, title, current revision and the internal destinations. The publishing account needs visibility of the linked spaces, including QGM. Check that you recognize the displayed QQG title and ID. Finish outstanding drafts before publishing. REPLACE replaces the entire published body while retaining the page title, ID, child pages and permissions. After PUBLISH the script rechecks the plan, saves the old published body under `~/.qg-overview-backups/<timestamp>/QQG.json`, writes one new version and verifies it. A repeat run should report SKIP. Restore a previous published version from page history if necessary.

The site command leaves every other page and the Confluence default landing-page setting unchanged. It assumes the supplied QQG URL is the existing entrance. The regular overviews commands still cover the seven course and service spaces by default. They exclude QQG.

Edit [site.json](site.json) to change the introduction, course examples, seminar or project summary. The site renderer in [bridge.py](bridge.py) uses [spaces.json](spaces.json) for the first lesson and lesson counts, and the generated reading guides for paper counts. Rebuild the offline reader and publisher when updating these sources.

## Local Atlassian login

The publisher reads an existing unscoped API token from the exact machine entry for `quadratic-gravity.atlassian.net` in `~/.netrc`. The login field holds the account email and the password field holds the API token. Keep the file private and outside the checkout. On macOS, run `chmod 600 ~/.netrc` if needed. Use the hostname alone, without a scheme or path. The publisher ignores default entries and other machines.

A complete QG_EMAIL and QG_TOKEN environment pair takes precedence for CI or an explicit override. QG_SCOPED=1 selects the gateway only for environment credentials. The local file uses the direct tenant endpoint. Unset stale overrides before using the file. Without an applicable entry or environment pair, an interactive terminal can still ask for credentials. A malformed or insecure file produces an error. The offline preview reads no credentials. The PUBLISH confirmation remains in place.

## Self-guided courses

Every teaching page shows its position and links to the preceding and following lesson in the same space. The opening page has a Next link. The final page offers Previous and Restart course. Edit the page order in spaces.json to resequence a course. The space guide counts as lesson one. Bibliographies remain available in the navigation bar and stay outside the lesson sequence. Management pages are excluded.

## Update teaching page navigation

The publisher adds links at the beginning and end of every academic teaching page. The space Overview and QG Commons open the assigned Confluence homepages. The bibliography opens the space's own reading guide. Inside QG the Commons is the Overview, so the two share a link. The offline reader uses local links for the same destinations.

From the repository root with Python 3.11 or newer, run

```bash
python3 community/bridge.py navigation-plan
python3 community/bridge.py navigation
```

The second command repeats the plan and asks for PUBLISH. Append `--space QGR` to either command for just the nine renormalization pages. On an unchanged v4 or v5 installation the full plan updates 31 pages, including 28 computational lessons and three introductory pages. A second run skips them all. It never creates pages or changes the seven homepages, bibliographies, management pages or roster.

The update uses the complete rendered lesson body. It checks the previous publisher's content stamp and page revision before replacing the body. If a page has a manual edit or a different source edition, review it first. Finish any outstanding Confluence drafts before publishing. A missing bibliography stops the update. For an installation that predates the bibliographies, publish the reading guides and overviews first. Use this version of the publisher going forward to keep the navigation in subsequent updates.

## Publish the seven space overviews

Each academic Overview opens with a numbered table of contents. The first entry is the space guide. The order and the link labels come from the same functions used by Previous and Next. BIB numbers the five reference collections and QGM lists its four stewardship pages. A new lesson must be published before its Overview can link to it.

When upgrading a complete v6 site, run the overview commands below. Expect seven homepage updates and no lesson changes. If you later change the learning sequence in spaces.json, rebuild and publish the course pages and the Overviews together so the lesson numbers agree.

Use Python 3.11 or newer. The [landing page content](overviews.json) feeds both the offline reader and the actual Confluence homepages. From this directory, run

```bash
python3 bridge.py preview --out preview.html
python3 bridge.py overviews-plan
python3 bridge.py overviews
```

The standalone publisher accepts the same commands. Pass `--space BIB` to either overview command for the [bibliography homepage](https://quadratic-gravity.atlassian.net/wiki/spaces/BIB/overview) alone. The ordinary page sync, launch and lesson commands leave homepages untouched. The BIB space must already exist. The offline reader provides custom styling and paper search. Confluence uses native headings, links, tables and quotations.

| Space | First action |
|---|---|
| [QG](https://quadratic-gravity.atlassian.net/wiki/spaces/QG/overview) | Choose a question or join the seminar |
| [QGR](https://quadratic-gravity.atlassian.net/wiki/spaces/QGR/overview) | Derive the power count and compare running couplings |
| [QGL](https://quadratic-gravity.atlassian.net/wiki/spaces/QGL/overview) | Reproduce the free-field check |
| [QGB](https://quadratic-gravity.atlassian.net/wiki/spaces/QGB/overview) | Compare compact objects and trace a waveform |
| [QGC](https://quadratic-gravity.atlassian.net/wiki/spaces/QGC/overview) | Derive the scalaron and explore the inflationary plateau |
| [QGM](https://quadratic-gravity.atlassian.net/wiki/spaces/QGM/overview) | Open the restricted register or review onboarding |
| [BIB](https://quadratic-gravity.atlassian.net/wiki/spaces/BIB/overview) | Jump directly to any of the five academic reading guides |

### Review before the first publication

The plan looks up each space's assigned homepage ID and checks linked pages by exact title and space. Confirm that each displayed page ID, title and current version belongs to the intended space. REPLACE means the entire published homepage body will be replaced. Finish outstanding drafts before publishing. The [page update API](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/#api-pages-id-put) may reconcile or supersede a draft. The backup captures published content only.

Type PUBLISH after reviewing the plan. The script rechecks the proposed changes and saves the prior bodies, IDs, titles and versions to a private timestamped folder under `~/.qg-overview-backups/`. Keep these files local. No page is renamed, reparented or deleted. The QGM homepage links to the roster without copying names or changing permissions. Check that access to QGM and the roster is restricted as intended. BIB contains no membership links.

On an unchanged v3 installation, expect seven homepage writes on the first run and zero on the next run. On v2, a full overview run can also create up to five missing bibliography pages beneath existing course guides. Existing course pages are left intact. A BIB-only run needs all five guides already present. Bibliography counts reflect the guide sources in this release. If the live guides have local edits, reconcile those changes before publishing counts.

### Recovery

A missing destination, a course page serving as the homepage, or a later manual revision to a managed homepage stops the plan. Inspect that space and its history first. If needed, [assign a separate overview](https://support.atlassian.com/confluence-cloud/docs/set-up-your-space-homepage/) before retrying. The script preserves a small revision marker on each page to recognize its own updates. Remote writes happen one page at a time. After an interruption run the plan again to identify remaining changes. To undo a change, restore the prior published version from the individual page's history. A restore is a manual edit and may require reconciliation.

## Update the annotated bibliography

Read the [field guides](pages/refsqg.md) and [Valency Bond handoff](literature/README.md). From community/ run `python3 bridge.py bibliography-plan` for a read-only check, then `python3 bridge.py bibliography` to review and apply. A complete unchanged v2 site should show five creates and five overview updates. The standalone equivalent is `python3 qg_publish_v8.py bibliography`. The default command still targets calculations.

## Update the calculation lessons

Run `python3 bridge.py lessons` from community/ or run the bundled `python3 qg_publish_v8.py` from its download directory. The default command lists and upserts only the 28 pages containing the heading “Reproduce this calculation” in existing academic spaces. Append `--space QGR` to limit the update to the nine theory pages. Use `lesson-plan` for a read-only run. Enter PUBLISH only after checking the proposed titles, space IDs and counts. After updating the bibliography, run the lesson plan to check for remaining changes. A fresh second run should skip all 28. Missing lessons can be created under an existing course index. If a space is missing, the operation stops. QGM, its roster, other pages and existing homepages are outside this update.

For a full first deployment, including provisioning and directory setup, select `launch` explicitly. For future maintenance, rebuild from these Markdown pages so a previous publisher cannot revert the new sections. The sample commands are teaching content only. Publishing never executes them.

## Publish the teaching collection

From the repository root on macOS, run `bash Publish-QG.command`. On other systems use Python 3.11 or newer in this directory and run `python3 bridge.py launch`. The launcher uses the local login rules above. The target is fixed to [the QG wiki](https://quadratic-gravity.atlassian.net/wiki). The token stays in the local process. Keep tokens out of chat, Git and command arguments.

For a [scoped token](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/), use read:space:confluence and read:page:confluence for planning. Add write:page:confluence for publication. Only provisioning uses write:space:confluence. The account also needs site permissions. The client looks up the tenant cloud ID and uses the Atlassian API gateway for scoped tokens. Unscoped site tokens use the tenant endpoint. For unattended runs provide QG_EMAIL, QG_TOKEN and QG_SCOPED (1 for scoped, 0 for site token) through your secret manager.

| Operation from community/ | Effect |
|---|---|
| python3 bridge.py preview | Build preview.html offline |
| python3 bridge.py inventory | Read visible configured keys and space IDs |
| python3 bridge.py plan | Report missing spaces and proposed page operations |
| python3 bridge.py provision | Request missing spaces with site defaults |
| python3 bridge.py apply | Preflight and write changed guides |
| python3 bridge.py verify | Fail if managed guides would need another write |
| python3 bridge.py launch --space QGR | Interactively publish just one teaching space |

A missing key may mean insufficient visibility. Run the inventory with a steward account. Space creation through the [v2 API](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-space/) requires a site using role-based access control. Otherwise create the keys in spaces.json in Confluence and rerun. Review access after creation. Existing keys are reused without renaming or replacing homepages. The bridge does not delete content, grant access or invite members.

## QGM register

The initial sync creates a directory template without personal information. Public runs preserve an existing roster. Restrict QGM to authorized stewards and check guest visibility before loading a private register. Keep the file outside your checkout. The example below uses a fictional member. Replace the example with a preferred name and approved interests. These records track community participation independently of Atlassian permissions.

    python3 members.py add "Example Member" QG QGR --role "Visitor" --interests "Renormalization"
    python3 members.py join "Example Member" QGR
    python3 members.py assign "Example Member" QGL
    python3 members.py profile "Example Member" --interests "RG and lattice methods"
    python3 members.py leave "Example Member" QGL
    python3 members.py review "Example Member"
    python3 bridge.py launch --space QGM --members ~/.qg/members.json

Join moves an assignment to the joined column. Review records the local date. Editing a profile or assignment resets the review date. The editor replaces the JSON file atomically with mode 0600. For departures remove the row in the private JSON file and republish. Previous Confluence versions may retain data. Verify site retention controls separately.

## GitHub Actions

After merging to main, create a protected confluence environment with secrets QG_EMAIL and QG_TOKEN and environment variable QG_SCOPED. Use the QG community manual workflow. Run plan, apply and verify in order. GitHub Actions never loads the private register. Review the code before granting secrets. Public workflow logs can expose space names and page IDs. Prefer local deployment if these are sensitive. Avoid concurrent local and hosted writes.

## Updates and recovery

The [page API](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/) matches an exact title and space. The footer identifies a source slug, desired digest and expected revision. A manual revision or unrelated page with that title blocks preflight. The marker protects against routine collisions and does not authenticate authors. Never edit a managed page in the web editor. Put meeting notes, questions and discussions in native child pages. Unpublished editor drafts cannot be protected by a published version check.

Resolve a collision by reviewing both versions, saving human work separately and choosing a unique guide title. Renaming a guide in Git creates a fresh lookup. The former page stays in place. The launcher checks the plan again before writing. Sequential API writes are not transactional. After an interruption run plan again and inspect the most recent page. To roll back a change, revert the source and reapply. Archive unwanted pages manually after checking children. Verify compares managed revisions and digests. Inspect actual links and formatting after initial deployment.

## Add a lesson

Add the filename stem in spaces.json under its space after the overview, then add pages/STEM.md. Use lowercase letters for stems. Supported markup includes a leading H1, H2 headings, single-line paragraphs, hyphen bullets, plain fenced blocks, HTTPS links and sibling Markdown links. Course indexes are generated automatically. The interactive e-fold slider is specific to the offline reader. The Confluence page has the equivalent numerical examples. Test with `python3 -m unittest -v`, then build the preview. Unpublished changes should stay in a branch until reviewed.

## Single-file distribution

Run `python3 bundle.py ~/Downloads/qg_publish.py` from community/ to rebuild the standalone publisher from the checked-out lessons, space list, reader and bridge. It includes no private directory. Run `python3 ~/Downloads/qg_publish.py` for interactive publication or append `preview` for offline reading. Rebuild after source changes. Use only one publisher version for a given rollout to avoid restoring earlier content.
