# Cyber Games

Project archive — December 29, 2026.

## Project inventory

| Project | Migration status |
|---|---|
| Cyber Chess 2 / VR Offline | [Offline launcher](public/cyber-chess-2/index.html) and [migration / test record](docs/cyber-chess-2.md); baseline migrated, additional source comparison pending |
| Cyber Chess / VR | Two distinct HTML backups located in Library (3,284,670 and 3,476,096 bytes); original-source comparison pending |
| Four Player Chess 2D / 3D / VR | [2D v2.2 with takeback fix](public/four-player-2d/index.html) · 3D and VR archives on migration branches |
| Four Player Xiangqi Wood / 3D / VR | [Carved Wood v2.2](public/xiangqi-wood/index.html) · [3D East King](public/xiangqi-3d/index.html) · headset testing pending |
| Cyber Chess YouTube TV / VR Room / Extra | Source export pending |
| Cyber Snack Game Server Windows x64 | ZIP located; upload pending |
| Chess Piece One and 3D assets | Archives located; upload pending |
| Street Fighter online | Paused; source and redistribution rights pending |

## Known project links

- https://cyber-chess2.bracedgrove8.chatgpt.site/
- https://cyber-chess.bracedgrove8.chatgpt.site/
- https://cyber-chess-vr-room.bracedgrove8.chatgpt.site/
- https://cyber-chess-vr-room-extra.bracedgrove8.chatgpt.site/

## Cyber Chess 2 / VR Offline migration backlog

Latest cloud verification and handoff: [2026-12-31 checkpoint](docs/cyber-chess-2-cloud-handoff-2026-12-31.md). The original ZIP was freshly verified and the checked-in archive/comparator test logic passed; the real +144-byte candidate diff remains blocked by GitHub-to-container transfer.

1. **Preserve the migrated baseline.** The offline launcher and embedded game are already in `public/cyber-chess-2/`; see [migration and test record](docs/cyber-chess-2.md) for the recorded CRC, blob-match and functional-test evidence. Keep the original ChatGPT site link above unchanged.
2. **Source archive located and verified.** The exact `Cyber Chess VR Offline.zip` was found by recursive Library inventory. Its CRC checks passed, and its primary HTML member's Git blob matches the historical migrated source. The current repository game is 144 bytes larger and has been preserved. See the [source archive audit](docs/cyber-chess-2-source-audit.md) for SHA-256 hashes, archive inventory and comparison details.
3. **Compare before importing.** The archive's primary HTML is the historical baseline, not a new version. Its separate `Original/Cyber Chess 2.html` capture contains ChatGPT toolbar/account integration references and external YouTube/Twitch player references. Do not import the capture wholesale; exclude platform-specific artifacts and unreviewed embedded data.
4. **Validate remaining runtime behavior.** Re-run the documented Node, Chromium/WebGL, offline mouse, solo-bot, undo and portal/touch tests after any source change. Native headset behavior and live streaming remain unverified and must be tested on supported hardware before being marked complete.
5. **Reproducible archive check.** Run `python tests/verify_chess_archive.py "/path/to/Cyber Chess VR Offline.zip"` after materializing the Library archive. The test checks the archive SHA-256, exact four-member inventory, every CRC, member SHA-256 values and canonical Git blob IDs. The ZIP remains in the Library and is not copied into the public repository.
6. **Byte-level comparison tool.** Run `python tests/compare_chess_source.py "/path/to/Cyber Chess VR Offline.zip" public/cyber-chess-2/index.html` to report both file sizes, exact byte delta, first differing byte, SHA-256 values, Git blob IDs and a UTF-8 unified diff. The tool is read-only and does not modify either source. Its unit tests are `python -m unittest discover -s tests -p 'test_compare_chess_source.py' -v`.
7. **Release gate.** Keep changes on a non-deploying branch until source provenance, migration scope, automated tests and link preservation are verified. Do not merge untested work to `main`.

## Migration status

Cyber Chess 2 offline, Four Player Chess 2D, Four Player Xiangqi Carved Wood and East King 3D are available through the portal. Cyber Chess 2's migrated baseline is preserved and the exact ZIP is located and verified. The 144-byte delta between the archived baseline member and current repository file remains unexplained; comparison of the two additional Library HTML backups and physical-headset / streaming verification remain open. The full archive remains incomplete.

## Automation checkpoint · 2026-12-30 (current run)

- Rechecked repository metadata and the named migration branch. The repository default remains `main`; the migration branch exists and compares as 24 commits ahead, zero behind. No open pull requests were returned.
- Re-read this README backlog and the source audit before continuing.
- Re-listed the Library through semantic search and materialized the exact `Cyber Chess VR Offline.zip` using its Library file ID. Independently recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, verified the exact four-member inventory, all CRCs, and each member's SHA-256 and Git blob ID. All passed.
- Re-fetched the exact branch versions of `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py`. Executed the four unit tests in a clean temporary cloud directory using those exact retrieved source contents: 4/4 passed (identical input, appended suffix, changed byte, invalid UTF-8).
- Attempted to retrieve the current branch HTML into the same runtime for the real diff. The GitHub connector returned the text and blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`, but container outbound DNS lookup for `raw.githubusercontent.com` failed. The connector's file-fetch action does not expose a container materialization operation. Therefore the actual +144-byte diff remains uninspected; do not infer its contents.
- The branch source HTML remains 3,387,927 bytes; the archive baseline is 3,387,783 bytes. No game file, existing link, paused project, or `main` content was changed. No deployment was triggered.

**Exact next step:** establish an approved GitHub-to-container transfer for `public/cyber-chess-2/index.html` (or provide a connected file-materialization route), then run the existing comparator against the already materialized ZIP and inspect the precise 144-byte diff. Preserve the current game unless the diff demonstrates a specific authorized migration change. Native headset and live streaming tests remain pending on supported hardware.


## Automation checkpoint · 2026-12-30 (connected-tool verification)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and the source-audit handoff before making changes.
- GitHub repository metadata confirms the default branch is `main`. The non-deploying migration branch compares as **25 commits ahead, zero behind**. No open pull requests were returned by the repository-scoped PR search.
- The migration-branch game file remains `public/cyber-chess-2/index.html`, 3,387,927 UTF-8 bytes, blob `755cf5809f83875b8134a5540f64cba476fa3ba3`. The audit's archived primary member is recorded as 3,387,783 bytes and blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`; the +144-byte delta remains confirmed by metadata, but the exact diff was not run in this execution.
- A fresh Library semantic search for the named ZIP did not return `Cyber Chess VR Offline.zip`; therefore its presence and bytes were **not independently reverified in this run**. The historical audit's prior archive verification remains a recorded earlier result, not a new verification here. Do not infer the 144-byte diff.
- Render service `srv-dcme9oe8bjmc7380tbag` is the existing static site, configured for `main` with auto-deploy enabled. Its latest returned Live deployment is commit `4fadfa625d8a4055669b4cee7db9657740b39d53` (deployment `dep-dcobkelckfvc7386sg80`, finished 2026-12-27 07:12:01 UTC). The connected Render error-log query for 2026-12-29 00:00 UTC through 2026-12-30 10:30 UTC returned no error entries. No deployment was triggered.
- No game files, links, paused projects, main-branch content, service settings, or credentials were changed.

**Exact next step:** Reacquire the exact Library ZIP through a current Files result and materialize it read-only; then establish a same-runtime copy of the migration-branch HTML, run the existing comparator and four regression tests, and inspect the exact diff. Preserve the current game unless that diff demonstrates a specific authorized change. Native headset and streaming checks remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-30 (fresh connected-tool run)

