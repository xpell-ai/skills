import assert from "node:assert/strict";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { createAgent, mockChannel, mockTextModel } from "@xpell/agent/adk";
import { defineTool, createToolRegistry } from "@xpell/agent/adk/tools";
import { defineAgentPlugin, createAgentPluginRegistry } from "@xpell/agent/adk/plugins";

const work = await mkdtemp(join(tmpdir(), "xpell-agent-"));
const agent = createAgent({
  _name: "quickstart-agent",
  _model: mockTextModel({ _text: "Hello from the mock" }),
  _channel: mockChannel({ _id: "local" }),
  _host: { _work_folder: join(work, "runtime"), _listen: { _host: "127.0.0.1", _port: 0 } },
  _plugins: [],
});
try {
  await agent.start();
  const turn = await agent.testTurn({ _text: "hello" });
  assert.ok(JSON.stringify(turn).includes("Hello from the mock"));
  console.log("AGENT_MOCK_OK", JSON.stringify(turn));
} finally {
  try { await agent.close(); }
  finally { await rm(work, { recursive: true, force: true }); }
}

const echo = defineTool({
  _id: "welcome.echo", _description: "Echo synthetic input", _effect: "read", _confirmation: "none",
  _input_schema: {
    type: "object", additionalProperties: false,
    properties: { text: { type: "string", minLength: 1, maxLength: 32 } }, required: ["text"],
  },
  _handler: ({ _arguments }) => ({ text: _arguments.text }),
});
const plugins = createAgentPluginRegistry({ _peers: { "@xpell/agent": "2.2.0" } });
plugins.register(defineAgentPlugin({
  _id: "welcome-plugin", _version: "1.0.0", _contract: 1, _peers: { "@xpell/agent": "2.2.0" },
  _dependencies: [], _permissions: { _host: [], _agent: [] }, _tools: [echo],
}));
await plugins.start();
const registry = createToolRegistry({
  _tools: plugins.getContributions()._tools,
  _limits: { _timeout_ms: 1000, _max_input_bytes: 256, _max_output_bytes: 256, _max_invocations: 4, _max_contexts: 2 },
  _policy: plugins.readPolicy(info => info._context._actor_id === "fixture"
    ? { _allow: true, _policy_revision: "example-1", _authorized_scope: info._context }
    : { _allow: false }),
});
const scope = {
  _instance_id: "quickstart", _application_scope: { _env: "test", _app_id: "quickstart" },
  _conversation_id: "quickstart", _delivery_id: "delivery-1",
};
try {
  const allowed = registry.bindContext({ ...scope, _actor_id: "fixture" });
  const denied = registry.bindContext({ ...scope, _actor_id: "denied" });
  assert.equal((await registry.project(allowed)).length, 1);
  assert.equal((await registry.project(denied)).length, 0);
  assert.deepEqual(await registry.invoke({ _id: "ok", _name: "welcome.echo", _arguments: { text: "hello" } }, allowed), { text: "hello" });
  for (const [label, trigger] of [
    ["INVALID", () => registry.invoke({ _id: "invalid", _name: "welcome.echo", _arguments: { text: "" } }, allowed)],
    ["DENIED", () => registry.invoke({ _id: "denied", _name: "welcome.echo", _arguments: { text: "hello" } }, denied)],
  ] as const) {
    await assert.rejects(trigger, (err: unknown) => {
      assert.ok(err instanceof Error && "_code" in err);
      assert.equal(err._code, label === "INVALID" ? "E_ADK_TOOL_ARGUMENTS" : "E_ADK_TOOL_DENIED");
      console.log(label, err._code);
      return true;
    });
  }
  console.log("ADK_PLUGIN_TOOLS_OK");
} finally {
  registry.close();
  await plugins.stop();
  await plugins.dispose();
}
