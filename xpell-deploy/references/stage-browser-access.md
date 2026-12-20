# Authenticated Stage browser access

Use this workflow when the owner has approved an exact browser hostname for
Stage. Keep the application's own authentication and the existing authorized
operator path available through rollout and rollback.

1. Verify approval, current Stage artifact and target identity, allowed users,
   scope of the configured edge connector, origin path, capacity and peer
   health. Confirm the exact hostname has no conflicting DNS, policy or
   ingress binding. Treat browser access for additional people as its own
   approval. Record the app credential reference and provider token custody
   in the protected deployment inventory.
2. Apply the exact-host HTTPS access policy before enabling its DNS or route.
   Require the verified identities explicitly. Re-read the effective
   policy for overlapping wildcards, bypass rules and paths that escape the
   gate. With a provider connector, use its supported API or MCP tools
   within the authorized account. If Cloudflare Tunnel is the approved
   transport, bind the connector to the exact Access application audience
   and validate the Access assertion before forwarding.
3. Use a Stage-owned private origin listener, Unix socket or equivalent.
   Ensure the connector can reach only the intended Stage origin through
   its scoped route. Keep the workload's private network, database and
   dispatch policy intact. Verify the effective Host and Origin the
   application will receive for navigation, HTTP API requests and WebSocket
   upgrades. If a relay translates to a fixed upstream Host or Origin,
   authorize the exact external Host and Origin first and keep the relay
   socket restricted to the trusted connector. Strip edge credentials at
   the relay before reaching the application. Ensure authenticated results
   stay out of shared caches.
4. Independently bind the Stage hostname, policy and audience, connector,
   origin socket, relay or application config, fallback and approved
   artifact into the target manifest. Verify the Stage-only rollback
   against that identity. Disable its browser route and confirm the owner
   fallback and peer health. Once the private route and access policy pass,
   enable the specific hostname and verify the effective HTTPS binding.
5. Exercise an unauthorized clean browser session, an authorized browser
   session, native sign-in, a synthetic application read, and a successful
   WebSocket upgrade through the deployed edge. Verify foreign
   origins and unauthorized application API or WebSocket requests fail at
   their intended boundary. Confirm Production and peers through their
   independent paths. Record which checks ran at the edge, origin, and
   application. Keep the deployment in progress if a required browser
   sign-in or access decision remains outstanding.

Roll back in reverse order for the Stage hostname only. Disable its edge
route and keep access enforcement in place while cached DNS could still
reach it. Disconnect the scoped connector and relay, then verify fallback,
peer health, and the absence of a public origin path. Preserve the Stage
artifact, state and private credentials in the approved custody.

For Cloudflare Tunnel with a Unix origin, qualify the connector transport
against a real browser upgrade. Cloudflare records a case where an
HTTP/2 connector returns 502 for that upgrade and recommends testing
QUIC for this path. [Cloudflare Tunnel issue #560](https://github.com/cloudflare/cloudflared/issues/560)

## Stage sign-in and onboarding

Check the authorized identity and least-privilege role at both the edge and in
the application. After a failed registration, read back the named account and
the committed signup operation on the intended Stage store before retrying.
Preserve existing identities and project data. Apply the application's supported
provisioning workflow when Stage registration is disabled.

Qualify native federated sign-in separately from edge sign-in. Use a
Stage-specific OAuth web client pinned to the exact authorized HTTPS origin.
For approved Google-first onboarding, scope native registration to the
authorized verified identity. Reconcile retries by the verified provider
subject and deny collisions with existing accounts. Exercise the ordinary
signup and sign-in paths on disposable storage and verify them after restart.
On the same browser tab, exercise an expired Google prompt and an interrupted
Wormholes connection. Confirm a fresh user action starts a new challenge
after reconnection and that stale credentials stay invalid. Keep the explicit
linking and password recovery workflows where those existing identities use
them.

Assign an approved administrative role through the application's audited
operator workflow after verified registration. Bind the grant to the exact
Stage store, account, provider identity and owner approval. Verify that
signup provides ordinary account authority, that browser and unauthorized
operator attempts cannot grant the role, and that a fresh sign-in after the
grant receives the effective role. Confirm the resulting browser permissions
and preserve Stage dispatch restrictions.

Have the named user complete live federated consent in the approved browser.
Read back the actual Stage identity before preparing any separate grant.
Verify the Stage-only rollback and record the checkpoint and exact release
used during deployment. Scope identity-provider authentication connectivity
to its required service while the application remains isolated.

If a dedicated Stage edge application also offers federated sign-in, verify
its allowed identity policy and a recovery method independently. Keep
shared login settings outside the Stage activation unless separately scoped.
Record which browser and provider checks were real, which used fixtures, and
whether the live release is pending an account, role or interactive identity
check. Verify the Stage-only rollback and the operator fallback.

## Stage administration

Enable Stage administration only under an owner decision naming the
approved operations and Stage identity. Inventory the released console
and bind the exact Stage profile to the audited native Google role.
Qualify the controls and server operations together. Every allowed
operation needs its native account, role, confirmation and audit
requirements. Verify denied access using an ordinary account, a foreign
workspace and the operator fallback path.

Use disposable accounts, projects, metadata and credit balances for
qualification. Keep provider dispatch and payment operations disabled.
Record unavailable backend capabilities in the release evidence and keep
their controls unavailable. Include the exact Stage role, real browser
actions, private IAP, physical storage reserve, single-writer cutover,
verified predecessor checkpoint and rollback result in the handoff.

Rehearse rollback after representative administrative writes as well as
before the cutover. Verify account ownership and workspace references on
restart and from the checkpoint. If the predecessor cannot admit the
new state, qualify the same artifact with administration disabled as
the post-write rollback. Record which profile and artifact preserve
committed records in each case.
