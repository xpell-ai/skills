import assert from "node:assert/strict";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { XDBEngine, XDBStorageFS } from "@xpell/node";

const folder = await mkdtemp(join(tmpdir(), "xpell-xdb-"));
function createEngine() {
  return new XDBEngine({ storage: new XDBStorageFS({ xdbFolder: folder }) });
}
try {
  const writer = createEngine();
  try {
    await writer.init();
    assert.equal(await writer.saveObject("example-settings", { synthetic: "saved" }), true);
  } finally { await writer.close(); }

  const reader = createEngine();
  try {
    await reader.init();
    assert.deepEqual(await reader.getObject("example-settings", "json"), { synthetic: "saved" });
    console.log("XDB_FS_OBJECT_REOPEN_OK");
  } finally { await reader.close(); }
} finally { await rm(folder, { recursive: true, force: true }); }
