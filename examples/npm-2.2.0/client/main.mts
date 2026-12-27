import { Wormholes, XUI, XUIRuntime, _x, _xd } from "@xpell/ui";
import "@xpell/ui/xui.css";
import { WelcomeModule } from "../plugins/welcome/welcome.mjs";

const viewer = await XUIRuntime.loadApp({
  _app_id: "quickstart",
  _env: "default",
  _wormhole_url: `ws://${location.host}/wh/v2`,
  _allow_edit: false,
  _runtime: {
    _load_flow: false,
    _load_auth_client: false,
    _load_entity_client: false,
    _load_studio: false,
    _load_xai_client: false,
    _load_project_memory_client: false,
    _load_file_client: false,
  },
});
if (!viewer.isServerReady()) throw new Error("Viewer is offline");

await _x.loadModuleAsync(new WelcomeModule());
const command = { _module: "welcome", _op: "greet", _params: { _text: "hello" } };
const local = await _x.execute(command);
const remote = await Wormholes.sendXcmd(command);
if (local?._reply !== "native pong" || remote?._reply !== "native pong") {
  throw new Error("Unexpected welcome reply");
}

_xd.set("quickstart.status", "bound", { source: "welcome-viewer" });
XUI.getObject("gateway-status")?.setText("Local and Wormholes v2 replies: native pong");
