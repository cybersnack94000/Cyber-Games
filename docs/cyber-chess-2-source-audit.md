# Cyber Chess 2 source candidate audit · 2026-12-29

## Scope and provenance

The accessible ChatGPT Library was searched by the exact requested filename, `Cyber Chess VR Offline.zip`, using title-only matching. No ZIP with that title was returned. The search did return two distinct HTML files; their original Library copies were materialized read-only for inspection. No source file was changed or copied into the repository.

| Library file | Size | SHA-256 | HTML title |
|---|---:|---|---|
| `Cyber-Chess-Index-VR.html` | 3,284,670 bytes | `d7d2486d3e4e30b2468668a9a4136d76bbf3e8d9dbfd9b2e120f7b76459c31ee` | Cyber Chess |
| `Cyber Chess 2.html` | 3,476,096 bytes | `1e3eebc35c168d621e86c852daadabaf114b6f3bb03c4a5b55513fcd61740659` | Cyber Chess 2 |

Both files decode as strict UTF-8. Neither contains external JavaScript or stylesheet file references; each has a large inline script and embedded data-URI assets. They are not interchangeable backups.

## Relevant findings

- `Cyber Chess 2.html` is the title-matched candidate for the Cyber Chess 2 / VR Offline backlog. It contains WebXR / `navigator.xr` references, YouTube and Twitch integration, A.i. bot text, move history, takeback controls and offline-related text.
- `Cyber-Chess-Index-VR.html` is titled Cyber Chess and contains a similar but distinct inline implementation, including VR, YouTube/Twitch, bots, move history and takeback.
- The Cyber Chess 2 capture also contains ChatGPT-hosted integration references, including `oai-toolbar.bracedgrove8.chatgpt.site`, and a `chatgpt.com` URL. Those are platform capture artifacts, not approved game dependencies. Do not import them or their associated account/toolbar configuration.
- Both captures reference YouTube and Twitch player domains. Their playback requires external services and is not evidence of offline streaming capability.
- The repository's migrated offline baseline remains `public/cyber-chess-2/index.html`; the existing migration record says its embedded game matched the original ZIP member by Git blob and documents Node, Chromium/WebGL, offline mouse, bot, undo and portal tests.

## Decision

Do not replace or append either Library HTML file to the public game yet. The exact requested ZIP was not found, and the HTML captures require a full structural diff against the migrated baseline plus review of all embedded data and platform-specific artifacts before any selective code migration. Preserve both Library originals and the current repository baseline.

## Tests and verification performed

- Exact-name Library search: no `Cyber Chess VR Offline.zip` result.
- Materialized both HTML candidates read-only and verified their byte lengths and SHA-256 hashes above.
- Strict UTF-8 decoding passed for both.
- HTML inventory: one inline script in the Cyber Chess capture and two in Cyber Chess 2; no external script or stylesheet references; embedded data-URI assets present.
- Feature and URL inventory performed without executing either capture.

## Blocker and next step

**Blocker:** the exact ZIP is unavailable in the accessible Library; the available Cyber Chess 2 HTML is a platform-captured document with ChatGPT toolbar integration and has not been proven to be the clean offline source.

**Next step:** obtain the exact ZIP or perform a line-/script-level diff of `Cyber Chess 2.html` against `public/cyber-chess-2/index.html`, excluding ChatGPT toolbar/account artifacts, then port only independently verified game changes and rerun the documented regression suite. Keep all changes off `main` until complete and tested.
