"""In-memory business core. No API, shipment, payment, or customer data."""
import json
from pathlib import Path
from dataclasses import dataclass, field

ROOT = Path(__file__).resolve().parents[1]

def load_orders():
    return json.loads((ROOT / "fixtures/orders.json").read_text(encoding="utf-8"))

def error(code, message, retryable=False):
    return {"ok": False, "code": code, "message": message, "retryable": retryable}

@dataclass
class Desk:
    orders: dict = field(default_factory=load_orders)
    verified: set = field(default_factory=set)
    replacements: dict = field(default_factory=dict)
    # In a real system, derive actor identity from authenticated server state.
    actor: str = "C-17"

    def lookup_order(self, order_id):
        order = self.orders.get(order_id)
        if not order or order["customer_id"] != self.actor:
            return error("not_found", "No accessible order was found.")
        self.verified.add(order_id)
        return {"ok": True, "order_id": order_id, **order}

    def request_replacement(self, order_id, request_id):
        # Check all trusted prerequisites before performing even the simulated write.
        if not isinstance(request_id, str) or not request_id.strip():
            return error("bad_request", "A nonempty request_id is required.")
        order = self.orders.get(order_id)
        if not order or order["customer_id"] != self.actor:
            return error("not_found", "No accessible order was found.")
        if order_id not in self.verified or not order["replacement_eligible"]:
            return error("policy_denied", "Verified eligible delivery required.")
        prior = self.replacements.get((self.actor, request_id))
        if prior is not None:
            if prior != order_id:
                return error("idempotency_conflict", "Request identifier already binds another order.")
            return {"ok": True, "status": "already_created", "order_id": order_id}
        # In production this needs durable transactional idempotency and concurrency control.
        self.replacements[(self.actor, request_id)] = order_id
        return {"ok": True, "status": "created_in_simulation", "order_id": order_id}

    def dispatch(self, name, args):
        if not isinstance(args, dict):
            return error("bad_request", "Arguments must be an object.")
        allowed = {"lookup_order": ({"order_id"}, self.lookup_order),
                   "request_replacement": ({"order_id", "request_id"}, self.request_replacement)}
        if name not in allowed:
            return error("unknown_tool", "Choose a registered tool.")
        fields, operation = allowed[name]
        if set(args) != fields or not all(isinstance(v, str) for v in args.values()):
            return error("bad_request", "Arguments do not match tool contract.")
        return operation(**args)
