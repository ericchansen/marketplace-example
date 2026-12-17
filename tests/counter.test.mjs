import assert from "node:assert/strict";
import test from "node:test";
import { counterTool } from "../plugins/session-counter/.github/extensions/session-counter/counter.mjs";

test("counts successive calls and isolates fresh extension instances", async () => {
  const first = counterTool();
  assert.equal(await first.handler(), "1");
  assert.equal(await first.handler(), "2");
  assert.equal(await counterTool().handler(), "1");
  assert.equal(await first.handler(), "3");
});
