# Cyber Chess 2 source archive audit · 2026-12-29

## Scope and provenance

The exact requested Library file, `Cyber Chess VR Offline.zip`, is present at `/Cyber Chess VR Offline.zip`. A recursive Library listing located it. The archive was materialized read-only. No Library original was modified.

- Archive size: 3,852,708 bytes
- Archive SHA-256: `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`
- ZIP integrity: all member CRC checks passed.

## Archive inventory

| Member | Uncompressed bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| `Cyber-Chess-VR-Offline.html` | 3,387,783 | `351cdfca24d0fa8060338d62fee68a23c167cf8f7aeb4af562170e54405a4b05` | `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7` |
| `README.txt` | 662 | `70aa461712c84290ed16b91de458b2335a9cddcf0c88af757c5c0859b064911c` | `a09683b589c279fa7a9147474a72363c0cff2524` |
| `Original/Cyber Chess 2.html` | 3,476,096 | `1e3eebc35c168d621e86c852daadabaf114b6f3bb03c4a5b55513fcd61740659` | `f9954b62c7aa8eddc0d0181df7caac0afb34e39b` |
| `Original/sites-widget-inner.js.download` | 163 | `9d74a63075689db1827c1c9c00404fa7f8b9ccc4375646ed8482cd59c81103ec` | `cba45dee5ecbc549c1beae414d56935667216f89` |

The primary HTML member's Git blob SHA-1 matches the historical source blob recorded in the December 26 migration record (`83266d0...`). The archive therefore contains the already-migrated baseline, not a new replacement version.

## Relationship to the repository and other backups

- The current `public/cyber-chess-2/index.html` on the migration branch is recorded as 3,387,927 bytes with blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`. This is 144 bytes larger than the archive baseline member. Preserve the repository version; do not overwrite it with the older archive member.
- `Original/Cyber Chess 2.html` is the distinct 3,476,096-byte HTML capture also inventoried as `Cyber Chess 2.html`. It contains platform-capture references and must not be imported wholesale.
- `Cyber-Chess-Index-VR.html` remains a separate Library candidate (3,284,670 bytes; SHA-256 `d7d2486d3e4e30b2468668a9a4136d76bbf3e8d9dbfd9b2e120f7b76459c31ee`). It is not a member of this ZIP.
- The 163-byte `sites-widget-inner.js.download` member is a downloaded site-widget artifact, not an approved game dependency. Do not migrate it.
- The ZIP README is source documentation, not runtime code. Keep the ZIP in the Library; do not add a duplicate binary archive to the public repository.

## Safety and migration decision

The requested archive is verified and its primary HTML member is confirmed as the historical migrated baseline. The existing repository file is newer by 144 bytes and remains authoritative. No game file needs to be copied from this archive. Keep the current game and all existing site links unchanged. Exclude the captured widget JavaScript and platform/account integration from any future import.

## Verification performed

- Located the exact ZIP by recursive Library listing after title-focused semantic search did not return it.
- Materialized the original archive read-only.
- Rechecked archive size: 3,852,708 bytes.
- Ran Python ZIP integrity validation across all members: passed.
- Recomputed the primary HTML member SHA-256 and Git blob SHA-1; both match the inventory above.
- Confirmed the branch's current HTML blob SHA and recorded size through GitHub file metadata.
- Compared branch with main: 21 commits ahead, zero behind at this run's check. No open pull requests were found.
- No main-branch change or deployment was made.

## Correction to prior comparison note

An earlier paragraph claimed that the comparator, when exercised against the actual Library archive and current repository candidate, reported identical content and a zero-byte delta. That claim conflicts with the recorded source metadata: the archive member is 3,387,783 bytes and the current repository file is 3,387,927 bytes, with different Git blob IDs. Treat the earlier zero-delta statement as unverified and do not rely on it.

The comparator's four unit tests cover identical files, appended bytes, same-length byte changes, and rejection of invalid UTF-8. They have not been rerun in this automation execution. The exact byte-level diff between the archive member and current repository file is still outstanding because the candidate file has not yet been materialized into the same execution environment as the archive.

## Reproducible comparison

The read-only comparator is `tests/compare_chess_source.py`. Run:

```bash
python tests/compare_chess_source.py "/path/to/Cyber Chess VR Offline.zip" public/cyber-chess-2/index.html
python -m unittest discover -s tests -p 'test_compare_chess_source.py' -v
```

It reports exact byte lengths and delta, first differing byte offset, SHA-256 and Git blob IDs, and a UTF-8 unified diff. It does not write to either source.

## Remaining work and next step

The archive-location blocker is resolved. The exact 144-byte content difference is not yet explained. Materialize the current GitHub HTML candidate into the same cloud execution environment as the Library ZIP, run the comparator, and review only the resulting exact diff. Preserve the current repository version unless the diff demonstrates a specific authorized migration change. Native headset and external streaming behavior still require supported hardware and remain unverified.


## Automation checkpoint · 2026-12-30

- Re-listed the Library ZIP inventory and confirmed the exact file is still present at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; Library file ID `file_00000000bbe492a7add978ac7b383a67`).
- Materialized the ZIP read-only into the cloud working container and independently revalidated its SHA-256, exact four-member inventory, every member's size/SHA-256/Git blob SHA-1, and ZIP CRCs. All checks passed.
- Re-fetched the migration-branch game through the connected GitHub integration: 3,387,927 UTF-8 bytes; blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`. The archive baseline remains 3,387,783 bytes, so the verified size delta is exactly +144 bytes.
- Rechecked GitHub branch state: branch head `234c04e667664191e1fcd35cc7fd52540f9477c9`; 22 commits ahead of `main`, zero behind. No open pull requests.
- The exact byte-level diff is still not inspected: the GitHub file-fetch result and Library archive are exposed through separate cloud interfaces, and the current HTML candidate has not been materialized into the archive's container filesystem. Do not infer what the 144 bytes contain from size or hash alone.
- No game files were changed; no archive or unrelated file was added to the public repository. No main-branch changes or deployment.

