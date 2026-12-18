"""Messages API-shaped teaching loop; scripted model, actual Python execution."""
import json
from .service import Desk

def mock_model(history):
    observations = [m for m in history if m["role"] == "user" and isinstance(m["content"], list)]
    if not observations:
        return {"stop_reason":"tool_use","content":[
            {"type":"text","text":"I'll verify the missing delivery."},
            {"type":"tool_use","id":"call-1","name":"lookup_order","input":{"order_id":"P1042"}}]}
    last = json.loads(observations[-1]["content"][0]["content"])
    if not last["ok"]:
        return {"stop_reason":"end_turn","content":[{"type":"text","text":"Escalate: prerequisite failed."}]}
    if len(observations) == 1:
        return {"stop_reason":"tool_use","content":[
            {"type":"tool_use","id":"call-2","name":"request_replacement",
             "input":{"order_id":"P1042","request_id":"demo-123"}}]}
    return {"stop_reason":"end_turn","content":[
        {"type":"text","text":"Replacement prepared in the offline simulation."}]}

def run_agent(model, desk, max_turns=8, emit=print):
    messages = [{"role":"user","content":"My delivery P1042 is missing."}]
    for turn in range(1, max_turns + 1):
        response = model(messages)
        content = response["content"]
        messages.append({"role":"assistant","content":content})
        stop = response["stop_reason"]
        emit(f"Turn {turn}: {stop}")
        if stop == "end_turn":
            for block in content:
                if block["type"] == "text":
                    emit(block["text"])
            return {"completed": True, "messages": messages}
        if stop != "tool_use":
            emit(f"Incomplete: {stop}")
            return {"completed": False, "messages": messages}
        results = []
        for block in content:
            if block["type"] != "tool_use":
                continue
            emit(f"  tool request {block['id']}: {block['name']} {json.dumps(block['input'])}")
            result = desk.dispatch(block["name"], block["input"])
            emit(f"  result {block['id']}: {json.dumps(result, sort_keys=True)}")
            results.append({"type":"tool_result","tool_use_id":block["id"],
                            "content":json.dumps(result),"is_error":not result["ok"]})
        if not results:
            emit("Incomplete: no requests")
            return {"completed": False, "messages": messages}
        messages.append({"role":"user","content":results})
    emit("Incomplete: independent turn budget reached")
    return {"completed": False, "messages": messages}

def main():
    print("OFFLINE: scripted model; no Claude or actual shipment")
    desk = Desk()
    print("Before lookup:", desk.request_replacement("P1042", "demo-123")["code"])
    assert run_agent(mock_model, desk)["completed"]
    print("Repeat:", desk.request_replacement("P1042", "demo-123")["status"])
    print("Simulated actions:", len(desk.replacements))
    assert len(desk.replacements) == 1

if __name__ == "__main__":
    main()
