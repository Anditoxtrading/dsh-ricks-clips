// Minimal stub of @deepseek-ai/schemastery for tests only.
// Chainable no-op: z.string().default(x).description(y) returns a chain;
// z.object(...) returns a plain object. Never shipped (test/ is not in files).
const chain = {
  default() { return chain },
  description() { return chain },
}
const z = {
  string: () => chain,
  object: () => ({}),
}
export default z
