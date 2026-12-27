import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { once } from "node:events";
import { startViewer } from "./viewer.mjs";

const viewer = await startViewer();
let socket: WebSocket | undefined;

try {
  const html = await fetch(viewer.url);
  assert.ok(html.ok);
  assert.match(await html.text(), /Xpell Viewer quickstart/);

  const helloUrl = new URL("/wh/v2/hello", viewer.url);
  const rest = await fetch(helloUrl);
  assert.ok(rest.ok);
  assert.equal((await rest.json())._kind, "HELLO");

  const socketUrl = new URL("/wh/v2", viewer.url);
  socketUrl.protocol = "ws:";
  const connection = new WebSocket(socketUrl);
  socket = connection;

  async function nextFrame() {
    const [event] = await once(connection, "message", { signal: AbortSignal.timeout(3000) });
    return JSON.parse(event.data);
  }

  async function request(payload: object) {
    const pending = nextFrame();
    const id = randomUUID();
    connection.send(JSON.stringify({ _v: 2, _kind: "REQ", _id: id, _payload: payload }));
    const response = await pending;
    assert.equal(response._kind, "RES");
    assert.equal(response._rid, id);
    return response._payload;
  }

  const hello = await nextFrame();
  assert.equal(hello._v, 2);
  assert.equal(hello._kind, "HELLO");

  const reply = await request({
    _module: "welcome", _op: "greet", _params: { _text: "hello" },
  });
  assert.equal(reply._ok, true);
  assert.deepEqual(reply._result, { _reply: "native pong" });

  const app = await request({
    _module: "server-xvm", _op: "get-app", _params: { _app_id: "quickstart", _env: "default" },
  });
  assert.equal(app._ok, true);
  assert.ok(app._result._view_ids.includes("home"));

  const denied = await request({ _module: "server-xvm", _op: "list-apps" });
  assert.equal(denied._ok, false);
  assert.equal(denied._result._code, "E_WH_UNAUTHORIZED");
  console.log("REST/WS HELLO, correlated REQ/RES, ServerXVM app, anonymous admin refusal");
} finally {
  socket?.close();
  await viewer.stop();
}
