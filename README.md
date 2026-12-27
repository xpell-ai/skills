# Xpell Skills

Use the owning repository's AGENTS.md and public package APIs to choose the smallest set of skills for the task. Start with the [Xpell foundation](xpell-contract/SKILL.md) for Xpell engineering. Select a workflow below, check the installed SDK version and peer graph, and reuse an existing capability or example before creating a new module.

## Choose a workflow

| Task | Skills and first check |
| --- | --- |
| Build a standalone app or Viewer | [xpell-app](xpell-app/SKILL.md), [xpell-node](xpell-node/SKILL.md), [xpell-ui](xpell-ui/SKILL.md), [xpell-xvm](xpell-xvm/SKILL.md). Run the [2.2.0 Viewer example](examples/npm-2.2.0/README.md#native-xnode-and-viewer). |
| Create or adapt an XVM starter | [xpell-app-starter](xpell-app-starter/SKILL.md) and [xpell-vibe](xpell-vibe/SKILL.md). Resolve the shipped system-app root and exact starter ID. Add [xdashboard](xdashboard/SKILL.md) for Dashboard components. |
| Add a server, browser, or shared module | [xpell-module](xpell-module/SKILL.md) with [xpell-core](xpell-core/SKILL.md), [xpell-node](xpell-node/SKILL.md), or [xpell-ui](xpell-ui/SKILL.md) as applicable. Verify module registration and dispatch through `_x.execute`. |
| Define a screen, navigation, or a flow | [xpell-ui](xpell-ui/SKILL.md), [xpell-xvm](xpell-xvm/SKILL.md) and [xflow-manager](xflow-manager/SKILL.md) for a server-backed flow. Declare JSON handlers and test the rendered behavior. |
| Configure persistence or normalize external input | [xpell-xdb](xpell-xdb/SKILL.md) for storage ownership, [xpell-xvm](xpell-xvm/SKILL.md) for app artifacts, [xpell-connector](xpell-connector/SKILL.md) for consumers of the connector ingestion envelope. |
| Build a new Agent or work on a Channel | [xagent](xagent/SKILL.md). Run the [published mock Agent path](examples/npm-2.2.0/README.md#mock-agent-and-optional-plugin) and check the chosen Channel's adapter exports. |
| Add an Agent plugin or chat surface | [xagent-plugin](xagent-plugin/SKILL.md) for Starter-local or packaged ADK composition. Use [xchat](xchat/SKILL.md) for the optional chat host and browser adapter. |
| Build a browser 3D scene | [xpell-3d](xpell-3d/SKILL.md). Verify actual package exports and exercise a browser render. |
| Work on an existing Vibe Starter profile | [vibe-client](vibe-client/SKILL.md) and [vibe-server](vibe-server/SKILL.md) where the owning repository uses those contracts. Check the actual Viewer, ServerXVM and XVibe versions. |
| Prepare a release or work on Router | [xpell-deploy](xpell-deploy/SKILL.md), the owning release runbook, and [xai-router](xai-router/SKILL.md) when the task concerns Router. |
| Execute a shared collaboration task | [aime-collaboration](aime-collaboration/SKILL.md). Use the authorized Issue, current authority and owning instructions. |

## Native Xpell workflow

1. Verify the repository boundary, task instructions, package exports, versions and peer identity. Locate the existing module, UI pack, starter, transport or store before generating code.
2. Prefer XNode/XWebServer, native Wormholes, XModule command dispatch, data-only XUI/XVM and the owning persistence API. Keep transport-derived identity and authorization in trusted server context.
3. If an existing HTTP host needs its own listener, record the integration requirement and reuse the native gateway in the [documented exception](xpell-node/SKILL.md). Check ordinary and denied operations, readiness and shutdown.
4. Qualify with a disposable mock or existing fixture. Preserve production authorization, genuine provider ceilings and financial integrity. Keep artificial QA limits, cutoff dates, and mock inputs in fixtures or explicitly isolated test profiles.
5. Record the exact SDK versions, checks, results and remaining gaps. A skill listing, explicit file read, and successful runtime test are distinct observations.

## Discovery and compatibility

Use the folder name as the canonical skill ID. Skills live under a [supported Codex skill root](https://learn.chatgpt.com/docs/build-skills). Install the full selected directory from a reviewed revision and retain sibling access where the workflow depends on it. Avoid duplicate copies. Check the actual loader/picker, then record which file the executor opened. Preserve dirty working copies until a reviewed migration accounts for their differences.

Folders and runtime command IDs remain stable. Update Issue or AGENTS references that used an old display title to the corresponding folder ID. Use `xflow-manager` in place of the old metadata ID `xpell-flow-manager`, `xpell-vibe` in place of `xpell-xvibe`, and `xpell-xvm` when `server-xvm` was used as a skill reference. The runtime module retains `server-xvm`. For an old `wormholes` skill reference use `xpell-node` and, for a browser client, `xpell-ui`. For former local skill-path references, use the actual discovery location and canonical IDs.

Former frontmatter `requires` entries are navigation links in the skill body. Read the relevant links explicitly when needed. Path-based settings continue to refer to the same files. Update name-based selectors after checking the actual loader, and preserve intended enabled/disabled state. The Vibe Starter skills remain pinned to their project scope.
