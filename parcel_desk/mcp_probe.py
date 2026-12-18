"""Actually start the local server and exercise its JSON-RPC stdio transport."""
import json, subprocess, sys
from pathlib import Path

def probe():
    msgs = [
      {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"local-probe","version":"1"}}},
      {"jsonrpc":"2.0","method":"notifications/initialized"},
      {"jsonrpc":"2.0","id":2,"method":"tools/list"},
      {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup_order","arguments":{"order_id":"P1042"}}},
      {"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup_order","arguments":{"order_id":"P1043"}}}
    ]
    run=subprocess.run([sys.executable,"-m","parcel_desk.mcp_server"],
       cwd=Path(__file__).resolve().parents[1],input="".join(json.dumps(m)+"\n" for m in msgs),
       text=True,capture_output=True,check=True,timeout=10)
    replies=[json.loads(line) for line in run.stdout.splitlines()]
    assert [r["id"] for r in replies] == [1,2,3,4]
    assert replies[0]["result"]["protocolVersion"] == "2025-11-25"
    assert replies[1]["result"]["tools"][0]["name"] == "lookup_order"
    assert replies[2]["result"]["isError"] is False
    assert replies[3]["result"]["isError"] is True
    return replies

if __name__=="__main__":
    for reply in probe():
        print(json.dumps(reply,indent=2))
    print("PASS: actual local stdio protocol exchange; no Claude client was used.")
