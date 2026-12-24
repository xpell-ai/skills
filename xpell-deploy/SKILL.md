---
name: xpell-deploy
description: Prepare, qualify, and run authorized Xpell application releases. Use for OCI packaging, predecessor parity, deployment rehearsal, cutover, readiness, rollback, or a release handoff.
---

# Xpell Deploy

Read the owning application's deployment contract and current release record. For Router-specific runtime, store, and accounting checks, use the [XAI Router release and rollback reference](https://github.com/xpell-ai/skills/blob/main/xai-router/references/release-and-rollback.md). Resolve current collaboration authority for shared Issues through [AIME Collaboration](https://github.com/xpell-ai/skills/blob/main/aime-collaboration/SKILL.md).

## Select and bind the environment

- Require the operator to name Stage or Production. Resolve its approved identity/configuration manifest and current scope through the owning application and private inventory. A Stage approval grants no Production action. Require separate explicit Production approval before a Production change or protected data operation.
- Compare the approved manifest and independently observed plan with the [target manifest check](references/target-manifest.md). Bind the exact action, instance, workload, ingress, storage identity, effective configuration and artifact. Reject a wrong target, missing scope or data target outside the approval. Recheck the target and health immediately before any change.
- Stage uses its own workload, private ingress, store, settings, credentials and finite resource limits. Disable external dispatch unless an owner-approved bounded Stage policy applies. Test isolation and unauthorized access using synthetic fixtures, including rejection of cross-environment data or credentials. On a shared host, verify peer-service health and headroom first and after the change.
- For an approved browser hostname, use the [authenticated Stage browser access contract](references/stage-browser-access.md). Verify the edge, the private origin, and the application session independently.

## Establish the release

- Identify the intended production or test mode. Inspect the exact entrypoint, command, profile, and precedence of flags and environment. A provider-disarmed fixture can qualify startup safely. Ordinary release parity needs its own evidence for the supported provider and admission configuration.
- Record source commit and tree, dependency locks or sealed inputs, build recipe, image platform, OCI manifest and config digests, and archive checksum when using an archive. Verify the seal before import and the resolved image identity on the target before use. Reuse an already sealed, verified image when the approved change affects only deployment metadata.
- On a bounded appliance, rehearse peak image import usage with the rollback image retained. A thin OCI archive can reuse layers already in the target engine. Verify the size and digest of every omitted blob in that engine, then check the candidate manifest and verify binary rollback on the bounded fixture.
- Compare effective predecessor and candidate settings for store, network, ingress, identity, security options, resources, restart policy, and supported app mode. Prefer the owning release spec. Separate deliberate overrides from values the engine populated at runtime. Keep credentials in existing custody and record setting names and parity results.

## Qualify the create and cutover path

- Rehearse the exact create specification with the exact image and equivalent isolated topology. Use disposable stores and synthetic providers where needed. Capture the original sanitized error, demonstrate the narrow correction, and verify that the resulting effective settings and readiness match expectations. A container joining a proxy container's network namespace inherits its hostname. Replaying the inspected hostname as an explicit override can cause Docker to reject the create request. See the [synthetic Docker example](references/docker-create-example.md).
- When the approved contract supports a stopped pre-create, verify it on the target before drain. Confirm the candidate is stopped, the original sole writer is still active, and host bindings match the approved spec. A successful create proves configuration acceptance. Boot and state compatibility require separate evidence.
- Before draining a database-backed service, verify a fresh TLS session from the candidate and retained rollback settings. Check certificate validity and whether the native restore or writer records pin transport trust. Qualify the supported renewal path before cutting over a pinned store.
- Verify who authorized the target, exact artifact and action, operator, attended window, stop conditions, and rollback. A scoped conditional GO can cover a cutover after its named checks pass. Resolve any new material mismatch or unmet prerequisite before mutating live service. Treat protected recovery and paid provider tests as separate authorizations.

## Verify a standing Stage provider policy

- Bind the precise authorized provider, model, Stage identity roster, credentials, spend ceilings, reset timezone, actual attempt cap, and concurrency. Verify that pre-dispatch enforcement is durable, atomic and shared across keys and provider paths. Cloud spend alerts are supplemental. Keep direct diagnostics disabled when they cannot use the same guard.
- Before a cutover, preserve the provider policy's durable state, unresolved holds and stop audit independently of any application checkpoint that does not include them. Verify the original state, journal identity, projected storage bounds and rollback treatment. Qualify restart, calendar or clock changes, identity revocation and emergency stop on synthetic fixtures.
- After deployment, read the effective policy through its authorized Stage path. Confirm aggregate usage, reservations, remaining amounts, attempt limit, next resets and stop state. Record the exact readback and any authorized minimal provider check separately from fixture evidence. Keep dispatch disarmed on any mismatch or unresolved provider outcome.

## Transition or roll back

1. Capture a fresh verified predecessor baseline or verify a first-install target is absent and its intended data location is empty and isolated. Drain the scoped ingress and wait for the new proxy state and in-flight work to settle. Quiesce the intended writer and verify its processes, lock and database handles are released.
2. Create a backend-native verified checkpoint of the affected store and configuration. For SQLite preserve the cold whole-work checkpoint, sidecars and binding markers. For PostgreSQL follow the application's native recovery and fencing procedure, record database and role identity, and restore only into a dedicated isolated target. Keep the backup in protected custody. Verify the inventory, checksums, database integrity, and a compatible restore on an isolated copy before starting a replacement against the live store. Include startup writes in the rollback assessment.
3. Start the exact approved candidate. Stage first install uses only its private binding. For later Stage runs, prove safe repeat deployment or an identity-checked no-op. Verify fresh readiness after its current start, a single intended writer, effective bindings and protected state. Use non-billable ingress, assets, authentication and admission readback where applicable. Restore the original ingress configuration and verify it has converged. Record actual provider acceptance separately if authorized and exercised.
4. On failure, preserve the sanitized diagnostic and durable state. Use only the selected environment's approved rollback once its compatibility, writer fencing and accounting checks pass. A release rollback and a data restore require their own scope and evidence. An earlier checkpoint can omit durable effects. Resolve any such effects before a data restore, and verify fresh predecessor readiness and ingress before calling rollback complete.
5. Close temporary access, verify revocation where used, remove disposable copies, and retain the required rollback artifacts. Return one handoff with exact running or retained identity, checks and limitations, state readback, any rollback, and the next unresolved decision.