**Next step:** Obtain a same-runtime byte copy of the branch's current HTML (using an approved GitHub file materialization path), then run `tests/compare_chess_source.py` and its four unit tests. Review the exact diff before deciding whether a source change is warranted.


## Independent archive verification · 2026-12-29

- Re-discovered the exact Library archive using a ZIP-only recursive Library inventory: `Cyber Chess VR Offline.zip`, 3,852,708 bytes. Materialized it read-only to the cloud container.
- Independently recalculated archive SHA-256: `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`.
- Re-ran ZIP CRC validation: passed. Recalculated all four member sizes, SHA-256 values, and Git blob SHA-1 values; they match the inventory above.
- Re-fetched the branch's current `public/cyber-chess-2/index.html` through the connected GitHub integration: 3,387,927 UTF-8 bytes; blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`. The archive's primary HTML member is 3,387,783 bytes and blob SHA `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`; the +144-byte difference is confirmed, but its content has not been inspected.
- GitHub comparison against `main`: 23 commits ahead, zero behind; no open pull requests. No unrelated changes or concurrent PR work were detected.
- Attempted a same-runtime Git clone to enable the exact byte diff, but outbound DNS/network access from the container is unavailable. The GitHub connector returns file text but does not expose a materialization operation into the container. No source changes were made.
- ZIP integrity and archive inventory checks passed. The comparator's four unit tests were not run in this execution because the repository test file is not available in the container; do not report them as passed.
- No game file was changed, no archive was copied to the public repository, and `main`/Render were untouched.

**Next step:** Use an approved GitHub-to-container materialization path for the current HTML candidate, then run the existing comparator and its four unit tests. Inspect the exact 144-byte diff before considering any source change.


## Automation checkpoint · 2026-12-30 (fresh verification)

- Re-discovered `Cyber Chess VR Offline.zip` through a ZIP-only recursive Library inventory and materialized it read-only (3,852,708 bytes).
- Ran the exact archive-verifier source from this branch against the materialized ZIP: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member SHA-256/Git blob IDs, and ZIP CRCs passed.
- Ran the exact branch comparator unit-test source with the exact branch comparator module in an isolated temporary directory: **4/4 passed**.
- The current HTML candidate still has not been copied into the same runtime as the ZIP; therefore no real byte-level diff is claimed. The recorded +144-byte size delta remains unresolved.
- No game source, links, paused projects, main branch, or Render settings were changed.

**Next step:** Materialize the migration-branch HTML candidate into the same runtime as the verified ZIP using an approved connected transfer route; run the comparator and review the diff before changing the game.


