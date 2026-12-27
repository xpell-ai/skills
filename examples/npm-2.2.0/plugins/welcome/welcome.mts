import { XModule, type XCommand } from "@xpell/core";

export class WelcomeModule extends XModule {
  constructor() {
    super({ _name: "welcome" });
  }

  _greet(command: XCommand) {
    if (command._params?._text !== "hello") {
      throw new Error("Expected the synthetic hello value");
    }
    return { _reply: "native pong" };
  }
}
