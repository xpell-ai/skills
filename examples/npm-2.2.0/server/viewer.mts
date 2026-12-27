import assert from "node:assert/strict";
import { cp, copyFile, mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { XNode, _x } from "@xpell/node";
import { WelcomeModule } from "../plugins/welcome/welcome.mjs";

export async function startViewer() {
  const workDirectory = await mkdtemp(join(tmpdir(), "xpell-viewer-"));
  const node = new XNode();
  const webRoot = join(workDirectory, "public");

  async function stop() {
    try {
      await node.stop();
      assert.equal(node._web_server._web_server?.listening ?? false, false);
    } finally {
      await rm(workDirectory, { recursive: true, force: true });
    }
  }

  try {
    await cp("dist/browser", webRoot, { recursive: true });
    await copyFile("client/index.html", join(webRoot, "index.html"));
    await node.start({
      _work_folder: workDirectory,
      _system_xapps_path: resolve("plugins/welcome/xvm"),
      _host: "127.0.0.1",
      _port: 0,
      _web_settings: { "enable-ssl": false, "enable-wormhole": true },
      _xdb: { _type: "fs" },
      _modules: [new WelcomeModule()],
    });
    const reply = await _x.execute({
      _module: "welcome",
      _op: "greet",
      _params: { _text: "hello" },
    });
    assert.deepEqual(reply, { _reply: "native pong" });

    const address = node._web_server._web_server?.address();
    assert.ok(address && typeof address === "object");
    assert.equal(address.address, "127.0.0.1");
    return { url: new URL(`http://127.0.0.1:${address.port}/index.html`), stop };
  } catch (error) {
    await stop();
    throw error;
  }
}
