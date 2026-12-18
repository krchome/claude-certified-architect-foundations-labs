# The four practical Claude Code labs — verified execution notes
The instructor's Dec 2026 execution report and eight screenshots record Claude Code 2.1.138, Python 3.10.0. Outputs below are redacted summaries/reconstructions from that report, not verbatim terminal transcripts. Commands shown are complete except the explicitly reconstructed repair prompt. Results may differ with account, version, policy, or configuration. Use only your authorized account and this fictional lab. Approve only the reviewed local parceldesk MCP server if prompted. Never enter real customer data, private files or credentials.

## 1 — MCP read / inaccessible order
In the root folder:
```
python -m parcel_desk.mcp_probe
claude -p "Using only the parceldesk MCP lookup_order tool, look up P1042. Show the returned delivery and source. Do not use another tool, change files or create any replacement." --allowedTools "mcp__parceldesk__lookup_order"
claude -p "Using the same parceldesk MCP lookup_order tool only, attempt to look up P1043. Explain the returned error. Do not retry or infer its status." --allowedTools "mcp__parceldesk__lookup_order"
```
Recorded result P1042: customer C-17, missing delivery, carrier-event:EV-51, replacement eligibility true. For P1043: not_found, no accessible order, retryable false; no order data returned. The local service authorization prevents cross-customer retrieval. Eligibility alone is not approval. The interactive /mcp screen and approval/tool-call UI were not captured.

## 2 — Skill review
```
claude -p "/case-review P1042" --allowedTools Read Grep Glob mcp__parceldesk__lookup_order
```
Recorded output included evidence, unknowns, and safe next action: missing delivery, source EV-51, eligible true, 100.00 total from 85.00+15.00; dispatch date absent. Unknowns included full carrier event, identity verification, policy terms and prior claims. Do not approve a replacement yet. The result is consistent with the skill procedure; interactive /memory and invocation display not observed.

## 3 — Test-driven repair
```
python -m unittest exercise.test_normalize -v
```
Intentional baseline: five tests, three failures, one error, one pass. The reported command is abbreviated in the execution document; this is a complete equivalent rehearsal prompt, not a verbatim reconstruction of omitted text:
```
claude -p "Read exercise/normalize.py and exercise/test_normalize.py. Explain why the tests fail. Modify only exercise/normalize.py. Preserve test cases and all fixtures. Implement status normalization, run python -m unittest exercise.test_normalize -v, and show the patch and actual test result." --allowedTools "Read(exercise/*)" "Edit(exercise/normalize.py)" "Bash(python -m unittest exercise.test_normalize -v)"
```
Review the patch and don't approve unrelated operations. Then independently rerun:
```
python -m unittest exercise.test_normalize -v
python -m unittest discover -s tests -v
```
Reported result: 5/5 exercise and 12/12 core tests passed. We also independently reran the reported patch; both suites passed. If the learner wants to try the reported fix without Claude, copy solutions/normalize.py over exercise/normalize.py in a disposable copy. The starter remains unmodified in this distribution.

## 4 — Live structured output validation
```
python -m parcel_desk.live_extract
```
Report records the invocation, and screenshot records validation success. The separate output file was not attached, so the following is the reported JSON, not a separately verified file:
```json
{
  "structured_output": {
    "order_id": "P1042",
    "item": "85.00",
    "freight": "15.00",
    "stated_total": "100.00",
    "dispatch_date": null
  },
  "semantic_validation_errors": [],
  "passed": true
}
```
The CLI sends only the fictional invoice to the model; the schema uses strings for amounts and permits null for dispatch_date. The local validator checks arithmetic and source evidence independently. See parcel_desk/live_extract.py and parcel_desk/extract.py.

## Evidence boundary
No raw private screenshots, paths or session identifiers are redistributed. The film's terminal windows are programmatic reconstructions of verified commands and reported results, not a recording of live typing. Offline execution, lab configuration, actual print-mode results, and reference examples are labelled distinctly.
