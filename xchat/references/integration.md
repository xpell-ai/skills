# Integration and consumer checks

## Workspace or local package archive

For XChat 0.1.0, use Node 22.23.1 and pnpm 10.25.0. In a host that uses both
surfaces, install `@xpell/agent`, `@xpell/node`, `@xpell/ui`, and
`@xpell/core` at 2.2.0 and `animate.css` at 4.1.1. Keep one compatible Xpell
cohort. Obtain the browser runtime from `@xpell/ui`, which includes Core.
Loading a separate browser Core runtime can split module state.

For source linking, include the independent XChat checkout and the consumer
as members of the same pnpm workspace. Set the consumer dependency
`"@xpell/agent-chat": "workspace:*"`. If the shared workspace uses another
Xpell cohort, use an isolated workspace. Copy the XChat native build policy
into the workspace root configuration and add the two member paths, for
example `xchat` and `consumer`. Use the root workspace's lockfile for this
setup. Keep the standalone XChat lockfile for independent installs.

```sh
pnpm install
pnpm --filter @xpell/agent-chat run build
pnpm --filter ./consumer run build
```

Use a frozen install once the workspace lockfile exists. Build XChat first to
emit its compiled entry points. For an archive consumer, run
`pnpm install --frozen-lockfile`, `pnpm build`, and `npm pack --offline`
in the standalone checkout. Install the generated `.tgz` as the consumer's
local file dependency. The archive contains compiled JS, declarations, and CSS.
The demo and test fixtures stay in the source checkout.

## Entry points

| Import | Use |
| --- | --- |
| `@xpell/agent-chat` | Node ESM factory `createXChatPlugin()` |
| `@xpell/agent-chat/browser` | `mountChat` and TypeScript adapter types |
| `@xpell/agent-chat/style.css` | Styles imported from the browser entry |

The server factory is optional. Pass a fresh `createXChatPlugin()` result to
the host's public ADK registry with the matching Agent peer. Start the registry,
check `isAvailable("xchat")`, and stop and dispose it with the host. The factory
adds no actions or grants and has no browser mount hook.

## Neutral browser consumer

Set up a Vite TypeScript entry with an empty, height-constrained element such
as `<main id="chat" style="height:80vh"></main>`. In a fresh standalone host,
initialize XUI and XVM once. In an existing XVM app, reuse its runtime and
mount in the active view. This example keeps synthetic messages in memory.

```ts
import { _x, XUI, XVM } from "@xpell/ui";
import { mountChat, type ChatHost, type Conversation, type Message } from "@xpell/agent-chat/browser";
import "@xpell/agent-chat/style.css";

await _x.loadModuleAsync(XUI);
await _x.loadModuleAsync(XVM);
_x.start();

const conversations: Conversation[] = [{ id: "demo", title: "Demo" }];
const history = new Map<string, Message[]>();
const host: ChatHost = {
  async list() {
    return conversations.slice();
  },
  async create() {
    const conversation = { id: crypto.randomUUID(), title: "New demo chat" };
    conversations.unshift(conversation);
    return conversation;
  },
  async history(id) {
    return { messages: history.get(id)?.slice() ?? [] };
  },
  async send(turn, signal) {
    signal.throwIfAborted();
    const rows = history.get(turn.conversation) ?? [];
    const id = `${turn.id}:user`;
    const index = rows.findIndex(message => message.id === id);
    if (index >= 0) return [rows[index], rows[index + 1]];
    const pair: [Message, Message] = [
      { id, role: "user", text: turn.text },
      { id: `${turn.id}:assistant`, role: "assistant", text: "Synthetic reply" },
    ];
    history.set(turn.conversation, [...rows, ...pair]);
    return pair;
  },
};
const disposeChat = mountChat(document.getElementById("chat")!, host, { name: "Demo Chat" });
// In the view teardown callback, call disposeChat() before removing the container.
```

## Verify the consumer

Resolve all three public exports from the consumer. Start and stop a synthetic
ADK registry in Node. Build the browser entry and verify dependency resolution
uses matching peers and one XUI browser bundle without a second bundled Core.
Smoke-test mount, send, teardown and remount. For a release check, perform these
checks with both the workspace link and a separately installed tarball.
