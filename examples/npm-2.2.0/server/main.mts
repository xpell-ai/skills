import { startViewer } from "./viewer.mjs";

const viewer = await startViewer();
console.log(viewer.url.href);

let shutdown: Promise<void> | undefined;
function stop() {
  shutdown ??= viewer.stop();
  void shutdown.catch((error: unknown) => {
    console.error(error);
    process.exitCode = 1;
  });
}

process.once("SIGINT", stop);
process.once("SIGTERM", stop);
