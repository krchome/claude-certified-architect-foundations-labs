"""Context-control exercise: preserve evidence, omissions and human handoff."""
import json

def checkpoint():
    # Independent worker records; simulated outputs, not real model-generated responses.
    delivery={"status":"missing","source":"carrier-event:EV-51"}
    eligibility={"eligible":True,"source":"policy:replacement-v1","review":"human_approval_pending"}
    fraud={"status":"unavailable","source":None,"error":"worker_timeout","retryable":True}
    return {
       "case_id":"P1042",
       "verified_facts":{"delivery":delivery,"eligibility":eligibility},
       "missing_evidence":{"fraud_check":fraud},
       "allowed_next_action":"retry fraud check within budget or escalate to human",
       "prohibited_conclusion":"all checks complete or replacement approved",
       "reason":"A missing result is not a negative result."
    }

def main():
    original = {"irrelevant_log":"debug line\n"*1000, **checkpoint()}
    compact = checkpoint()
    # Characters are not tokens; no claim about exact model context limits.
    print("Verbose payload characters:",len(json.dumps(original)))
    print("Evidence checkpoint characters:",len(json.dumps(compact)))
    print(json.dumps(compact,indent=2))
    assert compact["missing_evidence"]["fraud_check"]["status"]=="unavailable"

if __name__=="__main__":
    main()