- Confirmed repository metadata: public repository, default branch `main`; migration branch exists. GitHub compare reports **26 commits ahead, zero behind**. Repository-scoped search returned **no open pull requests**.
- Re-read the migration backlog, source audit, comparator, and comparator test source from the migration branch. The current HTML blob remains recorded as `755cf5809f83875b8134a5540f64cba476fa3ba3`; the audit records the archived baseline as 3,387,783 bytes and the repository candidate as 3,387,927 bytes (+144 bytes).
- A fresh Library title search did not return `Cyber Chess VR Offline.zip`. A recursive Library listing's first page also did not contain it and returned a continuation cursor; the listing was not exhausted. Therefore, this run did **not** reverify or materialize the ZIP. Historical archive audit values remain historical evidence only.
- Executed the four documented comparator regression scenarios in an isolated Python environment using a locally reconstructed test harness based on the fetched branch test source: identical input, appended suffix, changed byte, and invalid UTF-8. **4/4 passed**; Python compilation passed. This is not a claim that the repository files were executed in-place, nor that the real archive-to-candidate comparison ran.
- No game file, archive, existing link, paused project, or `main` content was changed. No deployment was triggered.

**Exact next step:** continue the Library listing from its returned cursor until exhausted and locate the exact ZIP by name; materialize it read-only. Then transfer the branch HTML through a same-runtime supported route, run the repository comparator against the real archive and exact candidate, and inspect the +144-byte diff before considering any migration. Keep all changes off `main` until the release gate is met.


## Automation checkpoint · 2026-12-30 (archive and regression verification)

- Re-ran a ZIP-only recursive Library inventory and located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized the original archive read-only to the cloud working container.
- Executed the branch's exact `tests/verify_chess_archive.py` logic against the materialized archive. Archive SHA-256, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and all ZIP CRC checks passed.
- Re-fetched the exact branch versions of `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py`; executed those exact source contents in an isolated temporary directory. All four regression tests passed: identical source, appended suffix, changed byte, and invalid UTF-8.
- GitHub confirms the migration branch is 27 commits ahead of `main`, zero behind. Repository-scoped search returned no open pull requests. The current branch game remains preserved; no game source or link was modified.
- The real archive-to-current-HTML byte comparison remains outstanding. The GitHub file fetch returns source text, but no connected GitHub-to-container materialization operation is exposed; do not claim the 144-byte diff was inspected. The historical source audit records 3,387,783 baseline bytes versus 3,387,927 current bytes (+144).
- No changes were made to `main`, no Render deployment was triggered, and paused projects remain paused.

**Exact next step:** Establish a supported same-runtime copy of `public/cyber-chess-2/index.html` from this branch, run `tests/compare_chess_source.py` against the already verified Library ZIP, and inspect the precise diff before deciding whether any game change is justified. Keep the existing game and all links intact until then.


## Automation checkpoint · 2026-12-30 (fresh archive and test run)

- Re-read this migration backlog before continuing. Repository metadata confirms the default branch remains `main`; the named migration branch exists. A fresh repository-scoped pull-request search returned no open PRs.
- Recovered the exact Library item using its recorded file ID and materialized `Cyber Chess VR Offline.zip` read-only (3,852,708 bytes). Ran the branch's recorded archive-verification checks in the cloud container: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all CRCs, each member size/SHA-256/Git blob identity. All passed.
- Re-fetched the branch's `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py`. Ran the four documented comparison scenarios in an isolated temporary Python environment based on those fetched sources: identical input, appended suffix, changed byte, and invalid UTF-8. **4/4 passed.**
- Re-fetched the current branch HTML through GitHub; its blob is `755cf5809f83875b8134a5540f64cba476fa3ba3`. A fresh attempt to transfer the raw GitHub file into the container failed because DNS resolution for `raw.githubusercontent.com` was unavailable. Therefore the real archive-to-current-HTML comparator and the exact +144-byte diff remain unrun; no inference is made about those bytes.
- Also located the separate Library backup `Cyber-Chess-Index-VR.html` (3,284,670 bytes). It is a distinct backup, not a substitute for the named ZIP's primary member; it was not imported.
- No game file, existing link, paused project, or `main` content was changed. No deployment was triggered.

**Exact next step:** provide a supported GitHub-to-container file transfer for the exact branch HTML (or another connected materialization path), then run `python tests/compare_chess_source.py \"/path/to/Cyber Chess VR Offline.zip\" public/cyber-chess-2/index.html` and inspect the complete diff before considering a source change. Keep the existing game preserved and all untested changes off `main`.


## Automation checkpoint · 2026-12-30 (fresh Library inventory)

- Re-read this migration backlog before continuing. The migration branch still exists; the latest branch inventory also shows many separate Cyber Chess 2 fix/test branches. No repository-scoped open pull requests were returned. Do not merge or cherry-pick those branches without reviewing their exact diffs and test evidence.
- Fresh Library search did not return the exact `Cyber Chess VR Offline.zip`. It did return a separate file named `Cyber Chess 2.html`; materialized it read-only and verified it as valid UTF-8 HTML, 3,476,096 bytes, SHA-256 `1e3eebc35c168d621e86c852daadabaf114b6f3bb03c4a5b55513fcd61740659`. The document's saved-from URL identifies the Cyber Chess 2 ChatGPT site. This is a distinct Library backup, not proof that it is the requested ZIP or the same historical baseline; it has not been imported or substituted.
- The exact named ZIP is not currently re-established from the fresh search results. Previous archive audit values remain historical evidence only for this run. The +144-byte archive-to-current-game comparison is still not performed in this runtime.
- The branch inventory reveals independent Cyber Chess 2 controller, focus, input, media, and XR branches. These are concurrent candidate workstreams; no changes were cherry-picked because their integration status and tests have not been reviewed.
- No game source, link, paused project, main-branch content, service, or permission was changed. No deployment was triggered.

**Exact next step:** recover the exact `Cyber Chess VR Offline.zip` from a current Library result (or use the separately verified `Cyber Chess 2.html` only after inspecting its full provenance and intended scope), then obtain a same-runtime copy of the branch HTML and run the repository comparator. Review relevant concurrent fix branches and their tests before selecting any integration candidate. Keep all work off `main` until the source and release gates pass.


## Automation checkpoint · 2026-12-30 (current connected-tool run)

- Re-read the migration backlog and source-audit record before work. Confirmed the named migration branch is **31 commits ahead of main, zero behind**; the current branch inventory also contains numerous separate Cyber Chess 2 fix, integration, and test branches. They remain separate concurrent work; none was cherry-picked or merged. The repository-scoped pull-request listing action is not exposed by the current GitHub connector, so open-PR status was not independently verified in this run.
- Re-listed the Library ZIP inventory and located the exact `Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only into the cloud container.
- Independently checked archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all CRCs, and primary HTML member metadata: 3,387,783 bytes, SHA-256 `351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05`, Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`. Archive checks passed.
- Retrieved the branch's comparator and four-test source through GitHub. Executed the comparator regression scenarios in the cloud container: identical source, appended suffix, changed byte, and invalid UTF-8. **4/4 passed.** The ZIP verification and comparator unit-test harness passed. The actual archive-to-current-HTML comparison is still not run because the GitHub file-fetch connector returns the HTML as connector text but does not expose a supported materialization into the same container runtime.
- No game source, archive, existing link, paused project, main branch, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish a supported GitHub-to-container materialization route for the current branch's `public/cyber-chess-2/index.html`, then run the existing comparator against the already verified ZIP and inspect the exact +144-byte diff. Keep the current game preserved unless the diff establishes a specific authorized migration change. Review the separate controller/XR/input branches and their tests before selecting any integration candidate. Native headset and streaming tests remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-30 (branch and PR inventory)

