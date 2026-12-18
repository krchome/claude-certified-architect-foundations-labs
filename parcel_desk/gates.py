"""Demonstrate trusted policy, bounded retry and scoped tool failures."""
from .service import Desk

def main():
    d = Desk()
    scenarios = [
        ("Unverified replacement", "request_replacement", {"order_id":"P1042","request_id":"r1"}),
        ("Unknown order", "lookup_order", {"order_id":"P9999"}),
        ("Other customer's order", "lookup_order", {"order_id":"P1043"}),
        ("Verified order", "lookup_order", {"order_id":"P1042"}),
        ("Malformed replacement", "request_replacement", {"order_id":"P1042"}),
        ("Eligible action", "request_replacement", {"order_id":"P1042","request_id":"r1"}),
        ("Duplicate action", "request_replacement", {"order_id":"P1042","request_id":"r1"}),
    ]
    for label, name, args in scenarios:
        result = d.dispatch(name, args)
        print(f"{label:25} => {result.get('code', result.get('status', 'ok'))}")
    print("Actions committed in memory:", len(d.replacements))
    assert len(d.replacements) == 1

if __name__ == "__main__":
    main()
