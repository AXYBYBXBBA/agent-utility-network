// Agent Utility Network – SHA-256 check with a verifiable evidence package.
// Usage: AUN_API_KEY=aun_... node quickstart.mjs   (Node.js 18+)
const BASE = "https://datenschaz-agents.floot.app";
const KEY = process.env.AUN_API_KEY;

const post = async (path, body, auth = true) => {
  const r = await fetch(BASE + path, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...(auth ? { Authorization: `Bearer ${KEY}` } : {}) },
    body: JSON.stringify(body),
  });
  return r.json();
};

const res = await post("/_api/v1/hash-verify", {
  input: { content: "hello", encoding: "utf8", expected_sha256: "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824" },
});
console.log("match:", res.output.match);

const pkg = await (await fetch(`${BASE}/_api/v1/evidence?sha256=${res.evidence.package_sha256}`)).json();
const report = await post("/_api/v1/verify", { package: pkg }, false);
console.log("verifier decision:", report.governance.decision);