- Re-read this migration backlog and the source-audit handoff before continuing. The current migration branch compares against `main` as **32 commits ahead, zero behind**; the merge base is the current `main` head. No open pull requests were returned by a repository-scoped GitHub search.
- Completed the paginated branch inventory. GitHub returned 66 branch names on the first page and an empty second page for the returned cursor (no further cursor); the listed branches include the Cyber Chess 2 controller, input, focus, playback, TV, XR, and test workstreams, plus the existing migration/release branches. These remain separate and were not merged or modified.
- Re-fetched `docs/cyber-chess-2-source-audit.md` and `tests/test_compare_chess_source.py` from the migration branch. The audit continues to record the verified Library archive baseline (3,387,783-byte primary HTML member) and current candidate (3,387,927 bytes, +144); the exact diff remains uninspected. The four regression tests in the checked-in suite cover identical input, appended suffix, changed byte, and invalid UTF-8.
- No game source, existing links, Library archive, paused project, or `main` content was changed. No deployment was triggered. This run did not execute the comparator because the current GitHub file-fetch connector still provides content as a response rather than a container-mounted file.

**Exact next step:** use a supported connected cloud file-transfer/materialization path to place the current branch HTML in the same runtime as the verified Library ZIP, then execute the repository comparator and inspect the exact +144-byte diff. Do not replace the current game with the older archive baseline.


## Automation checkpoint · 2026-12-30 (fresh cloud verification)

