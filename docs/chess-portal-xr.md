# Chess portal integration

Combined Four Player launchers and gestures (72c437d) with the eight Cyber Chess 2 changes from 417e60f. Both original branches remain intact.

Cloud checks passed on the static site. Run from the repository root with Chromium on PATH and Python Playwright installed.

- python tests/portal.py checks six unique local links and their HTTP page titles, four legacy URLs and a mobile Cyber Chess 2 pawn move.
- python tests/vr_session.py and python tests/cyber_xr.py exercise simulated XR sessions.
- python tests/cyber_tv.py checks camera stability with external playback isolated.
- Run each tests/cyber_*.cjs file with Node for controls, seats and triggers.

Before merging, verify headset gestures and tracking recovery on hardware, check real TV playback and reconcile Render's observed 4fadfa6 with main at 571d96e. Recheck branch differences and rerun tests against current main. No deployment requested by this checkpoint.

## Mobile solo regression

On b7ddbaa the extended portal test passed in touch-emulated Chromium. After a local move, switching to solo with South starting cleared history. Three real timed bot replies returned control to South. One takeback emptied history and disabled undo, then the same pawn could move again and receive three more replies. The Node multiplayer and piece suites also passed (56 setups and 108 cases). Only tests and this note changed. Next verify the pending headset and media checks above.

## Offline mixed-player regression

From 3cb3753, python tests/chess.py passed six new games in one offline Chromium session loaded from disk. Both mixed modes passed clockwise and counterclockwise, alongside local and solo. The test checks move history by seat, the next human turn and full takeback with undo disabled. Node tests/chess.cjs, tests/cyber_multiplayer.cjs and tests/cyber_pieces.cjs passed. No game files changed. Headset and live TV checks remain pending before release.

## Focus loss during VR play

Reproduced queued mouse movement surviving window blur before the next XR frame on 4c494bd. Window blur and document hiding now discard pending look, movement, jump and pickup input. The new cyber_controls.cjs test failed before the fix and passed afterward, including fresh input after return. All seven chess Node suites and python tests/cyber_xr.py passed in the cloud. Next check switching windows between mouse movement and headset rendering on hardware. Live TV and Render checks above remain pending.

## Interrupted trigger recovery

On 4bcc579, a destination tap could commit after window blur even when the XR session stayed visible. Clear the session's pending trigger on focus loss and discard the callback on exit. The new tests/cyber_xr.py case failed before the fix and passed afterward in both simulated sessions, including a lost release, a fresh drag and table undo. All seven chess Node suites passed. Next verify controller recovery during real headset window switches and confirm live TV playback before release.

## Reconnecting after VR exit

A simulated late visibility event from a closed session canceled a pawn drag in the next session on 79b51a7. Session end now removes all four XR input listeners. The Chromium regression failed before the fix and passed twice afterward, including a late undo attempt. All seven Node suites passed. Next test exit and reentry on a headset while dragging, then verify live TV playback and Render synchronization before release.

## VR launch failure and retry

On 468d36e a delayed browser support check erased the launch failure after both reference spaces failed. Ignore stale support results and clear the message on retry. The new simulated failure in tests/cyber_xr.py failed before the fix and passed twice afterward with successful reentry. Seven Node suites passed. Next verify retry on physical hardware and complete the live TV and Render checks above.

## Twitch picker dismissal

On 20d86d0, a simulated tab stream arriving after closing the controls remained active. Invalidate pending requests on close and stop late tracks before attaching the preview. Existing active previews are preserved. The new Chromium regression failed before the fix and passed via button and dialog closure using canvas streams. Two TV source and camera cycles, board camera pause/resume, simulated XR and seven Node suites passed. Next verify with a real browser tab and headset. External playback was isolated.

## Rapid Twitch control reopening

On eee02d7 reopening before the queued close event allowed an old picker result to attach. Both entry points now invalidate pending shares on reopen. The Chromium test failed before the fix and passed afterward with synthetic canvas streams, including fresh playback, reopening during playback and explicit stop. Both camera cycles, simulated XR and seven Node suites passed. Next verify the browser picker and playback on hardware. No live sharing or external media used.

