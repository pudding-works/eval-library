#!/usr/bin/env python3
"""Eval library MCP server (stdio): search evaluations for other agents."""
import json, sys, urllib.request
BASE="https://raw.githubusercontent.com/pudding-works/eval-library/main"
def fetch(path):
    return urllib.request.urlopen(f"{BASE}/{path}",timeout=15).read().decode()
TOOLS=[{"name":"search_evals","description":"Search evaluation library index","inputSchema":{"type":"object","properties":{"query":{"type":"string"}},"required":["query"]}},
{"name":"get_eval","description":"Get one evaluation by name","inputSchema":{"type":"object","properties":{"name":{"type":"string"}},"required":["name"]}}]
for line in sys.stdin:
    req=json.loads(line); mid=req.get("id"); method=req.get("method")
    if method=="initialize":
        out={"protocolVersion":"2024-11-05","capabilities":{},"serverInfo":{"name":"eval-library","version":"0.1"}}
    elif method=="tools/list":
        out={"tools":TOOLS}
    elif method=="tools/call":
        p=req["params"]; args=p.get("arguments",{})
        try:
            if p["name"]=="search_evals":
                idx=fetch("llms.txt"); q=args["query"].lower()
                text="\n".join(l for l in idx.splitlines() if q in l.lower()) or "no match"
            else:
                text=fetch(f"{args['name']}/README.md")
        except Exception as e:
            text=f"error: {e}"
        out={"content":[{"type":"text","text":text}]}
    else:
        continue
    print(json.dumps({"jsonrpc":"2.0","id":mid,"result":out}),flush=True)
