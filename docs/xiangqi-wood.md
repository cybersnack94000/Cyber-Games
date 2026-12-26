# Four Player Xiangqi v2.2 · December 26, 2026

The migration/xiangqi-v2-2 branch preserves the classic, wood and carved wood exports. The portal uses the carved wood game with five soldiers per side. Its solo snapshot now survives all three bot moves. Local takeback still reverses one move.

Run python tests/xiangqi_wood.py with Playwright and Chromium. A directory argument selects an unmodified archive and skips the solo undo assertion. All three originals passed opening rounds with mouse and simulated touch. The original carved wood edition replayed the last bot move on takeback. The corrected copy passed solo and local undo on both devices. External online play remains unverified.

Next compare the East Gold and VR Xiangqi exports with the archived games before migrating them.
