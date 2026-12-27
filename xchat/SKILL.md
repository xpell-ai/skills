---
name: xchat
description: Use when integrating, customizing, or qualifying the native XChat panel and @xpell/agent-chat package in an XUI or XVM host.
---

# XChat

Use the selected XChat checkout or installed package as the source of truth.
Verify its manifest exports, browser adapter declarations, and published peer
versions before writing a consumer. The examples here use XChat 0.1.0 and
Xpell 2.2.0. Verify the registry before an npm install. When the package name/version is unavailable there, use the owning source or an approved packed artifact.

- Read [integration and consumer checks](references/integration.md) for workspace
  linking, tarball installation, opt-in ADK registration, and a neutral browser
  example.
- Read [adapter and appearance](references/host-adapter.md) when mapping a host,
  configuring themes, or checking interaction behavior.
- Use [xagent-plugin](../xagent-plugin/SKILL.md) for the ADK registry lifecycle,
  [xpell-ui](../xpell-ui/SKILL.md) for the shared browser runtime, and
  [xpell-xvm](../xpell-xvm/SKILL.md) for view ownership and navigation.

The host mounts XChat explicitly and owns conversation data, identity,
permissions, models, and execution. Keep transport and policy in the host and
qualify integrations with synthetic data before enabling real services.
