---
name: xai-router
description: Develop, review, or operate XAI Router across request routing, XCredits accounting, local and sealed runtimes, the Developer Console, and XAgent or Pulse integration. Use when the task changes or depends on Router behavior, deployment, or financial state.
---

# XAI Router

Read the owning Router checkout's `AGENTS.md` and the applicable Xpell contracts it names. Ground technical findings in current source and tests. If a named contract is unavailable, flag the gap and use the owning layer's source and docs for read-only analysis.

For a shared task, use `$aime-collaboration` to resolve current policy, scope, ownership, and handoff. If that skill is unavailable locally, read its [published instructions](../aime-collaboration/SKILL.md). Verify live authority before any shared-task mutation.

When authorized Knowledge is accessible, start with `projects/xai-router/CURRENT.md` and follow its evidence to current source, runbooks, and live task records. Use `CAPABILITIES.md` for audited coverage and `DECISIONS.md` for decision status.

For development, resolve the current owner-approved baseline from the authorized
task and the owning repository's development guide. Verify the source commit
and tree, resolved lock and SDK/provider artifacts, launcher, storage profile,
and UI surface. Treat Development, Stage, Production and published SDK
releases as separate targets. Report a missing private input or admission error
before startup.

Read the baseline's native XWebServer, tracked startup, writer fencing and
recovery contracts. Verify the PostgreSQL engine version and Router schema
revision separately. Preserve financial reconciliation and historical SQLite
recovery. For onboarding, use the supported XUI/XVM navigation path and verify
the actual loaded runtime. Record password, Google and PayPal Sandbox evidence
for the profile that exercised each path.

Keep verification offline and use disposable fixtures by default. Paid dispatch, live service changes, financial mutations, and release activation each require authorization covering that action and target.

Prefer native XNode/XWebServer and existing Wormholes command routing. When a release uses a host-owned listener, document its existing integration requirement and verify authorization, readiness, lifecycle and financial parity using the [Node transport guidance](../xpell-node/SKILL.md). Keep synthetic QA restrictions scoped to the test profile.

## Read for the task

- Request flow, storage boundaries, and implementation entry points — [Architecture](references/architecture.md)
- Build, test, native dependency, or local startup diagnosis — [Development and local runtime](references/development-and-local-runtime.md)
- Metering, replay, holds, recovery, or credit grants — [Financial safety](references/financial-safety.md)
- Packaging, activation, backup, or rollback — [Release and rollback](references/release-and-rollback.md)
- Views, identity, privileges, and admin troubleshooting — [Console](references/console.md)
- Agent adapters, first chat, or endpoint cutover — [XAgent and Pulse](references/xagent-and-pulse.md)