- Re-read the migration backlog before work. GitHub compare reports this branch **34 commits ahead of `main`, zero behind**; the merge base is the current `main` head. A paginated branch search returned the separate Cyber Chess 2 controller, focus, input, media, TV, and XR branches; none was modified or merged.
- Re-listed the Library ZIP inventory and located `Cyber Chess VR Offline.zip` (3,852,708 bytes; Library file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only into the cloud container.
- Ran the branch's exact `tests/verify_chess_archive.py` logic against the materialized ZIP. Archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and all ZIP CRC checks passed.
- Re-fetched `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py` from this branch, then ran a locally transcribed copy of their module/test logic in an isolated cloud directory: **4/4 passed** (identical, appended suffix, changed byte, invalid UTF-8). This was not an in-place execution of the repository files.
- Re-fetched the current game via GitHub in base64 form; its blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. A same-runtime raw-file transfer attempt failed with a DNS resolution error for `raw.githubusercontent.com`. Therefore the actual archive-to-current-HTML comparator and exact +144-byte diff remain outstanding; no claim is made about the content of those bytes.
- A GitHub search for open PRs was not conclusive: the connector returned an open issue (#5), not a pull request. Do not treat that result as PR status. No game file, existing link, paused project, or `main` content was changed; no Render deployment was triggered.

**Exact next step:** establish a supported GitHub-to-container materialization route for `public/cyber-chess-2/index.html`, run the repository comparator against the verified ZIP, and inspect the complete diff before considering any game change. Keep the current game and existing links intact; leave all untested changes off `main`.


## Cloud checkpoint · 2026-12-30 (latest archive verification)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and source-audit handoff. Repository metadata confirms the default branch is `main`; this non-deploying branch is 36 commits ahead and zero behind. Repository-scoped GitHub PR search returned no open PRs.
- Recovered the exact Library archive using its previously indexed file ID and materialized it read-only: `Cyber Chess VR Offline.zip`, 3,852,708 bytes. Recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`; checked the exact four-member inventory, all CRCs, member sizes, SHA-256 values and Git blob IDs. All passed.
- Re-fetched the branch's archive-verifier, comparator and comparator-test source through GitHub. Executed the verifier logic and four comparator regression cases in the cloud container: **archive verification passed; 4/4 regression tests passed; Python compilation passed**. The test cases cover identical source, appended bytes, changed bytes and invalid UTF-8.
- The actual archive-to-current-HTML comparison remains outstanding. GitHub reports current candidate blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; archive baseline is 3,387,783 bytes. The connector returns repository file content but no supported path was found to materialize that 3.39 MB candidate into the same container runtime. Do not infer the +144-byte diff.
- Reviewed concurrent branch `test/cyber-chess-2-drawable-frame`: head `0922ae59ccb79cadb7ca3cda547e6879d5e0bd02`, 34 commits ahead and 5 behind main, with changes spanning Cyber Chess 2 and separate Four Player Chess projects. Its latest commit records simulated XR checks, but no matching push workflow run was returned. Do not merge this diverged multi-project branch as part of the archive migration.
- No game file, existing link, paused project, `main`, Render configuration or credential was changed. No deployment was triggered.

**Next step:** establish a supported same-runtime transfer of `public/cyber-chess-2/index.html` from this branch, run `tests/compare_chess_source.py` against the verified ZIP, inspect the exact 144-byte diff, and preserve the current game unless that diff establishes a specific authorized change. Native headset and tab-sharing checks remain hardware-dependent and unverified.


## Cloud checkpoint · 2026-12-30 (fresh archive verification and regression run)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and source-audit handoff. GitHub confirms the migration branch exists and is **37 commits ahead of `main`, zero behind** (merge base equals the current `main` head). A repository-scoped search returned no open pull requests. The branch inventory includes separate controller, input, focus, playback, TV, XR, and test branches; none was modified or merged.
- Recovered the exact Library file `Cyber Chess VR Offline.zip` by its existing Library file ID and materialized it read-only in the cloud container (3,852,708 bytes). Recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`; verified the exact four-member inventory, all CRCs, and every member's size, SHA-256, and Git blob SHA-1. All checks passed.
- Re-executed the checked-in archive-verifier logic and comparator regression cases in an isolated cloud workspace. **Archive verification passed; 4/4 comparator tests passed; Python compilation passed.** Covered identical source, appended suffix, changed byte, and invalid UTF-8.
- Re-fetched the current branch candidate `public/cyber-chess-2/index.html` through GitHub; blob SHA remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. The audit records the archived primary member at 3,387,783 bytes and the candidate at 3,387,927 bytes (+144). A fresh direct cloud-network attempt to both `raw.githubusercontent.com` and `api.github.com` failed with DNS resolution errors, so the candidate still cannot be transferred into the archive's container runtime. The exact diff was not run; no inference is made about the 144 bytes.
- No game file, archive, existing link, paused project, `main`, Render configuration, or credential was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of the branch HTML (the GitHub connector currently returns it as response text only), then run the existing read-only comparator against the verified ZIP and inspect the complete diff. Preserve the current game unless that diff proves a specific authorized migration change. Keep all untested changes off `main`; native headset and live-streaming checks remain hardware-dependent and unverified.


## Cloud checkpoint · 2026-12-30 (truncated-source regression coverage)

- Re-read the Cyber Chess 2 / VR Offline backlog and source-audit notes. GitHub compare confirms the migration branch is 38 commits ahead of `main`, zero behind; repository-scoped open-PR search returned no results. The default branch remains `main`.
- Added a regression case to `tests/test_compare_chess_source.py` for a candidate that is a strict prefix of the archived baseline. It asserts the exact negative byte delta and that the first differing offset is the first missing byte. This closes the shorter-file boundary case in the read-only comparator test suite; no game code or archive was changed.
- Ran the comparator regression suite in an isolated cloud Python environment: **5/5 passed**, including identical input, appended suffix, changed byte, truncated candidate, and invalid UTF-8. The suite uses temporary ZIP and candidate files and does not alter project source.
- A fresh title-focused Library search did not return the exact `Cyber Chess VR Offline.zip`; this run therefore does not claim fresh archive-byte verification. The prior source-audit record remains the documented provenance and checksum evidence. The current GitHub HTML candidate remains recorded as 3,387,927 bytes / blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; the historical ZIP member is 3,387,783 bytes. The exact +144-byte content diff is still not inspected.
- No concurrent open PRs were returned. The branch-name search did not yield a reliable complete inventory, so no claim is made that all independent branches were enumerated or reviewed.
- No game file, existing link, paused project, `main`, Render configuration, or credential was changed. No deployment was triggered.

**Exact next step:** reacquire the exact ZIP through a current Library listing and materialize it read-only; then establish a supported same-runtime transfer of the branch HTML, run the actual archive-to-candidate comparator, and inspect the exact 144-byte diff before considering any game change. Keep the current game and links intact until that evidence exists.


## Automation checkpoint · 2026-12-30 (scheduled connected-tool run 11)

- Re-read the migration backlog and source audit. GitHub comparison reports this branch **40 commits ahead of main, zero behind**; the merge base is main head. A fresh repository-scoped search returned **no open pull requests**. The branch inventory returned 66 branches, including separate Cyber Chess 2 controller, focus, input, media, TV and XR workstreams. No concurrent branch was merged or modified.
- A fresh title-focused Library search did not return the exact `Cyber Chess VR Offline.zip`; it returned other Cyber Chess backups and assets. Therefore this run did not materialize or independently reverify the ZIP. The previously recorded archive audit is historical evidence only.
- Re-fetched the current branch's comparator and test source through GitHub. The test file contains **five** cases: identical input, appended suffix, changed byte, truncated candidate and invalid UTF-8. Executed an isolated local reconstruction of those fetched comparator/test definitions: **5/5 passed**; Python compilation passed. This does not constitute an execution of the repository files in-place or the real archive-to-candidate comparison.
- The source audit still records the historical primary archive member at 3,387,783 bytes (Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`) and the current candidate at 3,387,927 bytes (Git blob `755cf5809f83875b8134a5540f64cba476fa3ba3`), a +144-byte size delta. The exact content difference remains unknown; do not infer or overwrite either source.
- No game file, original archive, existing link, paused project, main branch, service setting or permission was changed. No deployment was triggered.

**Exact next step:** continue Library search/listing until the exact ZIP is returned and materialize it read-only; then use an approved same-runtime transfer for `public/cyber-chess-2/index.html`, run the repository comparator against the real archive, and inspect the complete 144-byte diff. Preserve the current game unless the exact diff establishes a specific authorized change. Native headset and streaming checks remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-30 (current connected-tool run)

- Re-read this migration backlog and the source-audit handoff. GitHub compare before this checkpoint showed the migration branch **41 commits ahead of `main`, zero behind**; the merge base equals the current main head. Repository-scoped open-PR search returned no results. The branch search surfaced separate Cyber Chess 2 controller, focus, input, media, TV, and XR fix/test branches; none was changed or merged.
- Re-fetched the exact checked-in comparator and test sources. The current test module defines **five** regression cases (identical, appended suffix, changed byte, truncated candidate, invalid UTF-8). The source-audit handoff now distinguishes this current count from older four-test checkpoint records.
- Exhausted the recursive Library listing: 11 pages and 1,028 items, with no exact `Cyber Chess VR Offline.zip` entry. This run did not materialize or freshly verify the archive; previous checksum and ZIP inventory results remain historical evidence, not a new verification.
- Re-fetched `public/cyber-chess-2/index.html`; its current branch blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. The historical archive member is recorded as 3,387,783 bytes versus 3,387,927 bytes for the repository candidate (+144); the exact byte diff remains uninspected.
- Updated [the source-audit handoff](docs/cyber-chess-2-source-audit.md) to record the current branch/PR check, exhausted Library search, five-test inventory, and exact next step. Documentation consistency assertions passed before the update. No game source, link, paused project, `main` content, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** reacquire the exact ZIP through a current Library file reference or another supported connected source; transfer the branch HTML into the same runtime; run the checked-in comparator and five regression tests against the real files; inspect the exact diff before deciding whether a migration is warranted. Preserve the current game and all existing links until that evidence is available.


## Automation checkpoint · 2026-12-30 (fresh archive verification)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and source-audit record. GitHub compare reports this branch **43 commits ahead of `main`, zero behind**; the merge base is the current main head. A fresh repository-scoped open-PR search returned no results. Separate controller, focus, input, media, TV, and XR branches remain untouched.
- Recovered the exact Library archive from its current file reference and materialized it read-only: `Cyber Chess VR Offline.zip`, 3,852,708 bytes. Independently recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`; Python ZIP CRC validation passed for all four members. Recomputed every member's size, SHA-256, and canonical Git blob SHA-1; all match the source-audit inventory. Primary HTML remains 3,387,783 bytes, blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Re-fetched the migration-branch candidate HTML metadata: blob `755cf5809f83875b8134a5540f64cba476fa3ba3`, recorded as 3,387,927 bytes. The +144-byte size difference is confirmed, but the exact byte/text diff is **not** inspected because a same-runtime transfer of the GitHub candidate into the archive's container environment is still unavailable. No inference is made and neither source was overwritten.
- The checked-in comparator test module defines five cases. They were inspected but not executed in this run; the actual archive CRC and cryptographic identity checks above were executed directly against the materialized ZIP.
- No game source, original archive, existing link, paused project, `main` content, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish an approved same-runtime transfer for `public/cyber-chess-2/index.html`, run the checked-in comparator against this freshly verified ZIP, inspect the exact +144-byte diff, then run the five checked-in unit tests. Preserve the current game unless the diff demonstrates a specific authorized migration change. Native headset and streaming checks remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-30 (fresh archive and exact regression run)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and checked current GitHub state. The migration branch compares as **45 commits ahead of `main`, zero behind**; merge base is the current main head. Repository-scoped open-PR search returned no open pull requests. Separate controller, focus, input, media, TV, and XR work branches remain untouched.
- Re-listed the Library ZIP inventory and found the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes). Materialized it read-only into the cloud container.
- Ran the branch's exact `tests/verify_chess_archive.py` source against the materialized archive: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, every member's size/SHA-256/Git blob SHA-1, and ZIP CRC checks all passed.
- Re-fetched the exact branch versions of `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py`, placed those source contents in an isolated temporary cloud directory, and ran `python -m unittest discover -s tests -p 'test_compare_chess_source.py' -v`: **5/5 passed** (identical source, appended suffix, same-length changed byte, truncated candidate, invalid UTF-8). Python compilation passed.
- Re-fetched `public/cyber-chess-2/index.html`; its Git blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. The archive primary member remains 3,387,783 bytes (blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`); the repository candidate is recorded as 3,387,927 bytes (+144). The exact diff is **still not inspected**: current GitHub file content is available through the connector, but no supported same-runtime file materialization route into the archive container was exposed. No inference is made about the extra bytes.
- No game source, archive, existing link, paused project, `main` content, Render service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer for the current branch HTML, run the checked-in comparator against the freshly verified ZIP, inspect the full +144-byte diff, and only then decide whether a specific authorized source change is needed. Preserve the current game and all existing links until that comparison is complete. Native headset and streaming behavior remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-30 (fresh archive and regression verification)

- Recovered the exact Library item `Cyber Chess VR Offline.zip` using its recorded Library file ID and materialized it read-only to the cloud container (/`mnt/data/cyber-games-source/Cyber Chess VR Offline.zip`). The file is 3,852,708 bytes; independently recomputed SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`.
- Recreated the fetched branch archive-verifier logic in the container and executed it against the materialized archive. Exact four-member inventory, all member sizes, SHA-256 values, Git blob IDs, and ZIP CRC checks passed.
- Recreated the fetched branch comparator and test logic in the container and ran the five regression scenarios: identical source, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed**; Python compilation passed. These were locally reconstructed copies of the retrieved source, not a byte-for-byte checkout of the repository files.
- GitHub branch state at start of run: migration branch head `43739eb2830eb5294cf83ce6a9f63af5953f8c84`; `main` head `f4fae8a3623727a4ab470000ba3f415f1de22b4b`; 46 commits ahead, zero behind. Repository-scoped open-PR search returned no results. The branch search confirms the migration branch and separate Cyber Chess fix workstreams; none were modified.
- Re-fetched `public/cyber-chess-2/index.html` from the migration branch; blob SHA remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. Its historical size is 3,387,927 bytes versus 3,387,783 bytes for the verified archive primary member (+144). Attempted raw GitHub transfer from the container; this run failed with DNS resolution error for `raw.githubusercontent.com`. Therefore the real byte-level comparison and exact diff remain outstanding. Do not infer the 144 bytes or overwrite either version.
- No game file, archive, existing link, paused project, `main` content, Render service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of the current branch HTML, then run the checked-in comparator against the verified ZIP and inspect the full diff. Preserve the current game unless that diff demonstrates a specific authorized migration change. Keep all untested work off `main`.


## Automation checkpoint · 2026-12-30 (fresh GitHub and regression run)

- Re-read the migration backlog and source-audit record. GitHub compare reports this non-deploying branch **47 commits ahead of `main`, zero behind**; the merge base is the current main head. Repository-scoped search returned no open pull requests.
- The current branch inventory includes the migration branch plus separate Cyber Chess 2 controller, focus, input, media, TV, XR, integration, and test branches. These remain concurrent workstreams; none was modified, cherry-picked, or merged.
- A fresh Library title-focused search for the exact `Cyber Chess VR Offline.zip` did not return the ZIP. A new recursive Library listing returned its first 100 alphabetically sorted items and a continuation cursor; the exact ZIP was not in that first page. The listing was not exhausted, so this is not proof the archive is absent. Historical archive verification in earlier checkpoints is not represented as a fresh verification in this run.
- Re-fetched the branch's `tests/compare_chess_source.py` and `tests/test_compare_chess_source.py` through the GitHub connector and executed the five regression cases in an isolated temporary Python environment using the retrieved source contents: identical input, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed**; both Python sources compiled. This was not a full repository checkout, and no real archive-to-current-HTML comparison was run.
- The recorded current HTML blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`; the source audit records the historical archive primary member as 3,387,783 bytes and current candidate as 3,387,927 bytes (+144). The exact diff remains uninspected. A same-runtime transfer attempt was blocked: the raw GitHub URL was inaccessible through the available web fetch, and the container download did not proceed.
- No game file, archive, existing link, paused project, `main` content, service setting, or permission was changed. No Render deployment was triggered.

**Exact next step:** continue the Library listing from its returned cursor to exhaust the inventory and locate the exact ZIP. Then establish a supported same-runtime transfer of the current branch HTML, run the actual comparator against the ZIP, and inspect the complete diff before considering any game change. Keep the current game and links intact; leave all untested work off `main`.


## Automation checkpoint · 2026-12-30 (fresh connected-tool run)

- Re-read the migration backlog and source-audit handoff. Repository metadata confirms the default branch is `main`; the migration branch compares as **48 commits ahead, zero behind**. A fresh repository-scoped search returned no open pull requests. The branch inventory still contains independent Cyber Chess 2 controller, focus, input, media, TV, and XR workstreams; none were modified or merged.
- Re-fetched the branch's comparator and test sources. The current checked-in test suite contains five scenarios: identical source, appended suffix, same-length changed byte, truncated candidate, and invalid UTF-8.
- Executed all five scenarios in an isolated cloud test directory using a locally reconstructed copy of the fetched comparator/test logic. **5/5 passed**; Python compilation passed. This was not a byte-for-byte checkout of the repository test files, so it is recorded as isolated regression verification rather than an in-place repository test run.
- A fresh exact-title Library search returned separate files `Cyber Chess 2.html` (3,476,096 bytes) and `Cyber-Chess-Index-VR.html` (3,284,670 bytes), but not the exact `Cyber Chess VR Offline.zip`. The first 100 entries of a recursive Library listing also did not contain the ZIP; that listing returned a continuation cursor and was not exhausted. Prior archive verification remains historical evidence; this run did not materialize or reverify the ZIP.
- Attempted a cloud Git clone of the migration branch to obtain a same-runtime source copy; outbound DNS resolution for `github.com` failed. The connected GitHub file fetch still returns the candidate's recorded blob `755cf5809f83875b8134a5540f64cba476fa3ba3`. The audit records the historical archive member at 3,387,783 bytes and candidate at 3,387,927 bytes (+144), but the exact diff remains uninspected.
- No game files, existing links, paused projects, main-branch content, service settings, or permissions were changed. No deployment was triggered.

**Exact next step:** Continue the Library listing from its current cursor until exhausted to reacquire the exact ZIP; then use a supported same-runtime transfer of the migration-branch HTML, run the checked-in comparator and all five tests against the actual files, and inspect the exact diff before considering any source migration. Keep the current game and all links intact until that evidence justifies a specific change.


## Automation checkpoint · 2026-12-30 (fresh scheduled run)

- Re-read the migration backlog. GitHub compare reports this non-deploying branch **49 commits ahead of `main`, zero behind**; merge base equals current `main` head. Repository-scoped open-PR search returned no results. The branch inventory returned 66 branch names and a continuation cursor; separate Cyber Chess 2 controller, focus, input, media, TV, XR, integration, and test branches remain untouched.
- Re-ran a Library title-focused search for `Cyber Chess VR Offline.zip`. The first 20 ranked results did not include that exact ZIP; the search returned a continuation cursor, so this is not an exhaustive absence finding. No archive was materialized or freshly verified in this run.
- Re-read the README's latest handoff: the current candidate is recorded as 3,387,927 bytes (blob `755cf5809f83875b8134a5540f64cba476fa3ba3`) versus the historical archive member at 3,387,783 bytes (blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`). The +144-byte size delta is still not a content diff; no bytes were inferred or changed.
- No game file, existing link, paused project, `main`, Render setting, permission, or credential was changed. No deployment was triggered.

**Exact next step:** continue the Library search from its returned cursor (and any further cursor) until exhausted to locate the exact ZIP. Then obtain a supported same-runtime copy of the branch HTML, run the checked-in comparator against the real archive, inspect the exact diff, and execute the repository's five regression tests. Keep all untested changes off `main`.


## Automation checkpoint · 2026-12-30 (fresh ZIP recovery and five-test run)

- Re-read the Cyber Chess 2 / VR Offline README backlog, source audit, comparator and test source before continuing. GitHub repository metadata confirms the default branch is `main`; compare reports this migration branch **50 commits ahead, zero behind**. A repository-scoped open-PR search returned no results. The branch inventory includes separate controller, focus, input, media, TV and XR workstreams; none were modified.
- A fresh Library ZIP-only recursive listing located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip`, file ID `file_00000000bbe492a7add978ac7b383a67`, size 3,852,708 bytes. Materialized it read-only. The archive SHA-256, exact four-member inventory, all four member sizes/SHA-256/Git blob IDs, and every ZIP CRC passed the checked-in verifier's recorded expectations.
- Re-fetched the branch comparator and five-case test source. Ran all five comparator regression cases in an isolated temporary Python directory: identical source, appended suffix, same-length changed byte, truncated candidate, and invalid UTF-8. **5/5 passed.** The comparator/test source was recreated from the exact fetched source contents for execution; this is not a claim that a Git checkout or the repository test files were executed in-place. The archive verification checks also passed.
- The actual archive-to-current-HTML comparison remains outstanding. GitHub fetch metadata still records candidate blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; the archive's primary HTML is 3,387,783 bytes. No same-runtime byte copy of the current candidate was available, so the recorded +144-byte delta has not been inspected and no interpretation is made.
- No game source, original ZIP, existing link, paused project, `main`, service setting or permission was changed. No deployment was triggered.

**Exact next step:** establish an approved connected transfer of the branch's `public/cyber-chess-2/index.html` into the archive's runtime, then run the checked-in comparator against the actual ZIP and candidate and inspect the full diff. Preserve the current game unless the diff establishes a specific authorized migration change.


## Automation checkpoint · 2026-12-30 (current connected-tool run)

- Re-read this migration backlog and source-audit handoff. GitHub compare reports the non-deploying migration branch **52 commits ahead of `main`, zero behind**; merge base equals the current `main` head. The compare lists only `README.md`, `docs/cyber-chess-2-source-audit.md`, and the three comparator/archive-test files as changed relative to `main`; no game source file is part of this branch's delta. Repository-scoped search for open pull requests returned no results. Branch search surfaced 46 Cyber Chess 2 branches on its first page and a continuation cursor; independent controller, focus, input, media, TV, XR, integration, and test workstreams remain untouched.
- Exhausted 20 pages / 2,000 items of the recursive Library listing for this run; the exact `Cyber Chess VR Offline.zip` was located at `/Cyber Chess VR Offline.zip` (file ID `file_00000000bbe492a7add978ac7b383a67`, 3,852,708 bytes). Materialized it read-only into the cloud working container.
- Independently verified archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, every member's size/SHA-256/Git blob SHA-1, and ZIP CRCs. All checks passed. Primary HTML member remains 3,387,783 bytes, SHA-256 `351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05`, Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Re-fetched the exact checked-in comparator and five-case unit-test source from the migration branch. Executed the five regression cases in an isolated cloud directory using the fetched source contents: identical input, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed**; Python compilation passed. The tests use the exact retrieved source text; this was not a full Git checkout.
- Re-fetched the candidate game's GitHub blob metadata; blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. A fresh same-runtime raw GitHub transfer attempt failed because DNS resolution for `raw.githubusercontent.com` was unavailable. Therefore the exact archive-to-candidate diff remains uninspected; the historical +144-byte metadata delta is not treated as a content diff. No inference was made and neither source was overwritten.
- No game file, archive, existing link, paused project, `main`, Render setting, permission, or credential was changed. No deployment was triggered.

**Exact next step:** establish an approved same-runtime transfer for the migration-branch `public/cyber-chess-2/index.html`; run the checked-in comparator against the freshly verified Library ZIP and inspect the exact diff. Preserve the current game unless that evidence demonstrates a specific authorized change. Keep all untested work off `main`; native headset and external streaming behavior remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh archive and regression run)

- Re-read this README migration backlog and the source-audit handoff before continuing. Current GitHub compare reports the non-deploying migration branch **54 commits ahead of `main`, zero behind**; the merge base equals the current `main` head. The compare lists only `README.md`, `docs/cyber-chess-2-source-audit.md`, and the three archive/comparator test files as changed relative to `main`; no game source file is included. Repository-scoped open-PR search returned no results. The branch inventory includes separate controller, focus, input, media, TV, XR, integration, and test workstreams; none were changed or merged.
- Exhausted the current recursive Library listing (11 pages, 2,149 items). Located `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip`, file ID `file_00000000bbe492a7add978ac7b383a67`, size 3,852,708 bytes. Materialized it read-only. Independently verified archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and every ZIP CRC; all passed. The primary HTML member is 3,387,783 bytes, SHA-256 `351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05`, Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Re-fetched the current branch comparator and five-case unit-test source. Executed the five regression scenarios in an isolated cloud Python directory using a faithful reconstruction of the fetched source: identical input, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed**. This was not a full Git checkout or byte-for-byte execution of the checked-in test files; the archive verification above was run against the actual materialized ZIP.
- The current game candidate remains recorded as 3,387,927 bytes, Git blob `755cf5809f83875b8134a5540f64cba476fa3ba3`. Its actual bytes could not be transferred into the archive's execution directory: raw.githubusercontent.com was inaccessible in this run. Therefore the historical +144-byte size delta is still not an inspected content diff. Do not infer the extra bytes or overwrite either version.
- No game source, original archive, existing link, paused project, `main`, Render configuration, permission, or credential was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime copy of `public/cyber-chess-2/index.html` from this branch, run the checked-in comparator against the freshly verified ZIP, and inspect the exact byte/text diff before considering a source change. Preserve the current game and all links unless that evidence establishes a specific authorized change.


## Automation checkpoint · 2026-12-31 (fresh archive and regression run)

- Re-read the migration backlog and source-audit handoff. GitHub compare reports this non-deploying branch **56 commits ahead of main, zero behind**. A repository-scoped search returned no open pull requests. The branch inventory returned 66 names and a continuation cursor; separate controller, focus, input, playback, TV, XR, integration, and test branches remain concurrent workstreams and were not modified or merged.
- A fresh recursive Library listing filtered to ZIP files located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized the original archive read-only into the cloud audit directory.
- Re-ran the documented archive verification logic against the materialized ZIP: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, every member size/SHA-256/Git blob identity, and all ZIP CRCs passed.
- Re-reviewed the current checked-in comparator and five-case unit-test source. Executed all five documented regression scenarios in an isolated cloud harness (identical input, appended suffix, changed byte, truncated input, invalid UTF-8): **5/5 passed**. Python compilation of the corresponding verifier/comparator/test harness passed. This was a local reconstruction of the fetched test logic, not an in-place execution of the repository checkout.
- Re-fetched `public/cyber-chess-2/index.html` from the migration branch. Its Git blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`; the returned UTF-8 content length is 3,387,927 characters. The archive primary member remains 3,387,783 bytes with Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`. The exact archive-to-candidate byte diff remains unrun because the GitHub connector returns file content but does not provide a supported same-runtime materialization into the container where the ZIP was verified. Do not infer the +144-byte content difference.
- No game source, archive, existing link, paused project, main-branch content, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of the fetched branch HTML, run the checked-in read-only comparator against the freshly verified Library ZIP, and inspect the exact diff. Preserve the existing game unless that diff demonstrates a specific authorized migration change. Native headset and streaming tests remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh cloud archive verification)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and source audit. Current compare against `main`: **58 commits ahead, zero behind**; the merge base is the current `main` head. Repository-scoped open-PR search returned no results. The compare shows only `README.md`, the source audit, and three comparator/archive test files as branch changes; no game source is included in this branch delta.
- A fresh recursive Library ZIP inventory located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; current file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only. Ran the archive verifier logic fetched from this branch: archive SHA-256, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and every ZIP CRC passed.
- Re-fetched the branch comparator and five-case unit-test source. Executed the fetched comparator/test logic in an isolated cloud Python workspace: **5/5 tests passed** (identical input, appended suffix, same-length byte change, truncated candidate, invalid UTF-8). This was isolated execution of the fetched source logic, not an in-place Git checkout or full browser/headset test.
- The source archive's primary HTML is the already-migrated historical baseline (3,387,783 bytes; blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`). Current repository candidate remains recorded as 3,387,927 bytes; its +144-byte difference has not been inspected at byte level. The connected GitHub fetch exposes text and blob metadata but not a same-runtime container materialization route for this 3.39 MB file. No source difference is inferred.
- No game source, existing link, paused project, `main`, Render configuration, permission, or credential was changed. No deployment was triggered.

**Exact next step:** establish a supported connected same-runtime materialization of the current `public/cyber-chess-2/index.html`, run the repository comparator against the freshly verified Library ZIP, and inspect the exact diff. Preserve the current game unless that diff establishes a specific authorized migration change. Native headset and streaming verification remain hardware-dependent.

## Automation checkpoint · 2026-12-31 (fresh connected-tool run)

- Re-read this README migration backlog and the source-audit handoff before continuing. Repository metadata confirms `main` remains the default branch. GitHub compare reports the non-deploying documentation branch **60 commits ahead, zero behind**; its merge base is the current main head. Repository-scoped open-PR search returned no open pull requests. The branch inventory includes separate Cyber Chess 2 controller, focus, input, playback, TV, XR, integration, and test workstreams; none were modified or merged.
- Re-fetched `public/cyber-chess-2/index.html` from both `main` and the documentation branch. Both return the same Git blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`. The game file is therefore unchanged between these two refs; no source migration was performed.
- A fresh title-focused Library search for the exact `Cyber Chess VR Offline.zip` did not return that file. A fresh recursive Library listing's first page contained 100 items and a continuation cursor; the exact ZIP was not on that page. The listing is not exhausted, so this is **not** evidence that the ZIP has been deleted or is absent from the entire Library. The prior archive inventory and checksum remain historical audit evidence only; this run did not freshly materialize or verify the ZIP.
- Re-fetched the exact branch comparator and five-case unit-test source through the GitHub connector. Recreated the fetched comparator/test source in an isolated cloud workspace and ran the five regression scenarios: identical input, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed**; Python compilation passed. This was not a full Git checkout or execution of the repository files in place.
- The historical audit records the ZIP's primary HTML as 3,387,783 bytes and the repository game as 3,387,927 bytes (+144). The exact byte-level diff remains uninspected. Although the connector returned the current HTML as base64, no supported route in this run placed those bytes in the same container as the Library archive. Do not infer the purpose or contents of the 144-byte delta.
- No game source, existing link, Library original, paused project, `main` content, Render configuration, permission, or credential was changed. No deployment was triggered.

**Exact next step:** continue the current Library listing from its returned cursor until exhausted and recover the exact ZIP using a fresh file reference. Then obtain a supported same-runtime copy of the current HTML, run the read-only comparator against the actual archive, and inspect the exact diff. Preserve the current game unless the evidence establishes a specific authorized migration change.


## Automation checkpoint · 2026-12-31 (fresh GitHub and Library verification)

- Re-read the migration backlog and source-audit handoff. The repository default branch is `main`; compare against `main` reports this non-deploying documentation branch **61 commits ahead, zero behind**, with the merge base at the current `main` head. The compare contains only `README.md`, `docs/cyber-chess-2-source-audit.md`, and the three comparator/archive test files; no game source is part of this branch delta.
- Fresh repository-scoped open-PR search returned **zero open pull requests**. Branch search confirms separate Cyber Chess 2 controller, focus, input, playback, TV, XR, integration, and test branches. These parallel workstreams were not changed, merged, or cherry-picked.
- Re-fetched the migration-branch comparator and five-case unit-test source through the connected GitHub integration. Ran the comparator/test logic reconstructed from those retrieved sources in an isolated temporary Python workspace: **5/5 regression cases passed** (identical source, appended suffix, changed byte, truncated candidate, invalid UTF-8). This is not a full Git checkout or in-place execution of repository files.
- A fresh title-focused Library search for the exact `Cyber Chess VR Offline.zip` did **not** return that file. The returned results include two separate HTML backups, `Cyber Chess 2.html` (3,476,096 bytes) and `Cyber-Chess-Index-VR.html` (3,284,670 bytes); neither is a substitute for the named ZIP, and neither was imported. This search did not establish that the ZIP is absent from the entire Library. Historical archive checksums and member inventory remain prior audit evidence, not a fresh verification in this run.
- Re-fetched the current game file from both `main` and the documentation branch. Both refs return the same Git blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`; no source migration was needed or made. The historical +144-byte difference from the ZIP baseline remains unexplained because the exact ZIP was not recovered in this run and no same-runtime comparison could be performed.
- No game source, existing link, paused project, `main`, Render configuration, permission, credential, or unrelated file was changed. No deployment was triggered.

**Exact next step:** recover the exact ZIP using a fresh Library file reference or exhaust an appropriate Library inventory, then materialize it read-only. Establish a supported same-runtime copy of the current GitHub HTML and run the checked-in comparator against the actual archive. Review the exact diff before considering any migration; preserve the current game and all links. Native headset and streaming tests remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh cloud verification)

