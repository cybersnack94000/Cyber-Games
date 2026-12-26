# East King 3D

Source is the East King HTML on migration/xiangqi-vr-rings. The web copy limits scene height to the play area width so the East and West pieces fit phone screens. The original remains on the archive branch. Three.js and font notices are included.

No build step. With Chromium on PATH and Python Playwright, run the scripts in tests with Python. east_king.py passed local, solo and custom East plus South seating, four moves and undo at 390 and 1050 pixels via the portal. portal.py, four_player_2d.py and xiangqi_wood.py passed. No browser release blockers. Physical headset controls remain unverified. Next verify the Render portal and /xiangqi-3d/ against these files after deployment.
