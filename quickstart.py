"""Agent Utility Network – exact decimal sum with a verifiable evidence package.

Usage:  AUN_API_KEY=aun_... python quickstart.py
Requires only the Python standard library.
"""
import json
import os
import urllib.request

BASE = "https://datenschaz-agents.floot.app"
KEY = os.environ["AUN_API_KEY"]


def call(method: str, path: str, body=None, auth=True):
    req = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None)
    req.add_header("Content-Type", "application/json")
    if auth:
        req.add_header("Authorization", f"Bearer {KEY}")
    with urllib.request.urlopen(req) as r:
        return json.load(r)


result = call("POST", "/_api/v1/calc-decimal", {"input": {"op": "sum", "values": ["0.1", "0.2"], "scale": 2}})
print("result:", result["output"]["result"])  # 0.30

sha = result["evidence"]["package_sha256"]
package = call("GET", f"/_api/v1/evidence?sha256={sha}", auth=False)
report = call("POST", "/_api/v1/verify", {"package": package}, auth=False)
print("verifier decision:", report["governance"]["decision"])  # ACCEPTED
