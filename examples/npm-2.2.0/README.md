# Xpell 2.2.0 public npm quickstarts

Use Node 22.23.1. Run from this directory in a disposable checkout. The npm lock resolves the public SDK packages without workspace or file links. The examples use loopback, temporary state, and synthetic data.

```sh
npm ci --ignore-scripts --no-audit --no-fund
npm rebuild better-sqlite3 --foreground-scripts
npm run build
```

The named native rebuild prepares the locked `better-sqlite3` addon for this Node ABI. If the platform lacks a prebuild, use a compatible local native toolchain. Keep the real runtime environment, stores and credentials outside this exercise.

## Mock Agent and optional plugin

```sh
NODE_ENV=development npm run agent
```

[The examples](server/agent.mts) first run an Agent using the released ADK mock model and mock Channel with explicit start and close. Separately, they register a typed read-only ADK plugin, compose its registry policy, project the tool for a trusted test context and verify success, invalid input and denial. Tool invocation is independent of the mock turn. A context bound by the fixture represents synthetic local identity.

## Native XNode and Viewer

```sh
NODE_ENV=development npm run check:viewer
NODE_ENV=development npm start
```

The check starts and stops a native XNode/XWebServer on an ephemeral loopback port. It verifies the Viewer asset, REST and WebSocket HELLO, correlated REQ/RES, ServerXVM app loading, and anonymous denial of an admin operation. The illustrative greeting is deliberately public to this local fixture. Review admission and configured XAuth before using an externally reachable profile.

Open the `/index.html` URL printed by `npm start`. This fixture uses an explicit Viewer entry; the native `/` route expects a configured default XVM app. Verify the native pong and “Bound from XData” on the home view, then click **Open details** and verify **Xpell details**. Use Ctrl-C to stop the host. The [server composition](server/viewer.mts) registers the [shared XModule](plugins/welcome/welcome.mts) in XNode's `_modules`. The [client](client/main.mts) uses the public XMV Viewer, registers the same shared module in the browser with `loadModuleAsync`, and compares local and native Wormholes replies. The [view](plugins/welcome/xvm/quickstart/views/home.json) declares navigation and data binding as JSON. The client attributes its XData write with `{ source: "welcome-viewer" }`.

## Starter and storage checks

```sh
NODE_ENV=development npm run check:starter
npm run check:storage
```

The [starter check](server/check-starter.mts) loads the packaged Dashboard with an explicit Node system-app root and reads its copied view and asset. The [storage check](server/check-storage.mts) uses the public filesystem XDB engine API and verifies an object survives reopen. Use the owning EntityManager or persistence facade for business entities.

### Dashboard default lookup

```sh
NODE_ENV=development npm run check:starter -- --default-root
```

On 2.2.0 this reproduces `E_XVIBE_STARTER_NOT_FOUND` even though Node ships `system-xapps/app-starters/dashboard`. See the [owning-package proposal](docs/dashboard-default-lookup.md) for the diagnosis, compatibility criteria, and separate fix scope.
