# Cyber Chess 2 migration · 2026-12-26

The ZIP passed CRC checks for all four files. Only Cyber-Chess-VR-Offline.html was copied to public/cyber-chess-2/index.html. The original backups remain in the archive. Git blob 83266d0ebcc77a0c19869b8ed1d7fe985c8d04f7 matches the source. The existing portal links are intact.

From the repository root, run `node tests/chess.cjs`. Four runs passed script parsing, initial setup, illegal moves, pawn pickup and drop, local turn order, three synchronous bot responses and undo. This exercises the embedded engine with timers stubbed.

Chromium 143 with WebGL passed both Playwright tests on December 26. Run `python tests/chess.py` for offline mouse play, solo bot replies and undo. Run `python tests/portal.py` for HTTP navigation, legacy links and a touchscreen move at 390 × 844. Use a working chromium on PATH. The cloud test used @sparticuz/chromium 143.0.4 in temporary storage.

Headset and streaming features remain unverified. Next, verify the deployed portal and compare the next Cyber Chess HTML export against this version before importing additional files.
