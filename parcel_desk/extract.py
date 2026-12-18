"""Offline schema-shaped samples plus independent fixture-based validation."""
from decimal import Decimal, InvalidOperation
import json, re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SOURCE=(ROOT/"fixtures/invoice.txt").read_text(encoding="utf-8")
EXPECTED = dict(order_id="P1042", item="85.00", freight="15.00", stated_total="100.00", dispatch_date=None)

def validate(data):
    errors=[]
    if not isinstance(data,dict) or set(data) != set(EXPECTED):
        return ["Fields do not match the exercise contract"]
    for key in ("order_id","item","freight","stated_total"):
        if not isinstance(data[key],str):
            errors.append(f"{key}: expected string")
    if errors:
        return errors
    try:
        for key in ("item","freight","stated_total"):
            if not re.fullmatch(r"\d+\.\d{2}",data[key]):
                errors.append(f"{key}: expected decimal money text")
        if Decimal(data["item"])+Decimal(data["freight"]) != Decimal(data["stated_total"]):
            errors.append("Item + freight does not equal stated total")
    except (InvalidOperation,ValueError):
        errors.append("Invalid amount")
    for key,value in EXPECTED.items():
        if data[key] != value:
            errors.append(f"{key}: does not match source evidence")
    return errors

def main():
    bad={**EXPECTED,"stated_total":"90.00","dispatch_date":"2026-12-17"}
    print("SOURCE:\n"+SOURCE)
    print("Schema-shaped but wrong:",json.dumps(bad))
    for e in validate(bad): print("  FAIL:",e)
    print("Corrected sample:",json.dumps(EXPECTED))
    print("Independent validation:",validate(EXPECTED))
    assert validate(bad) and not validate(EXPECTED)

if __name__=="__main__":
    main()
