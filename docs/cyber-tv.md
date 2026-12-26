# Cyber Chess 2 TV visibility

Based on ea8fec7. Hide both TVs suppresses desktop screens and TV draw calls without changing camera position or removing players. Audio can continue. Show both TVs restores display in room view. Explicit TV View also reveals the screens. Original ZIP unchanged.

No build step. Python tests/cyber_tv.py passed two source changes and hide/show cycles in Chromium with intercepted player requests. Node tests/chess.cjs and tests/cyber_controls.cjs and Python tests/cyber_jump.py and tests/portal.py passed. Live streaming and physical headset rendering remain unverified.

Render still serves a639197 with no event for 4fadfa6. Verify deployment recovery and check TV visibility in a headset before releasing the VR changes.