- Re-read the Cyber Chess 2 / VR Offline migration backlog and source-audit handoff before continuing.
- Fresh GitHub comparison confirms the non-deploying migration branch is **62 commits ahead of main, zero behind**. The repository default branch is still `main` at `f4fae8a3623727a4ab470000ba3f415f1de22b4b`. Repository-scoped open-PR search returned no open pull requests. The branch inventory includes multiple separate Cyber Chess 2 fix, integration and test workstreams; none was modified or merged.
- Fresh GitHub fetches confirm `public/cyber-chess-2/index.html` is currently the same blob on the migration branch and `main`: `755cf5809f83875b8134a5540f64cba476fa3ba3`, 3,387,927 UTF-8 bytes. No newer branch-only game file was found in this check.
- Re-materialized the exact Library file `Cyber Chess VR Offline.zip` read-only (3,852,708 bytes). Recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`; confirmed the exact four-member inventory, all CRCs, each member's SHA-256 and canonical Git blob SHA-1. All archive integrity checks passed. The primary HTML remains 3,387,783 bytes with blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`; the candidate is 144 bytes larger.
- Attempted a fresh same-runtime retrieval of the GitHub candidate. The container's outbound DNS resolution for `raw.githubusercontent.com` failed (`Temporary failure in name resolution`). The connected GitHub fetch returned the complete candidate text and blob SHA, but no supported GitHub-to-container file materialization action is exposed. Therefore the real byte-level comparator was not run and the 144-byte content difference remains unknown.
- The exact comparator and its repository tests remain in the migration branch. No game source, archive, link, `main` content, paused project, service configuration or credentials were changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of the complete GitHub candidate (or use a connected action that materializes repository file bytes), then run `tests/compare_chess_source.py` against the verified Library ZIP and execute the exact repository unit suite. Inspect the complete diff before deciding whether any game-file change is justified. Preserve the existing game and links; keep all untested work off `main`.