## Local TV shutdown

Clearing local playback now replaces the last video frame in the VR texture with standby. The Chromium test generates a silent red WebM and waits for a presented frame before checking shutdown. It reproduced the stale frame without the reset and passed three times with it. Seven Node suites and the TV camera tests passed. Next verify TV shutdown on a headset and real tab playback before release.

## Local playlist in VR

Two simulated XR runs passed with silent red and blue WebMs generated in Chromium. The test samples the canvas at texture upload after switching tracks, simulates the last track ending with repeat enabled, and checks URL release on switch, repeat and shutdown. Both TV camera cycles and seven Node suites passed. No game changes. Next verify switching, natural repeat and shutdown on a physical headset, plus real tab playback before release.

## Delayed playback warnings

A rejected play promise could show a stale Press Play prompt after a successful replay on the same video element. Each attempt now checks its unique blob URL. The deferred-promise regression failed before the fix and passed twice afterward in cloud V8 with mocked media and module loading. The terminal was unavailable. Next run node tests/cyber_playlist.cjs, the other Node suites and Chromium TV/XR tests, then verify headset and tab playback before release.

## Natural playlist completion

Replaced the synthetic ended event with Chromium playback through the end of each silent WebM. Two simulated XR runs verified repeat, automatic advance, stopping with repeat disabled and URL cleanup. All eight Node suites including the delayed warning check and both Chromium camera cycles passed on the 257bfa1 game. Next check playback and shutdown on a physical headset and real tab sharing before release.

## Local video error recovery

Chromium rejected a malformed WebM appended after the playlist ended. The test checks the error message, standby pixel, closed VR dialog, release of blob URLs and recovery by selecting a valid track. Two simulated XR runs and all eight Node suites passed. No game change needed. Next verify physical headset playback and real tab sharing before release.

## Offline YouTube fallback

Clearing the input left the previous external video link visible. Editing now hides the link and removes its destination. The new offline Chromium test failed before the fix and passed two link cycles without network requests afterward. All eight Node suites, simulated XR and both TV camera cycles passed. Next verify headset and real tab playback before release.

## Unsupported tab capture

Chromium exposed getDisplayMedia but returned NotSupportedError. The game now reports unavailable sharing instead of suggesting a source retry. Verified the native rejection and mock unsupported, cancellation and read errors. Both TV cycles and eight Node suites passed. XR missed a local frame during concurrent testing and passed twice in isolation. Next investigate the short video fixture under load and verify successful tab capture and headset playback on supported hardware.

## XR fixture timing

Delaying the presentation callback 550 ms reproduced the missing red frame with the second track already selected. The test now pauses on loadeddata and checks the decoded source before sampling the TV texture. The delayed probe, isolated XR run, three XR runs alongside the TV suite, both camera cycles and eight Node suites passed. Game unchanged. Next verify successful tab capture and headset playback on supported hardware.

## Shared TV shutdown in VR

A synthetic green canvas stream and red local WebM reached separate texture uploads. Simulating external capture termination detached the preview and restored standby without disturbing local playback. Removing the standby upload in a temporary copy failed the new check. Two simulated XR runs and eight Node suites passed on the unchanged game. Next verify native tab capture and headset playback on supported hardware.

## Offline carpet synchronization

The piece suite records table and carpet draw calls for the starting position, pickup, drop, capture, promotion and undo across four seats. All 108 cases passed twice in cloud V8 with module adapters and simulated WebGL. Reversing the carpet Z axis or omitting the carpet pieces failed as expected. No game or separate VR Room changes. Next run node tests/cyber_pieces.cjs when the terminal returns and verify rendering on hardware. Main has five newer ChinaTown commits to preserve.

## Offline stereo WebGL regression

All Node suites passed, including 108 piece cases. Two Chromium runs of python tests/cyber_xr.py passed with synthetic XR poses and TVs hidden and visible. Each eye now checks all 64 table and carpet mesh pairs, scales and offsets after a pawn drop and undo. A temporary 1 cm floor offset correctly failed. These checks inspect draw state, not final pixels. Next verify alignment and native tab sharing on a physical headset before release. Preserve the ChinaTown changes on main.

