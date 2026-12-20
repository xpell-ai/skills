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