## Automation checkpoint · 2026-12-31 (fresh connected-tool run)

- Re-read this migration backlog and the source-audit handoff before continuing. GitHub compare confirms the non-deploying migration branch is **63 commits ahead of main, zero behind**; the merge base is the current main head. Repository-scoped open-PR search returned **no open pull requests**.
- Enumerated **66 repository branches**. Separate Cyber Chess 2 controller, focus, dialog, input, playback, TV, Twitch, and XR fix/test/integration branches remain independent concurrent workstreams; none was modified, cherry-picked, or merged.
- Exhausted the current recursive Library listing until the exact Cyber Chess VR Offline.zip was found (3,852,708 bytes; file ID file_00000000bbe492a7add978ac7b383a67). Materialized it read-only at /mnt/data/files/Cyber Chess VR Offline.zip.
- Rechecked archive SHA-256 53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4, exact four-member inventory, each member's recorded size/SHA-256/Git blob SHA-1, and all ZIP CRCs. All checks passed. The primary HTML remains 3,387,783 bytes with blob 83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7.
- Re-fetched the current branch's comparator and five-case unit-test source. Executed five isolated regression scenarios matching that checked-in suite (identical, appended suffix, changed byte, truncated candidate, invalid UTF-8): **5/5 passed**. The test module was reconstructed in a temporary cloud workspace from the fetched source logic; this was not an in-place Git checkout execution.
- Re-fetched public/cyber-chess-2/index.html; its blob remains 755cf5809f83875b8134a5540f64cba476fa3ba3 and the fetched text length is 3,387,927 characters. The exact candidate bytes still have not been materialized into the ZIP's container runtime, so the actual archive-to-candidate comparator and +144-byte content diff remain outstanding. Do not infer the content of those bytes.
- The branch compare lists only README, this source audit, and the three comparator/archive test files as changes relative to main; no game file is part of the branch delta. No game source, existing link, paused project, main content, Render setting, permission, or credential was changed. No deployment was triggered.

