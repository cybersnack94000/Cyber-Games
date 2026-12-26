# Xiangqi archive handoff

Preserved the East Gold v2.2 HTML5 ZIP contents in archive/xiangqi-v2.2/east-gold. The palette differs from Carved Wood. The original solo undo behavior is unchanged. In archive/xiangqi-vr, index.html comes from 4-Players-VR-Xiangqi-HTML5.zip and Xiangqi-VR-Offline.html is the separate standalone export. Keep both because the ZIP version includes custom player controls.

Offline Chromium with Python Playwright passed both commands from the repository root.

- `python tests/xiangqi_vr.py` checked all six exports with the built-in board picker, 64 pieces, four local turns, solo plus three bots and full round undo.
- `python tests/xiangqi_wood.py archive/xiangqi-v2.2/east-gold` checked desktop and touch moves, local undo and solo bot replies. This archive test skips solo undo.

No build step. Headset input and immersive rendering remain unverified. Port changes separately from main to avoid publishing this cumulative archive.

## Ring variants

Preserved South Ring, Wider South Ring, King Rings and East King under archive/xiangqi-vr/rings with original filenames and license notices. Each has distinct rendering code for ring width, color or king treatment. The expanded test passed 12 desktop cases including both older exports. The picker bypasses physical pointer input. Next compare Uniform Board and Lift and Place, then test real canvas clicks and touch selection before selecting a release candidate.
