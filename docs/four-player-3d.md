# Four Player Chess 3D v2.2 · December 26, 2026

The original index.html and rainy-cafe.webp match the ZIP. Keep them together. The sibling play.html is the corrected copy. It records undo before human moves so bot replies cannot overwrite the snapshot. The canvas uses the content area and stays out of layout flow to prevent repeated resizing on narrow screens.

Run python tests/four_player_3d.py with Playwright and Chromium on PATH. Desktop mouse and simulated 390 px touch passed offline with a North pawn move, three bot replies, takeback and identical canvas pixels after undo. The original reproduced bot replay and mobile width growth. Existing chess.cjs and xiangqi.cjs passed.

No public files changed. Next check the remaining 2D and Xiangqi exports for distinct launchers and test them independently. Keep the paused game excluded.
