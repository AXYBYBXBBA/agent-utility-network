"""AUN Public: synthetic decimal sum and free verification.
Python standard library only. Without a key: quota-limited trial.
Set AUN_API_KEY to use account credits. No personal or confidential data.
"""
import json
import os
import urllib.request
from urllib.parse import urlsplit

BASE = "https://agents.datenschaz.de"
KEY = os.environ.get("AUN_API_KEY")

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirect())

def call(method, url, body=None, auth=False):
    parsed = urlsplit(url)
    if parsed.scheme != "https" or parsed.netloc != "agents.datenschaz.de":
        raise ValueError("Unexpected AUN origin")
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None)
    req.add_header("Content-Type", "application/json")
    if auth and KEY:
        req.add_header("Authorization", "Bearer " + KEY)
    with opener.open(req, timeout=30) as response:
        return json.load(response)

result = call("POST", BASE + "/_api/v1/calc-decimal",
              {"input": {"op": "sum", "values": ["0.1", "0.2"], "scale": 2}}, auth=True)
print("result:", result["output"]["result"])
package = call("GET", result["evidence"]["package_url"])
report = call("POST", BASE + "/_api/v1/verify", {"package": package})
print("verifier decision:", report["governance"]["decision"])
if result["output"]["result"] != "0.30" or report["governance"]["decision"] != "ACCEPTED":
    raise SystemExit(1)
