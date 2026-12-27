# Four Player Chess 3D v2.2

Integrated the 7b5fba5 candidate over 571d96e, preserving the existing launchers and Cyber Chess 2 input fixes. The backdrop matches the ZIP byte for byte. The original export remains on the migration branch.

Removed nearest-move snapping after reproducing an unintended pawn move on a tap inside an adjacent empty tile. Direct hits on raised pieces and highlighted squares remain supported.

Static HTML requires no build. Chromium with Playwright passed tests/chess_3d.py for all four seats using mouse clockwise and simulated touch counterclockwise in top view. Each checked an off-target tap, legal move, three replies and exact board restoration. tests/portal.py passed for legacy links and a Cyber Chess 2 mobile move.

Render still serves 4fadfa6 without an event for 571d96e. Verify deployment sync and test angled view picking before merging. After deployment check /four-player-3d/ and rainy-cafe.webp.