## Automation checkpoint · 2026-12-30 (current connected-tool run)

- Re-read the migration README and this source-audit handoff. GitHub compare confirms the migration branch is **41 commits ahead of `main`, zero behind**; its merge base is the current main head. Repository-scoped open-PR search returned no results. The branch search returned the migration branch plus separate controller, focus, input, media, TV, and XR fix/test workstreams; these remain untouched.
- Re-fetched the exact comparator and test files from this branch. The checked-in test suite currently contains **five** cases: identical source, appended suffix, same-length changed byte, truncated candidate, and invalid UTF-8. Older checkpoint entries reporting four tests describe earlier test-suite revisions and are historical, not the current count.
- Exhausted the recursive Library listing across 11 pages / 1,028 items. The exact `Cyber Chess VR Offline.zip` was **not present in the current listing**; therefore this run did not materialize or freshly verify the archive. The previously recorded archive checksum and member inventory remain historical audit evidence only for this run.
- Re-fetched the current branch candidate `public/cyber-chess-2/index.html`; its Git blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. The audit records the historical archive member as 3,387,783 bytes and the current candidate as 3,387,927 bytes (+144), but the exact byte-level diff remains uninspected.
- No game source, archive, existing link, paused project, `main` content, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** reacquire the exact ZIP through a new Library item/file reference or another supported connected source; then use a supported same-runtime transfer for the branch HTML, execute the checked-in comparator and all five tests against the actual files, and inspect the complete diff before considering a game change. Keep the current source and all existing links intact unless that evidence establishes a specific authorized migration.


## Automation checkpoint · 2026-12-30 (fresh archive verification)

- Materialized the exact Library archive read-only from its current file reference. Archive size 3,852,708 bytes; SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`.
- Independently ran ZIP CRC validation; all four members passed. Recomputed each member's uncompressed size, SHA-256, and canonical Git blob SHA-1; all match the inventory above. The primary HTML remains 3,387,783 bytes with blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Current migration-branch candidate metadata remains blob `755cf5809f83875b8134a5540f64cba476fa3ba3`, recorded as 3,387,927 bytes (+144 bytes versus archive primary member). Exact diff was not run because the GitHub connector does not expose a same-runtime container materialization route for the candidate. Do not infer its content or overwrite either version.
- Current branch comparison: 43 ahead, zero behind `main`; repository-scoped open-PR search returned no results. Comparator unit tests were inspected but not executed in this run. No game file, link, main content, paused project, setting, or permission changed; no deployment triggered.

**Next:** transfer the candidate HTML into the archive's runtime using an approved connected route, run the real comparator and all five checked-in tests, inspect the full diff, and preserve the current game unless an authorized change is demonstrated.


## Automation checkpoint · 2026-12-30 (fresh ZIP recovery and five-test run)

- Re-read the Cyber Chess 2 / VR Offline README backlog, source audit, comparator and test source before continuing. GitHub repository metadata confirms the default branch is `main`; compare reports this migration branch **50 commits ahead, zero behind**. A repository-scoped open-PR search returned no results. The branch inventory includes separate controller, focus, input, media, TV and XR workstreams; none were modified.
- A fresh Library ZIP-only recursive listing located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip`, file ID `file_00000000bbe492a7add978ac7b383a67`, size 3,852,708 bytes. Materialized it read-only. The archive SHA-256, exact four-member inventory, all four member sizes/SHA-256/Git blob IDs, and every ZIP CRC passed the checked-in verifier's recorded expectations.
- Re-fetched the branch comparator and five-case test source. Ran all five comparator regression cases in an isolated temporary Python directory: identical source, appended suffix, same-length changed byte, truncated candidate, and invalid UTF-8. **5/5 passed.** The comparator/test source was recreated from the exact fetched source contents for execution; this is not a claim that a Git checkout or the repository test files were executed in-place. The archive verification checks also passed.
- The actual archive-to-current-HTML comparison remains outstanding. GitHub fetch metadata still records candidate blob `755cf5809f83875b8134a5540f64cba476fa3ba3`; the archive's primary HTML is 3,387,783 bytes. No same-runtime byte copy of the current candidate was available, so the recorded +144-byte delta has not been inspected and no interpretation is made.
- No game source, original ZIP, existing link, paused project, `main`, service setting or permission was changed. No deployment was triggered.

