import assert from "node:assert/strict";
import { mkdtemp, readFile, rm, stat } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { XNode, _x } from "@xpell/node";
import { XVibeModule } from "@xpell/vibe";

const packagedRoot = fileURLToPath(new URL("../system-xapps/", import.meta.resolve("@xpell/node")));
assert.ok((await stat(join(packagedRoot, "app-starters", "dashboard", "app.json"))).isFile());

const reproduceDefault = process.argv.includes("--default-root");
const workDirectory = await mkdtemp(join(tmpdir(), "xpell-starter-"));
const node = new XNode();
try {
  await node.start({
    _work_folder: workDirectory,
    ...(reproduceDefault ? {} : { _system_xapps_path: packagedRoot }),
    _host: "127.0.0.1",
    _port: 0,
    _web_settings: { "enable-ssl": false, "enable-wormhole": false },
    _modules: [new XVibeModule()],
  });

  const scope = { _app_id: "example-dashboard", _env: "test" };
  const result = await _x.execute({
    _module: "xvibe",
    _op: "create-app-from-starter",
    _params: { ...scope, _starter_id: "dashboard" },
  });

  if (reproduceDefault) {
    assert.equal(result._ok, false, JSON.stringify(result));
    assert.equal(result._error._code, "E_XVIBE_STARTER_NOT_FOUND");
    console.log("Reproduced the 2.2.0 default lookup failure");
  } else {
    assert.equal(result._ok, true, JSON.stringify(result));
    assert.equal(result._result._entry_view_id, "main");
    const view = await _x.execute({
      _module: "server-xvm",
      _op: "get-view",
      _params: { ...scope, _view_id: "main" },
    });
    assert.equal(view._ok, true, JSON.stringify(view));
    const logo = await readFile(
      join(workDirectory, "public", scope._app_id, "assets", "logo.svg"), "utf8",
    );
    assert.match(logo, /<svg/);
    console.log("Dashboard copy, view load and rewritten asset passed");
  }
} finally {
  try {
    await node.stop();
  } finally {
    await rm(workDirectory, { recursive: true, force: true });
  }
}
