# Cyber Chess 2 VR trigger

Based on d07ce22. A destination tap previously committed the press square even when released on a different square. Drifting now cancels that tap and retains the selection. Holding a piece still drops it at release. Input is ignored during a blurred XR session.

Both defects reproduced in tests/cyber_trigger.cjs. Both simulated hands passed twice after the fix, including disconnect and focus recovery. Node tests chess.cjs, cyber_controls.cjs, cyber_multiplayer.cjs and cyber_pieces.cjs passed. Chromium passed tests/cyber_jump.py. No build step.

Check tap drift, drag and overlay recovery on Valve Index. Render still shows a639197 while main is at 4fadfa6. Verify deployment sync and review the combined branch before release.