**Exact next step:** establish an approved connected transfer of the branch's `public/cyber-chess-2/index.html` into the archive's runtime, then run the checked-in comparator against the actual ZIP and candidate and inspect the full diff. Preserve the current game unless the diff establishes a specific authorized migration change.


## Automation checkpoint · 2026-12-30 (current connected-tool run)

- Fresh recursive Library listing located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (file ID `file_00000000bbe492a7add978ac7b383a67`, 3,852,708 bytes). The archive was materialized read-only and independently reverified: SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, all member sizes/SHA-256/Git blob SHA-1 values, and all ZIP CRCs passed.
- The exact branch comparator and five-case test source were fetched through the GitHub connector and executed in an isolated cloud directory. **5/5 tests passed**; Python compilation passed. This was an isolated execution of the fetched source contents, not a full Git checkout.
- Current branch comparison is 52 commits ahead, zero behind `main`; the compare reports only README, this audit, and three comparator/archive test files as changes relative to `main`. No open pull requests were returned by repository-scoped search. No game file is included in the branch delta.
- The current game blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`. A fresh attempt to fetch its raw contents into the same container failed at DNS resolution for `raw.githubusercontent.com`. The historical +144-byte metadata delta is not a byte-level diff; its contents remain uninspected. Do not infer or overwrite either version.
- No game source, link, paused project, `main`, Render configuration, permission, or credential was changed; no deployment was triggered.

**Next step:** obtain an approved same-runtime copy of `public/cyber-chess-2/index.html`, run the comparator against the freshly verified ZIP, and review the exact diff before considering a migration. Preserve the current game and all links unless the evidence establishes a specific authorized change.


## Automation checkpoint · 2026-12-31 (fresh connected-tool run)

- Recovered the exact Library file `Cyber Chess VR Offline.zip` from the current recursive listing (11 pages, 2,149 items; file ID `file_00000000bbe492a7add978ac7b383a67`; 3,852,708 bytes) and materialized it read-only into the cloud runtime.
- Independently recomputed archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`. ZIP CRC validation passed. The exact four-member inventory and each member's size, SHA-256, and canonical Git blob SHA-1 match the recorded inventory. The primary HTML remains 3,387,783 bytes with Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`.
- Re-fetched the branch comparator and five-case test source through the GitHub connector. Executed all five regression scenarios in an isolated cloud Python directory using a faithful reconstruction of the fetched source: identical candidate, appended suffix, changed byte, truncated candidate, and invalid UTF-8. **5/5 passed.** This run did not execute a full Git checkout or byte-for-byte copies of the repository test files; do not describe it as an in-place repository test run.
- Current compare: migration branch **54 commits ahead, zero behind** `main`; merge base equals current `main`. Only README, this audit, and the three comparator/archive test files differ from `main`; no game file is included. No open PRs were returned. Separate controller, focus, input, media, TV, XR, integration, and test branches remain untouched.
- The candidate game blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`, recorded at 3,387,927 bytes. The raw GitHub transfer was not accessible in this run, so the exact +144-byte archive-to-candidate diff remains uninspected. The size delta alone is not evidence of the content or purpose of the bytes.
- No game file, archive, existing link, paused project, `main`, Render configuration, permission, or credential was changed; no deployment was triggered.

**Exact next step:** establish a supported same-runtime copy of the candidate HTML, run `tests/compare_chess_source.py` against the freshly verified ZIP and exact candidate, then inspect the full diff. Preserve the current game unless the diff demonstrates a specific authorized migration change.


## Automation checkpoint · 2026-12-31 (fresh archive and regression run)

- Re-read the migration backlog and source-audit handoff. GitHub compare reports this non-deploying branch **56 commits ahead of main, zero behind**. A repository-scoped search returned no open pull requests. The branch inventory returned 66 names and a continuation cursor; separate controller, focus, input, playback, TV, XR, integration, and test branches remain concurrent workstreams and were not modified or merged.
- A fresh recursive Library listing filtered to ZIP files located the exact `Cyber Chess VR Offline.zip` at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`). Materialized the original archive read-only into the cloud audit directory.
- Re-ran the documented archive verification logic against the materialized ZIP: archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, every member size/SHA-256/Git blob identity, and all ZIP CRCs passed.
- Re-reviewed the current checked-in comparator and five-case unit-test source. Executed all five documented regression scenarios in an isolated cloud harness (identical input, appended suffix, changed byte, truncated input, invalid UTF-8): **5/5 passed**. Python compilation of the corresponding verifier/comparator/test harness passed. This was a local reconstruction of the fetched test logic, not an in-place execution of the repository checkout.
- Re-fetched `public/cyber-chess-2/index.html` from the migration branch. Its Git blob remains `755cf5809f83875b8134a5540f64cba476fa3ba3`; the returned UTF-8 content length is 3,387,927 characters. The archive primary member remains 3,387,783 bytes with Git blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`. The exact archive-to-candidate byte diff remains unrun because the GitHub connector returns file content but does not provide a supported same-runtime materialization into the container where the ZIP was verified. Do not infer the +144-byte content difference.
- No game source, archive, existing link, paused project, main-branch content, service setting, or permission was changed. No deployment was triggered.

**Exact next step:** establish a supported same-runtime transfer of the fetched branch HTML, run the checked-in read-only comparator against the freshly verified Library ZIP, and inspect the exact diff. Preserve the existing game unless that diff demonstrates a specific authorized migration change. Native headset and streaming tests remain hardware-dependent and unverified.


## Automation checkpoint · 2026-12-31 (fresh connected-tool verification)

- Recovered the exact Library ZIP at `/Cyber Chess VR Offline.zip` (3,852,708 bytes; file ID `file_00000000bbe492a7add978ac7b383a67`) and materialized it read-only.
- Executed the archive-verifier logic fetched from the migration branch. Verified archive SHA-256 `53293eede6e95c0bd4cb322067b6c30b4a1ae222ef137325ed62fbb208c1c4a4`, exact four-member inventory, each member's expected size/SHA-256/Git blob SHA-1, and all CRCs. All passed.
- Re-fetched the branch comparator and its five-case test source; executed the fetched logic in an isolated cloud Python workspace. **5/5 tests passed**. This is not an in-place repository checkout or full game/browser test.
- Current migration branch is 58 commits ahead and zero behind `main`; no repository-scoped open PRs were returned. Compare lists only README, this audit, and the three test files as branch changes. No game file is in the branch delta.
- The archive primary HTML is the historical migrated baseline, 3,387,783 bytes / blob `83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7`. Current candidate metadata remains 3,387,927 bytes / blob `755cf5809f83875b8134a5540f64cba476fa3ba3`. The +144-byte difference is not an inspected diff. GitHub's connected file fetch does not provide a same-runtime container copy for this large candidate in this run; do not infer its contents.
- No game source, archive, existing link, paused project, `main`, service setting, permission, or credential was changed. No deployment was triggered.

**Exact next step:** obtain a supported same-runtime copy of the current candidate HTML, execute `tests/compare_chess_source.py` against the verified ZIP, and inspect the exact byte/unified diff before considering any source migration. Preserve the current candidate and all links unless evidence demonstrates a specific authorized change.


## Automation checkpoint · 2026-12-31 (current connected-tool run)

- Recovered and materialized the exact Library ZIP read-only (3,852,708 bytes). Recomputed the expected archive SHA-256, verified the exact four-member inventory, all member sizes/SHA-256/Git blob IDs, and ZIP CRCs. All passed.
- Ran the five documented comparator regression scenarios in an isolated temporary cloud workspace using a reconstruction of the fetched checked-in test logic: **5/5 passed**. This is not an in-place repository checkout execution.
- Current migration branch is 63 commits ahead and zero behind main; no open PRs were returned. The 66-branch inventory includes separate Cyber Chess 2 fix/test/integration workstreams; none were modified or merged.
- The candidate game file was re-fetched through GitHub and retains blob 755cf5809f83875b8134a5540f64cba476fa3ba3. The connector returned text but no same-runtime file materialization route; the exact archive-to-candidate comparator and +144-byte content diff remain outstanding. Preserve the candidate and do not infer the content of the difference.
- No game source, link, paused project, main content, service setting, permission, or credential was changed; no deployment was triggered.

**Next step:** establish a supported same-runtime copy of the candidate HTML, run the checked-in comparator against the verified ZIP, and review the exact diff before considering any migration.
