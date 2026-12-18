"""Minimal local educational MCP stdio server. Read-only. No dependencies.
Supports the small core tool discovery/call subset, not a full production MCP SDK.
stdout is exclusively newline-delimited JSON-RPC; diagnostics belong on stderr.
"""
import json
import sys
from .service import Desk

SUPPORTED = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"}
TOOL = {
    "name":"lookup_order",
    "description":"Read delivery status and source for the fictional authenticated customer's order. No writes.",
    "inputSchema":{"type":"object","properties":{"order_id":{"type":"string"}},
                   "required":["order_id"],"additionalProperties":False}
}
def serve_request(msg, desk):
    method, ident, params = msg.get("method"), msg.get("id"), msg.get("params", {})
    if "id" not in msg:  # Notifications don't receive a response.
        return None
    def response(result):
        return {"jsonrpc":"2.0","id":ident,"result":result}
    def rpc_error(code, message):
        return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":message}}
    if method == "initialize":
        offered = params.get("protocolVersion")
        accepted = offered if offered in SUPPORTED else "2025-11-25"
        return response({"protocolVersion":accepted,"capabilities":{"tools":{}},
                         "serverInfo":{"name":"parceldesk-lab","version":"1.0.0"}})
    if method == "ping":
        return response({})
    if method == "tools/list":
        return response({"tools":[TOOL]})
    if method == "tools/call":
        if params.get("name") != TOOL["name"]:
            return rpc_error(-32602,"Unknown tool")
        result = desk.dispatch("lookup_order",params.get("arguments",{}))
        return response({"content":[{"type":"text","text":json.dumps(result,sort_keys=True)}],
                         "isError":not result["ok"]})
    return rpc_error(-32601,"Method not found")

def main():
    desk = Desk()
    for line in sys.stdin:
        try:
            msg = json.loads(line)
            if not isinstance(msg,dict):
                raise ValueError("Expected object")
            reply = serve_request(msg,desk)
        except (ValueError, TypeError, AttributeError):
            reply = {"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Invalid request"}}
        if reply is not None:
            print(json.dumps(reply,ensure_ascii=True),flush=True)

if __name__ == "__main__":
    main()
