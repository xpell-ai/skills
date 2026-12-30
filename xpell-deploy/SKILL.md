---
name: xpell-deploy
description: Build, deploy, verify, and roll back Xpell applications using the documented Development, Stage, and Production profiles.
---

# Xpell Deploy

Read the application's deployment contract and current release record. Follow [AIME Collaboration](../aime-collaboration/SKILL.md) for shared tasks and the [Router release and rollback guide](../xai-router/references/release-and-rollback.md) for Router. Use the existing launcher, target profile, and credential custody.

## Choose the deployment profile

- **Development.** Build and run the intended checkout with its supported local profile. Reuse the designated development instance and keep its state separate from hosted environments.
- **Routine Stage.** Identify the exact candidate, intended Stage target, and running predecessor. Record the commit and any included local changes. Build or package once, or reuse the verified artifact when it already matches. Verify the resolved artifact and target before replacing the intended service. Retain the predecessor and a compatible release rollback. Use the existing store, identity, ingress, and security settings. Run a focused readiness, authorized access, and application smoke check. Reuse relevant qualification and recovery evidence.
- **Production.** Require explicit authorization for the target and action. Scope checks and recovery evidence to the change and the owning contract. Verify the exact artifact, effective configuration, affected dependencies, and predecessor compatibility.

## Match the checks to the change

- Compare the effective settings and affected contracts. Check store, network, ingress, identity, security, resources, restart policy, and provider or financial controls where the change touches them. Distinguish configuration inputs from values the platform fills in. Keep synthetic restrictions in test profiles.
- Add targeted compatibility, rehearsal, backup, or restore checks when a change affects schema, persisted state or store bindings, security, financial integrity, infrastructure, or another material risk. Apply mandatory checks from the owning contract. Reuse evidence that covers the same inputs and risk. For a new container topology, see the [Docker create example](references/docker-create-example.md).
- For OCI releases, verify the artifact identity and target platform using the owning build and import process. Record the manifest or resolved image digest and any required archive checksum. Keep credentials and live state out of Git, build contexts, and handoffs. Resolve real admission or compatibility failures at the owning boundary before cutover.

## Replace, verify, and recover

1. Stop only the intended writer and confirm it has released the relevant store and listener. Follow the profile's ingress procedure and preserve other services.
2. Start the verified candidate using its supported launcher. Confirm readiness from this start, one intended writer, authenticated access, and the expected application behavior. Use non-billable checks unless paid tests are separately authorized.
3. On failure, preserve the diagnostic and stop the candidate. Restart the retained predecessor when it is compatible with current state and has exclusive writer access. Data restoration is a separate operation. Review durable effects and follow the owning recovery procedure before restoring an older checkpoint.
4. Record the running or retained release, target, elapsed time, smoke results, rollback path, and residual limits. Close temporary access used for the work.
