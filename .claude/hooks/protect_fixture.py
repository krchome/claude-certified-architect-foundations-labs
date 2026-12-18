"""Demonstrate a targeted PreToolUse deny. Not a complete security sandbox."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
PROTECTED = {ROOT/"fixtures/orders.json",ROOT/"fixtures/invoice.txt",ROOT/"fixtures/invoice_schema.json"}

def decision(payload):
    try:
        if payload.get("tool_name") not in {"Write","Edit","MultiEdit"}:
            return None
        path = Path(payload["tool_input"]["file_path"])
        p = (ROOT/path).resolve() if not path.is_absolute() else path.resolve()
        if p not in PROTECTED:
            return None
        reason = "ParcelDesk lab: fixture is read-only; do not modify source evidence."
    except (KeyError, TypeError, AttributeError, ValueError, OSError):
        reason = "ParcelDesk lab: could not validate requested file path."
    return {"hookSpecificOutput":{"hookEventName":"PreToolUse",
            "permissionDecision":"deny","permissionDecisionReason":reason}}

if __name__=="__main__":
    try:
        payload=json.load(sys.stdin)
    except (ValueError,TypeError):
        payload={"tool_name":"Write"}
    result=decision(payload)
    if result: print(json.dumps(result))
