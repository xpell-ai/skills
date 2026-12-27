---
name: xpell-deploy
description: Prepare, qualify, and run authorized Xpell application releases. Use for OCI packaging, predecessor parity, deployment rehearsal, cutover, readiness, rollback, or a release handoff.
---

# Xpell Deploy

Read the owning application's deployment contract and current release record. For Router-specific runtime, store, and accounting checks, use the [XAI Router release and rollback reference](../xai-router/references/release-and-rollback.md). Resolve current collaboration authority for shared Issues through [AIME Collaboration](../aime-collaboration/SKILL.md).

## Establish the release

- Identify the intended production or test mode. Inspect the exact entrypoint, command, profile, and precedence of flags and environment. A provider-disarmed fixture can qualify startup safely. Verify operational profiles separately for provider and admission parity. Keep fixture-only caps and cutoff dates in fixture profiles. Preserve documented provider ceilings, authorization, accounting, and financial reconciliation safeguards.
- Record source commit and tree, dependency locks or sealed inputs, build recipe, image platform, OCI manifest and config digests, and archive checksum when using an archive. Verify the seal before import and the resolved image identity on the target before use. Reuse an already sealed, verified image when the approved change affects only deployment metadata.
- Compare effective predecessor and candidate settings for store, network, ingress, identity, security options, resources, restart policy, and supported app mode. Prefer the owning release spec. Separate deliberate overrides from values the engine populated at runtime. Keep credentials in existing custody and record setting names and parity results.

## Qualify the create and cutover path

- Rehearse the exact create specification with the exact image and equivalent isolated topology. Use disposable stores and synthetic providers where needed. Capture the original sanitized error, demonstrate the narrow correction, and verify that the resulting effective settings and readiness match expectations. A container joining a proxy container's network namespace inherits its hostname. Replaying the inspected hostname as an explicit override can cause Docker to reject the create request. See the [synthetic Docker example](references/docker-create-example.md).
- When the approved contract supports a stopped pre-create, verify it on the target before drain. Confirm the candidate is stopped, the original sole writer is still active, and host bindings match the approved spec. A successful create proves configuration acceptance. Boot and state compatibility require separate evidence.
- Verify who authorized the target, exact artifact and action, operator, attended window, stop conditions, and rollback. A scoped conditional GO can cover a cutover after its named checks pass. Resolve any new material mismatch or unmet prerequisite before mutating live service. Treat protected recovery and paid provider tests as separate authorizations.

## Transition or roll back

1. Capture a fresh verified predecessor baseline. Drain the scoped ingress and wait for the new proxy state and in-flight work to settle. Quiesce the intended writer and verify its processes, lock and database handles are released.
2. Create a cold checkpoint of the affected store and relevant configuration, including any database sidecars and binding markers. Keep the backup in protected custody. Verify the inventory, checksums, database integrity, and a compatible restore on an isolated copy before starting a replacement against the live store. Include startup writes in the rollback assessment.
3. Start the exact approved candidate. Verify fresh readiness after its current start, a single intended writer, effective bindings and protected state. Use non-billable ingress, assets, authentication and admission readback where applicable. Restore the original ingress configuration and verify it has converged. Record actual provider acceptance separately if authorized and exercised.
4. On failure, preserve the sanitized diagnostic and durable state. Use the approved rollback once its compatibility, writer fencing and accounting checks pass. An earlier checkpoint can omit durable effects. Resolve any such effects before a data restore, and verify fresh predecessor readiness and ingress before calling rollback complete.
5. Close temporary access, verify revocation where used, remove disposable copies, and retain the required rollback artifacts. Return one handoff with exact running or retained identity, checks and limitations, state readback, any rollback, and the next unresolved decision.
