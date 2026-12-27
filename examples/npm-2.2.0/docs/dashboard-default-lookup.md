# Dashboard default lookup proposal

The pinned npm fixture reproduces `E_XVIBE_STARTER_NOT_FOUND` on SDK 2.2.0 without an explicit system-app root. With an explicit root resolved from the public Node package entry, the same `xvibe.create-app-from-starter` command copies Dashboard, loads its entry view and rewrites the public assets.

The 2.2.0 `XVibeModule.resolve_starters_root` reads the trusted ServerXVM `_system_xapps_path` override when it is set, then falls back to the XVibe package root. XNode passes the override through to its ServerXVM module. Without the override, ServerXVM separately computes its own Node-owned `_package_system_xapps_path`. XVibe's fallback does not select that effective package root. The official Dashboard assets are in the Node package and not in the XVibe fallback folder. The older XVibe image-contract test injects a configured root using a stub ServerXVM value, so it covers the explicit-root branch.

Proposed owning-package fix, subject to separate approval:

1. Use the host’s effective system-app root through a stable trusted ServerXVM contract. Verify or add an appropriate owning accessor in the scoped SDK work. Keep XVibe clear of a reverse dependency on the Node host.
2. Preserve an explicit `_system_xapps_path` as the authoritative override. Fail with structured diagnostics for invalid declared roots. Keep standalone XVibe's fallback only when the host supplies no root and qualify any packaged fallback assets.
3. Qualify a clean released-package consumer using a real XNode and real ServerXVM, covering default package root, explicit alternate root, absent starter, refusal to overwrite an existing app, and asset rewrites. Preserve starter IDs and the operation contract. Keep all tests on disposable state.

Evidence for the diagnosis is the package's emitted `dist/XVIBE/XVibeModule.js` and the runnable repro in this directory. [XVibe owns the resolver](https://github.com/xpell-ai/xvibe) and [XNode owns the packaged system apps](https://github.com/xpell-ai/xnode). This example only establishes the 2.2.0 profile.
