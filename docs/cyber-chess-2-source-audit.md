# Cyber Chess 2 source archive audit · 2026-12-29

## Scope and provenance

The exact requested Library file, `Cyber Chess VR Offline.zip`, **is present** at `/Cyber Chess VR Offline.zip`. The earlier title-only semantic search missed it; a recursive Library inventory located it. The archive was materialized read-only. No Library original was modified.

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

The `Cyber-Chess-VR-Offline.html` member's Git blob SHA-1 exactly matches the original source blob recorded in the December 26 migration record (`83266d0...`). This establishes that the archive contains the already-migrated baseline source; it is not a newly discovered replacement version.

## Relationship to the repository and other backups

- The current `public/cyber-chess-2/index.html` on both `main` and the migration documentation branch is 3,387,927 bytes with blob SHA `755cf5809f83875b8134a5540f64cba476fa3ba3`. It is 144 bytes larger than the ZIP's original baseline member. Preserve this current repository version; do not overwrite it with the older archive member.
- `Original/Cyber Chess 2.html` is the distinct 3,476,096-byte HTML capture previously inventoried as `Cyber Chess 2.html`. It contains platform-capture references and must not be imported wholesale.
- `Cyber-Chess-Index-VR.html` remains a separate Library candidate (3,284,670 bytes; SHA-256 `d7d2486d3e4e30b2468668a9a4136d76bbf3e8d9dbfd9b2e120f7b76459c31ee`). It is not a member of this ZIP.
- The 163-byte `sites-widget-inner.js.download` member is a downloaded site-widget artifact, not an approved game dependency. Do not migrate it.
- The ZIP README is source documentation, not runtime code. The ZIP itself should remain in the Library; do not add a duplicate binary archive to the public repository.

## Safety and migration decision

The requested archive is verified and its primary HTML member is confirmed as the historical migrated baseline. The existing repository file is newer by 144 bytes and remains authoritative. No game file needs to be copied from this archive. Keep the current game and all existing site links unchanged. Exclude the captured widget JavaScript and platform/account integration from any future import.

## Verification performed

- Located the exact ZIP by recursive Library listing after the earlier semantic title search missed it.
- Materialized the original archive read-only.
- Verified archive byte size and SHA-256.
- Ran ZIP CRC validation across every member: passed.
- Computed SHA-256 and canonical Git blob SHA-1 for all four members.
- Confirmed the primary HTML member matches the historical source blob documented for the original migration.
- Confirmed the current repository game file is a distinct, 144-byte-larger version on both `main` and the migration branch.
- Applied the existing `tests/chess.cjs` regression logic to the archived baseline member: local play and solo-vs-three-bots scenarios passed, including invalid moves, pawn lift/drop, bot turn progression and takeback state restoration.
- HTML parser inventory passed: one inline script and no external script dependency.
- Attempted the existing Playwright/Chromium mouse-flow test against the extracted archive member; the cloud browser environment blocked navigation with `ERR_BLOCKED_BY_ADMINISTRATOR`, so browser interaction was not validated in this run.
- Checked open PRs: none. The documentation branch was eight commits ahead of `main` and zero behind at the 2026-12-29 run check; no open pull request was found. No main-branch change or deployment was made.

## Reproducible 144-byte comparison

Added \`tests/compare_chess_source.py\`, a read-only comparator that reads the archived \`Cyber-Chess-VR-Offline.html\` member and a candidate HTML file. It reports exact byte lengths and delta, first differing byte offset, SHA-256 and Git blob IDs, and a UTF-8 unified diff. It never writes to either source. Run it with \`python tests/compare_chess_source.py "/path/to/Cyber Chess VR Offline.zip" public/cyber-chess-2/index.html\`. Four unit tests cover identical files, appended bytes, same-length byte changes, and rejection of invalid UTF-8. The comparator was also exercised against a temporary exact extraction of the actual Library archive member; it reported identical content, zero-byte delta, and the expected baseline Git blob \`83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7\`.

## Remaining work and next step

The archive-location blocker is resolved. The source comparison task remains: compare the 144-byte delta between the verified ZIP baseline and the current repository file, then review the separate HTML capture only if it contains independently useful game changes. Preserve the current repository version and run the documented Node, Chromium/WebGL, offline mouse, bot, undo, and portal tests for any code change. Native headset and external streaming behavior still require supported hardware and remain unverified.
