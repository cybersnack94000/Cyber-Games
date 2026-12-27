# Four Player Chess 3D v2.2

Integrated the 7b5fba5 candidate over 571d96e, preserving the existing launchers and Cyber Chess 2 input fixes. The backdrop matches the ZIP byte for byte. The original export remains on the migration branch.

Removed nearest-move snapping after reproducing an unintended pawn move on a tap inside an adjacent empty tile. Direct hits on raised pieces and highlighted squares remain supported.

Static HTML requires no build. Chromium with Playwright passed tests/chess_3d.py for all four seats using mouse clockwise and simulated touch counterclockwise in top view. Each checked an off-target tap, legal move, three replies and exact board restoration. tests/portal.py passed for legacy links and a Cyber Chess 2 mobile move.

The expanded tests/chess_3d.py passed 16 Chromium cases across angled and top views, four seats and two input types. Each verified the exact numbered pawn route, three replies and pixel-identical undo. A click near the raised south king can change selection, so the overlap check requires no move and the clear side also requires identical pixels after deselection.

On December 27 Render still served 4fadfa6 with no event for main 571d96e despite commit auto-deploy being enabled. Next verify deployment sync, then recheck the six-file diff before merging and smoke-test /four-player-3d/ and rainy-cafe.webp after deployment.
