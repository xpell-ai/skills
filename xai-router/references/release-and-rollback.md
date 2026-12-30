# Release and rollback

Follow the [Xpell deployment profiles](../../xpell-deploy/SKILL.md) and the selected Router launcher and store runbook.

## Development and routine Stage

- In Development, build and run the intended checkout with its supported local launcher. Use isolated stores and synthetic providers for fixtures.
- For a routine Stage replacement, identify the exact candidate and Stage profile, including the entrypoint, lock or sealed inputs, artifact digest, and native runtime/platform. Verify that the profile supports the candidate, current store, TLS, identity and ingress. Use the owning build recipe and its allowlisted context. Build once or reuse matching evidence and artifacts.
- Retain the working Stage predecessor and its configuration. Stop only the current Router writer, verify it released the store, and start the candidate using the existing launcher. Check fresh readiness, the intended store and single writer, authorized sign-in and Console access, and affected protected app routes. Observe application behavior through ordinary non-billable checks. Keep existing authorization, accounting and approved provider limits. If the release cannot enforce the approved provider policy, leave paid dispatch disarmed and record the mismatch.

## Material changes and Production

Use risk-based checks for explicitly authorized Production releases and material changes in any environment. Assess schema and startup writes, store bindings and writer epochs, authorization, injected credentials, provider admission, and ledger or settlement as applicable. Reuse relevant qualification evidence. Follow any stricter launcher or store requirements for rehearsal, protected checkpoints and recovery verification. For SQLite, account for present WAL/SHM files and any required physical identity. For changed PostgreSQL compatibility, verify roles, TLS, writer fencing, schema and recovery using the owning runbook. Use disposable stores and synthetic providers for targeted checks.

## Recovery

A release rollback restarts a compatible predecessor against the current store after the candidate has released it. Verify current bindings, durable effects, and fresh predecessor readiness. Preserve financial history and unresolved holds. A data restore replaces state and requires a separate, approved recovery procedure that reconciles effects since the checkpoint. Preserve both states when compatibility is uncertain, and keep runtime admission checks, signed bindings and fencing intact.

**Historical lesson.** Device metadata drift was reproduced with an unchanged logical store. It did not establish rollback freshness. Follow the selected launcher’s documented admission and maintenance rules when physical identity changes.

Sources in Router: `docs/release-composition-rc1.md`, `build/npm-only/README.md`, `docs/sqlite-backup-restore-r4a.md`, `docs/sqlite-rollback-preflight-gemini35.md`, `server/src/runtime/RouterWriterOwnership.ts`, and `server/src/candidate/ReleaseRuntime.ts`. Treat dated installation and qualification reports as historical evidence.
