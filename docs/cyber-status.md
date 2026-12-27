# Cyber Chess 2 board status

Based on b943ad3. Undo left the cursor description reporting a South Pawn on an empty square. The status now reads the board on each update. The original archive and existing links are unchanged.

Offline Chromium reproduced the stale description before the fix. Afterward, python tests/cyber_status.py passed a mouse move, undo and keyboard replay. Node chess, pointer, trigger, controls, pieces and multiplayer suites passed. No build step.

Render still reports a639197 while main is at 4fadfa6. Check deployment sync and verify inherited VR controls on a headset before releasing the combined branch.
