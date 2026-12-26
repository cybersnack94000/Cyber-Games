# Cyber Chess 2 keyboard jump

Reset View, hide the menu and press Space. The original ZIP reopened the menu because its button retained focus. The web copy now returns focus to the canvas on close without scrolling. The ZIP and archived editions remain unchanged.

No build step. With Chromium and Python Playwright, python tests/cyber_jump.py reproduced the bug and passed twice after the fix. It observes jump height in a test-only copy, verifies landing and checks deliberate keyboard activation of the menu. Peak was about three feet. node tests/chess.cjs, python tests/chess.py and python tests/portal.py passed, covering local and solo play, undo, legacy links and mobile input.

Based directly on 4fadfa6. Render still serves a639197 and recorded no deployment event for East King. Check the Render GitHub integration, verify the pending deployment and recheck main before merging. Then repeat the keyboard sequence on the live launcher.
