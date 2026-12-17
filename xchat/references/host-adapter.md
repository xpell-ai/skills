# Host adapter and appearance

## Map the host boundary

| Field | Responsibility |
| --- | --- |
| `list()`, `create()` | Return accessible conversations with stable IDs. List newest first. |
| `history(id, before?)` | Return chronological messages and an opaque `older` cursor when additional history exists. Keep message IDs stable and unique per conversation. |
| `send(turn, signal, progress?)` | Commit and return a user/assistant pair. Send the full provisional assistant text in each progress callback. Use `turn.id` to reconcile ambiguous outcomes and deduplicate retries. Honor abort, and reject on cancellation or a failed commit. |
| `suggestions?(conversation)` | Return Quick Actions with `label`, `text`, and mode `insert` or `send`. Send mode follows the normal send path. |
| `decide?(conversation, id, decision)` | Resolve the approval reference on the host, authorize again, and apply `approve` or `decline` only after checking the current state. |

The host owns identity, authorization, model calls, history and retention. Map
trusted evidence into source blocks containing a title and detail. Render
attachments, status and approval through typed blocks. Treat message text as
data. XChat renders literal text and a limited bold Markdown subset.

`attachments: true` exposes the local file, mobile camera and audio controls.
Users can select, paste or drop files, preview and remove them, then send.
The host receives `File` objects only with the submitted turn and owns admission
and storage. Recording uses browser permission and MediaRecorder capabilities.
Optional `transcribe(audio: Blob)` and `synthesize(text: string)` are adapter
hooks with fixture doubles. The panel does not invoke live speech services or
ship a transcription/playback service. Test physical microphones, native
camera and OS pickers separately from browser emulation.

## Configure and test appearance

`mountChat(container, host, options)` returns a cleanup function. Use one panel
per page. Host mode is the embedded default and follows inherited XUI tokens
such as `--x-bg`, `--x-text` and `--x-accent`. A saved theme preference takes
precedence over `defaultTheme`. System follows the OS. Light and Dark use
neutral palettes. Override `name`, `mark` and `subtitle` for branding and
`colors` for panel-local overrides. The color keys are `background`,
`sidebar`, `border`, `text`, `muted`, `bubble`, `accent` and `on-accent`.

Exercise narrow and desktop layouts, the mobile drawer, mixed RTL/LTR content,
keyboard focus, Enter and Shift+Enter, and composition-safe input. Verify
theme persistence, live host token changes and overrides. Check paging,
copy feedback, draft recovery, explicit send, errors, stop, and safe rendering.
The standalone demo uses a synthetic adapter with ephemeral conversations and
simulated errors, streaming and approvals. Product integrations and live
speech require separate qualification.
