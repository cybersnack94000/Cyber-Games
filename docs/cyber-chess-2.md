# Cyber Chess 2 migration · 2026-12-26

The ZIP passed CRC checks for all four files. Only Cyber-Chess-VR-Offline.html was copied to public/cyber-chess-2/index.html. The original backups remain in the archive. Git blob 83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7 matches the source. The existing portal links are intact.

From the repository root, run `node tests/chess.cjs`. Four runs passed script parsing, initial setup, illegal moves, pawn pickup and drop, local turn order, three synchronous bot responses and undo. This exercises the embedded engine with timers stubbed.

Before merging, run `python tests/chess.py` with Playwright and working WebGL Chromium. Python compilation passed but the cloud Chromium executable was missing, so UI interaction remains unverified. Check a static HTTP launch and mobile viewport too. Headset and streaming features remain untested. Add a separate offline launcher link alongside existing links and update README after verification. Recheck the diff against main before publishing.
