// AUN Public: synthetic SHA-256 check and free verification. Node.js 18+.
// Run without a key for a quota-limited trial; set AUN_API_KEY to use account credits.
const BASE = "https://agents.datenschaz.de";
const KEY = process.env.AUN_API_KEY;
const headers = { "Content-Type": "application/json", ...(KEY ? { Authorization: "Bearer " + KEY } : {}) };
async function json(url, options = {}) {
  const r = await fetch(url, { ...options, redirect: "error", signal: AbortSignal.timeout(30000) });
  if (!r.ok) throw new Error("AUN HTTP " + r.status);
  return r.json();
}
const res = await json(BASE + "/_api/v1/hash-verify", {
  method: "POST", headers,
  body: JSON.stringify({ input: { content: "hello", encoding: "utf8", expected_sha256: "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824" } }),
});
console.log("match:", res.output.match);
const url = new URL(res.evidence.package_url);
if (url.origin !== BASE || url.username || url.password) throw new Error("Unexpected evidence origin");
const pkg = await json(url);
const report = await json(BASE + "/_api/v1/verify", {
  method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ package: pkg }),
});
console.log("verifier decision:", report.governance.decision);
if (!res.output.match || report.governance.decision !== "ACCEPTED") process.exitCode = 1;
