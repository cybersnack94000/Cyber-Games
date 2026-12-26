# Four Player Chess VR HTML5 · December 26, 2026

The standalone index.html from 4-Players-VR-Chess-HTML5.zip matches Git blob 37c2be62043be656995fa204e51de89da29dbdc2. It stays outside the Render publish directory. Both this ZIP and four-player-chess-3d-v2.2-html5.zip passed CRC checks. They contain distinct launchers with identical café artwork.

Run python tests/four_player_vr.py from the repository root with Playwright and Chromium on PATH. Offline Chromium passed all four combinations of mouse or simulated touch with local or solo play. Tested top view, 64 pieces, one clockwise round from South, three bot responses in solo and restoration of the starting board. The existing chess.cjs and xiangqi.cjs suites passed too. Hardware WebXR and remote multiplayer remain unverified.

Next import 3D v2.2 separately with rainy-cafe.webp and test its canvas controls. Preserve the older launchers and the live portal.
