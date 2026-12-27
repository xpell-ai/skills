---
name: xpell-app
description: >
  Create or review a standalone Xpell application with an XNode server,
  XMV Viewer client, reusable plugins, and a runnable Wormholes v2 bootstrap.
metadata:
  version: "1.2.0"
  source_updated: "2026-11-30"
---

# Purpose

Related skills: [xpell-contract](../xpell-contract/SKILL.md), [xpell-core](../xpell-core/SKILL.md), [xpell-node](../xpell-node/SKILL.md), [xpell-ui](../xpell-ui/SKILL.md), [xpell-xvm](../xpell-xvm/SKILL.md).

`xpell-app` is an umbrella / scaffolding skill.

It does NOT define runtime rules. It composes existing Xpell runtime
layers into a complete working application.

Start with the owning AGENTS.md and the [workflow catalog](../README.md). For a package-first baseline, run the [native Viewer quickstart](../examples/npm-2.2.0/README.md#native-xnode-and-viewer). Resolve public package versions and reuse existing modules before writing application code.

Use this skill when generating:

-   Starter apps
-   Example dashboards
-   Agent control panels
-   Admin tools
-   Minimal full-stack demos
-   Template repositories

------------------------------------------------------------------------

# Architecture Contract

Review candidate: application structure v1.0. Applies to new standalone applications, not existing applications, library packages or Visual Xpell app-starter assets. Do not migrate existing projects implicitly.

    project-root/
      server/       # XNode instance and explicit composition
      client/       # XMV Viewer host
      plugins/      # reusable application capabilities
      docs/         # project-owned documentation
      AGENTS.md
      README.md

- All four directories must be tracked; a short purpose README may represent an empty directory.
- Preserve existing LICENSE/README. Root manifests, lockfiles, build configuration and ignore files are allowed as needed; no root implementation files.
- Additional root source directories require explicit approval. Ignore generated build/cache/dependency directories as appropriate.
- Plugins live under plugins/<id>/; server/, client/, xvm/ are optional as needed. Keep product behavior and XVM resources in their owning plugin; use explicit composition and the verified host contract. No mandatory plugin manifest or dynamic discovery. For Agent plugins use xagent-plugin when applicable.
- Keep server and browser entry points separate. Use `@xpell/node` and the `@xpell/ui` Viewer. Use XNode/XWebServer for a new host. A host-owned listener is an integration exception with the justification and native gateway requirements in [xpell-node](../xpell-node/SKILL.md).
- Verify actual APIs, dependencies, license compatibility and Git root before edits. Separate server/client manifests and pnpm workspace are a pilot proposal, not a universal requirement. Do not invent entrypoints or modify parent workspace without approval.
- AGENTS.md states layout, scope, relevant Skills, verified commands and stop conditions; never embed private policy, credentials or private URLs in public repositories.
- Do not add unrelated frameworks, databases, auth, provider integrations or deployment. Preserve existing edits and stop on unresolved contract choices.

------------------------------------------------------------------------

# Transport Contract (Mandatory)

All client ↔ server communication MUST use:

-   Wormholes v2
-   Envelope-based REQ/RES
-   `_module`, `_op`, `_params`
-   Deterministic server context injection

Use the native Wormholes REST router for command transport over HTTP. Keep explicitly scoped provider webhooks and protocol compatibility routes at the server boundary.

------------------------------------------------------------------------

# Server Rules

Server MUST:

-   Use XModule as the only extension point
-   Expose public operation IDs through the verified XModule dispatch contract. For example, `greet` resolves to `_greet`.
-   Use the owning persistence API for durable data. Design any needed background work with an explicit lifecycle.
-   Never embed transport logic inside modules
-   Never return raw errors across boundaries

Server bootstrap must:

-   Start a new `XNode` with application modules in `_modules` and routes, if needed, in `_routes`.
-   Use the native XWebServer/Wormholes lifecycle and await `node.stop()` on shutdown.
-   Route verified external commands to `_x.execute()`.

------------------------------------------------------------------------

# Client Rules

Client MUST:

-   Start the Viewer with `XUIRuntime.loadApp({ _app_id, _env, _wormhole_url })` for server-backed apps.
-   Define views in pure JSON (Nano-Commands v2 compatible)
-   Avoid inline JS functions inside view definitions
-   Use the verified XVM navigation and active-view lifecycle.
-   Never call server directly via fetch unless explicitly requested
-   Use Wormholes client for communication

------------------------------------------------------------------------

# Bootstrap and Example App Expectations

An explicitly requested structure-only scaffold is valid and must be labeled non-runnable. A runnable bootstrap must verify actual XNode startup, XMV Viewer loading and a minimal authorized Wormholes REQ/RES. Use current public contracts; agent composition is opt-in and must not trigger paid providers. Report exact versions, commands, evidence and gaps. Do not claim automatic Skill installation or loading.


When generating an example app, it MUST include:

1.  At least one server module (e.g., ItemsModule)
2.  At least one data-only view rendered through the Viewer
3.  At least one Wormholes REQ → RES interaction
4.  Runnable instructions (npm install + start)
5.  No placeholder-only mocks unless explicitly requested

------------------------------------------------------------------------

# Determinism Requirements

Generated code must:

-   Be runnable
-   Not rely on hidden globals
-   Not assume framework-specific behavior
-   Follow snake_case for command parameters
-   Keep module names stable
-   Avoid implicit state

------------------------------------------------------------------------

# Output Checklist

When asked to generate a full app, output:

1.  Short architecture explanation
2.  Folder structure
3.  Server implementation (module + bootstrap)
4.  Client implementation (Viewer and views)
5.  Run instructions
6.  Minimal README.md

For full-app requests, no incomplete scaffolding or pseudo-code. For an explicitly scoped structure-only bootstrap, do not expand into runtime implementation. Use a review branch and report changed paths and unresolved decisions. A deterministic generator is a separate future deliverable.