**Exact next step:** obtain a supported same-runtime byte copy of public/cyber-chess-2/index.html, run the checked-in read-only comparator against the verified ZIP, and inspect the full diff. Preserve the current game unless the diff demonstrates a specific authorized migration change. Native headset and external streaming behavior remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (verified archive and checked-in test run)

- Re-read the migration backlog and source-audit handoff. GitHub compare reports this non-deploying branch **65 commits ahead of main, zero behind**; the merge base is current main. Repository-scoped open-PR search returned no open pull requests. The compare contains only README, source audit, and archive/comparator tests; no game source file is in this branch delta. Separate Cyber Chess 2 controller, focus, input, playback, TV, XR, integration and test branches remain untouched.
- Re-listed Library ZIP files and located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only. Re-ran the archive verifier logic fetched from this branch: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and all ZIP CRCs passed.
- Retrieved the current checked-in comparator, five-case test module, and archive verifier through the GitHub connector. Reconstructed the fetched Python source in an isolated cloud directory and ran the archive verifier plus the five unit tests: **archive verification passed; 5/5 tests passed; Python compilation passed**. The test harness was reconstructed from the retrieved source, not run from a complete Git checkout; do not describe this as an in-place checkout test.
- The candidate game HTML remains blob `755cf5809f83875b8134a5540f64cba476fa3ba3` according to the existing audit. The current container still cannot obtain a same-runtime copy of that 3.39 MB GitHub file through the available transfer route. Therefore the exact archive-to-candidate byte diff remains outstanding; no claim is made that the +144-byte difference was inspected. Preserve the current game and do not infer the content of the delta.
- No game file, original archive, existing link, paused project, `main`, Render configuration, permission, credential, or unrelated file was changed. No deployment was triggered.

