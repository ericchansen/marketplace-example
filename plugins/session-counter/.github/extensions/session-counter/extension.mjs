import { joinSession } from "@github/copilot-sdk/extension";
import { counterTool } from "./counter.mjs";

await joinSession({ tools: [counterTool()] });
