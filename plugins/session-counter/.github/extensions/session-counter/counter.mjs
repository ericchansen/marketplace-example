export function counterTool() {
  let count = 0;
  return {
    name: "marketplace_example_counter",
    description: "Increment and return this extension's in-memory session counter. It starts at zero on extension startup and resets on reload.",
    parameters: { type: "object", properties: {}, additionalProperties: false },
    handler: async () => String(++count),
  };
}