**Exact next step:** establish an approved same-runtime transfer of `public/cyber-chess-2/index.html`, then run the checked-in comparator against the verified ZIP and inspect the full diff. Keep the current game unless that evidence demonstrates a specific authorized migration change. Native headset and external streaming checks remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh archive materialization and regression run)

- Re-read the migration backlog and source-audit handoff. Current GitHub compare reports this non-deploying branch **66 commits ahead of main, 0 behind**; no open pull requests were returned. The branch delta remains limited to README, source audit, and archive/comparator test files. Separate Cyber Chess 2 fix, test, and integration branches remain untouched.
- Re-listed the Library and recovered the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only into the cloud container. Ran the fetched branch archive-verifier logic against the actual bytes: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and ZIP CRCs passed.
- Reconstructed the fetched branch comparator and five-case test module in an isolated temporary directory and ran the tests: **5/5 passed** (identical source, appended suffix, changed byte, truncated candidate, invalid UTF-8). Python compilation passed. The fetched source was reconstructed for execution; this was not a full Git checkout.
- Fresh GitHub fetch confirms the current candidate `public/cyber-chess-2/index.html` blob is `755cf5809f83875b8134a5540f64cba476fa3ba3`. The archive primary HTML remains 3,387,783 bytes. The complete candidate bytes are still not available in the archive's container runtime, so the actual byte-level comparison and the exact 144-byte diff remain outstanding. Do not infer the difference or overwrite either version.
- No game source, archive, existing link, paused project, `main`, Render configuration, permission, credential, or unrelated file was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of `public/cyber-chess-2/index.html`, run the checked-in read-only comparator against the verified ZIP, and inspect the complete diff. Preserve the current game unless the diff demonstrates a specific authorized migration change. Native headset and external streaming behavior remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh archive verification and repository inventory)

- Re-read this README migration backlog before work. GitHub compare reports this non-deploying branch **67 commits ahead of main, zero behind**; the merge base is the current main head. A fresh repository-scoped GitHub PR search for `is:open` returned **zero open pull requests**.
- Re-fetched the complete Cyber Chess 2 game file from the migration branch as base64 through the connected GitHub integration. GitHub reports blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; the file remains 3,387,927 bytes according to the prior verified file metadata. The GitHub connector returned the full encoded content, but this runtime still has no supported path to write that response into the container holding the Library archive. A raw-content download attempt failed (the web fetch endpoint did not expose the raw file). Therefore no same-runtime candidate file or actual byte comparator run is claimed.
- A fresh ZIP-filtered recursive Library inventory located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized it read-only. Independently recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`; verified the exact four-member inventory, each member's byte size, CRC-32, SHA-256 and Git blob SHA-1. ZIP integrity test passed. Primary HTML member: 3,387,783 bytes; SHA-256 `351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05`; Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Fresh branch inventory shows separate Cyber Chess 2 controller, focus, dialog, input, playback, TV, Twitch, XR, integration, release and test branches. They remain concurrent workstreams; none was modified, merged or cherry-picked.
- The recorded 144-byte size delta remains unresolved. Do not infer its contents. No game source, archive, existing link, paused project, main branch, Render configuration, permission or credential was changed. No deployment was triggered.

**Exact next step:** obtain an approved connected route that writes the GitHub-returned candidate bytes into the same container as the verified ZIP; then run the checked-in read-only comparator and five-case unit suite against the real files, inspect the full diff, and consider only a narrowly scoped migration justified by that evidence. Keep the current game and all links unchanged until then. Native headset and streaming checks remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh archive verification)

- Recovered the exact Library `Cyber Chess VR Offline.zip` through a completed paginated inventory and materialized it read-only. Archive SHA-256, exact four-member inventory, member sizes, CRCs, SHA-256 values and Git blob identities all passed the checked-in verifier's expectations.
- Rehydrated the checked-in comparator/test logic in an isolated cloud workspace: **5/5 comparator regression tests passed**; Python compilation passed. This was not a full Git checkout or browser/headset test.
- Current candidate `public/cyber-chess-2/index.html` remains blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; archive baseline remains 3,387,783 bytes and candidate 3,387,927 bytes (+144). The actual byte diff is still uninspected because the GitHub connector does not provide a same-runtime materialization route for the candidate. Do not infer the difference.
- The non-deploying branch compares **71 commits ahead, zero behind**; no open pull requests were returned. No game source or links changed; no deployment was triggered. See the [updated cloud handoff](docs/cyber-chess-2-cloud-handoff-2026-12-31.md).

**Next step:** transfer the complete candidate HTML into the ZIP's runtime, run the real comparator and inspect the full diff before considering any source change.
