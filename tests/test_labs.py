import unittest, json, subprocess, sys
from pathlib import Path
from parcel_desk.service import Desk
from parcel_desk.agent_loop import run_agent, mock_model
from parcel_desk.mcp_probe import probe
from parcel_desk.extract import validate, EXPECTED
from parcel_desk.context import checkpoint

ROOT=Path(__file__).resolve().parents[1]

class TestDesk(unittest.TestCase):
    def test_unverified(self):
        self.assertEqual(Desk().request_replacement("P1042","r1")["code"],"policy_denied")
    def test_authorization(self):
        self.assertEqual(Desk().lookup_order("P1043")["code"],"not_found")
    def test_ineligible(self):
        d=Desk(); d.lookup_order("P1044")
        self.assertEqual(d.request_replacement("P1044","r1")["code"],"policy_denied")
    def test_idempotency(self):
        d=Desk(); d.lookup_order("P1042")
        self.assertEqual(d.request_replacement("P1042","r1")["status"],"created_in_simulation")
        self.assertEqual(d.request_replacement("P1042","r1")["status"],"already_created")
        self.assertEqual(len(d.replacements),1)
    def test_invalid_tool_input(self):
        d=Desk()
        self.assertEqual(d.dispatch("lookup_order",{"order_id":42})["code"],"bad_request")
        self.assertEqual(d.dispatch("bad",{})["code"],"unknown_tool")
    def test_loop(self):
        d=Desk(); r=run_agent(mock_model,d,emit=lambda _:None)
        self.assertTrue(r["completed"])
        self.assertEqual(len(d.replacements),1)
        self.assertEqual(r["messages"][2]["content"][0]["tool_use_id"],"call-1")
    def test_budget(self):
        d=Desk(); r=run_agent(mock_model,d,max_turns=1,emit=lambda _:None)
        self.assertFalse(r["completed"]); self.assertFalse(d.replacements)
    def test_mcp_exchange(self):
        self.assertEqual(len(probe()),4)
    def test_semantics(self):
        self.assertFalse(validate(EXPECTED))
        self.assertTrue(validate({**EXPECTED,"stated_total":"90.00"}))
        self.assertTrue(validate({**EXPECTED,"dispatch_date":"2026-12-17"}))
    def test_checkpoint(self):
        self.assertEqual(checkpoint()["missing_evidence"]["fraud_check"]["status"],"unavailable")
    def test_hook_deny(self):
        p=subprocess.run([sys.executable,str(ROOT/".claude/hooks/protect_fixture.py")],
           input=json.dumps({"tool_name":"Edit","tool_input":{"file_path":"fixtures/orders.json"}}),
           text=True,capture_output=True,check=True)
        self.assertEqual(json.loads(p.stdout)["hookSpecificOutput"]["permissionDecision"],"deny")
    def test_hook_defer(self):
        p=subprocess.run([sys.executable,str(ROOT/".claude/hooks/protect_fixture.py")],
           input=json.dumps({"tool_name":"Edit","tool_input":{"file_path":"exercise/normalize.py"}}),
           text=True,capture_output=True,check=True)
        self.assertEqual(p.stdout,"")

if __name__ == "__main__":
    unittest.main()