## Cyber Chess 2 destination taps

A two-pixel release across a grid line moved the selected pawn in the old pointer handler. Destination taps now require the same starting and ending cell. Piece drags remain independent. The new Node regression failed before the fix. All Node suites, Chromium portal checks (including the boundary case, touch and solo undo), and offline TV passed after it. Simulated XR missed a local video frame once and passed twice on retry. Next investigate media timing and verify headset rendering and native tab sharing before merging. Preserve main's unrelated ChinaTown work.

## Diagnose intermittent XR video frames

Run python tests/cyber_xr.py with FFmpeg (lavfi and libvpx) on PATH. The test generates silent four-frame clips in memory and checks decoded colors independently of the uploaded TV texture. Three Chromium runs and all Node suites passed. A wrong source color failed the decode check and suppressing the texture upload failed the local frame check. The previous intermittent failure's cause remains unconfirmed. If it recurs, use the failing stage to isolate it. Physical headset and native sharing verification remain open. No game files changed.

## Tab closed during selection

Cyber Chess 2 now rejects a browser video track that has already ended when the picker resolves. It releases the stream before attaching a preview and leaves sharing ready to retry. The Chromium regression in tests/cyber_tv.py failed before the fix and passed afterward. All Node suites, simulated XR and the offline TV fallback passed. Next verify closing a selected tab and retrying with the native picker, then confirm playback on a physical headset. Keep unrelated main changes intact.

## Temporary tab capture interruptions

Cyber Chess 2 clears the shared VR texture when the video track is muted or unavailable. It keeps the stream attached and resets the timestamp so the preview can resume. A simulated mute retained the last frame before the fix. Two Chromium XR runs passed afterward, including recovery and uninterrupted local playback. All Node suites, TV controls and offline fallback passed. Cloud Chromium returned NotSupportedError for the native picker. Next verify interruption and recovery with a native tab share and physical headset before release.

## Escape during a piece drag

Escape now clears the active pointer with the pickup even when keyboard focus moves to a menu button. Before the fix, continued pointer motion rotated the room and releasing after a focus change committed a cancelled move. Both regressions failed first and passed after the fix. All Node suites, Chromium portal gameplay and simulated XR passed. Next verify the outstanding native tab sharing and physical headset cases before release. Preserve main's separate archive work.

## Offline keyboard handoff

Selecting a piece with a pointer in Board View now moves the keyboard cursor to that piece. Before the fix, clicking a South pawn away from the king and pressing ArrowUp then Enter produced no move. Chromium offline now passes with Enter and Space on different files, undo, and six local and solo turn sequences. All Node suites and simulated XR passed. Next verify native sharing and headset behavior before release. Preserve main's independent archive work.

## Keyboard navigation after a drag

Board View now follows an accepted mouse or touch drop to its landing square. Rejected drops preserve keyboard focus. Before the fix, Node detected missing focus and offline Chromium reported an empty square after moving a pawn. Both regressions now pass, including arrow navigation back to the origin and destination. All Node suites, six offline turn sequences and simulated XR passed. Next verify headset behavior and native tab sharing before release. Preserve main's separate archive changes.

## Keyboard access to help and TV links

The game now leaves dialog, link and summary keystrokes to the browser while preserving Escape cancellation during a drag. Offline Chromium failed to open help or activate the fallback link before the fix. Both checks now pass without network access, along with all Node suites and portal gameplay. Simulated XR read a transparent pixel from the decoded fixture before texture upload, then passed twice unchanged. Next investigate frame availability at loadeddata in tests/cyber_xr.py. Native tab sharing and physical headset checks remain open.

## XR fixture frame timing

The video probe retries transparent draws within the original five-second limit and checks the source on each attempt. Game code and TV texture assertions are unchanged. All Node suites and two simulated XR runs passed. Temporary fault injection confirmed recovery after an empty first draw, rejection of blue in place of red and timeout on persistent empty draws. Next verify native tab sharing and physical headset controls before release, preserving the separate archive changes on main.
