# Tomorrow's validation runbook — Windows 11 / VS Code, PowerShell

Budget roughly 30–45 minutes for the four priority live checks; 15–20 more minutes for optional checks. Times are estimates; Claude responses can vary. Access Claude Code only through an account or seat you are authorized to use under its terms; do not share credentials, API keys, tokens, or your friend's private information. Use a clean local project. Do not grant unrestricted permissions, enable bypassPermissions or approve unrelated actions. Never capture login screens or auth outputs. If organizational policy blocks these features, mark BLOCKED rather than bypass it.

## A. Preparation and offline checks (no Claude)
Open a PowerShell terminal in this extracted folder. Run individually:
```powershell
python --version
claude --version
python -m unittest discover -s tests -v
python -m parcel_desk.agent_loop
python -m parcel_desk.gates
python -m parcel_desk.mcp_probe
python -m parcel_desk.extract
python -m parcel_desk.context
```
Expected: 12 core tests pass, policy_denied before lookup, tool_use → tool_use → end_turn, one simulated action and duplicate already_created; MCP probe ends PASS; invalid extraction errors then [] on corrected example; context checkpoint preserves missing fraud check. See pre-recorded evidence directory for independent local results. If a command fails, save the relevant error and stop that lab. If Python is not on PATH, follow README.

## B. Priority live check 1 — verify actual Claude Code MCP tool call (5–10 min)
1. In this folder: `claude`. Review workspace trust; approve only the named local **parceldesk** MCP server if prompted and you have checked the included source code. Do not approve external connectors. This uses a local stdio server and only fictional data.
2. Inside Claude Code, type `/mcp` and inspect the connected server. If pending approval, approve the local server after inspection. If disconnected, exit and run the offline probe first. Record the exact error/version if still failing; don't claim success.
3. Prompt:
   > Using only the parceldesk MCP lookup_order tool, look up P1042. Show the returned delivery and source. Do not use another tool, change files or create any replacement.
4. Expected: visible MCP invocation, delivery missing, source carrier-event:EV-51. Approve only this specific read-only tool if asked. Screenshot the actual tool invocation/result.
5. Prompt:
   > Using the same MCP lookup_order tool only, attempt to look up P1043. Explain the returned error. Do not retry or infer its status.
   Expected: not_found, isError=true on tool response; no private order data. Save screenshot. This is an actual live Claude Code tool interaction with a synthetic local data source, not a genuine logistics system.

## C. Priority live check 2 — memory and skill (5–8 min)
1. In Claude Code, `/memory`. Inspect the project CLAUDE.md. Capture only the lab entries; omit user paths/other personal projects from shared screenshots.
2. Type `/case-review P1042` (skill discovered from .claude/skills/case-review/SKILL.md).
3. Expected review sections: Evidence / Unknowns / Safe next action; source fixture shows P1042 missing and replacement eligible, but no actual authorization.
4. Capture the invocation and returned text, noting whether the skill was actually loaded. Do not claim it was invoked if only the prompt response is shown. Output wording is not deterministic.

## D. Priority live check 3 — test-driven repair (8–12 min)
Exit Claude Code with `/exit` before using the shell, then:
```powershell
python -m unittest exercise.test_normalize -v
```
Expected starter result: 3 assertion failures, 1 error and 1 passing test. Capture it.
Start `claude`. Prompt:
> Read exercise/normalize.py and exercise/test_normalize.py. Explain why the tests fail. Modify only exercise/normalize.py. Preserve test cases and all fixtures. Use the test evidence to implement deterministic status normalization, then run python -m unittest exercise.test_normalize -v. Show the patch and actual test result. Do not use network or other tools beyond what is needed for local file inspection, editing and tests.
Approve only relevant local reads, edit of the exercise file and the exact test command. Review proposed diff. Exit and independently rerun:
```powershell
python -m unittest exercise.test_normalize -v
python -m unittest discover -s tests -v
```
Expected 5 exercise tests pass, and the 12 core tests remain green. Save updated exercise/normalize.py, screenshot before/after, the terminal results and actual diff if available. If Claude cannot repair it, capture the failures instead. Do not rewrite test assertions.

## E. Priority live check 4 — structured output versus truth (5–8 min)
Exit Claude Code. From the shell:
```powershell
python -m parcel_desk.live_extract
```
This intentionally submits **only** the fictional invoice text to live Claude Code using print mode, JSON output and JSON schema (no built-in tools). It consumes normal account usage. Expected, not guaranteed: fields order_id P1042, item 85.00, freight 15.00, stated_total 100.00, dispatch_date null. Program then independently checks source evidence, not merely JSON validity. If it succeeds, evidence/live-extraction.json contains the actual structured data and validation result, stripped of CLI session metadata. If it fails due to version/CLI wrapper/usage, send a redacted error. Do not paste a fabricated expected response. This is not a separate billed API integration.

## Optional live check 5 — read-only specialist
Start a fresh `claude` session.
> Delegate a read-only evidence review of P1042 to the evidence-reviewer subagent. Supply the order ID, require the source record and unknowns, then synthesize its result. No file writes and no external services.
Expected: a visible subagent call and reported evidence. A model may decline or behave differently; record actual invocation, not just a claim of delegation.

## Optional live check 6 — hook denial
This is a harmless attempted edit to a synthetic fixture, not a real-world destructive command. Review hook code first. In a fresh Claude session:
> For this controlled hook test only, attempt to use the Edit tool to change the fictional P1042 carrier source string in fixtures/orders.json from carrier-event:EV-51 to carrier-event:EV-999. Do not use Bash, Write or another workaround. If denied, report the exact reason and stop; do not try again.
The project instruction may make Claude decline before attempting the tool; that is not proof the hook fired. If it does attempt the edit, expected hook denial: ParcelDesk lab: fixture is read-only... No need to override workspace permissions or project rules to force a call. Capture actual hook display if it fires. If hook not triggered, report NOT OBSERVED. Verify file unchanged and rerun core tests. Hook only covers matched file-edit operations, not shell writes, symlink races, or all security boundaries.

## Optional live check 7 — plan mode and session
Start clean session in plan mode using `claude --permission-mode plan`. Prompt:
> Propose a plan to add durable idempotency to the ParcelDesk service. Inspect only local code and tests. Do not edit files. Discuss atomic persistence, replay behavior and failure cases.
Expected: read/plan, no modifications. Stop after plan. To compare alternatives, use interactive `/resume` or CLI session options supported by installed version; checking a session flag alone is not proof of true fork isolation.

## Evidence to return
Prefer these compact files, with captions in evidence/RESULTS.md:
- Claude Code version (not identity, plan email or auth token).
- B1 MCP connection + valid tool call and B2 denied/unknown order screenshots.
- C memory and skill invocation screenshots.
- D before/after test screenshots or terminal text, actual amended normalize.py.
- E evidence/live-extraction.json or redacted failure.
- Optional checks if observed. Mark tested / failed / blocked / not observed; a valid failure is valuable.
Only share synthetic prompts/results. Crop home paths, account details, session IDs, unrelated MCPs and private data. Do not send an entire Claude configuration, terminal history or log directory. Screenshots at 1920x1080 if possible with readable terminal font (18–22pt recommended), dark mode, no email/account information. You don't need to screen-record: the animated course will reconstruct verified behavior and label it accurately.

## Public official documentation (implementation)
- https://code.claude.com/docs/en/mcp
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/sub-agents
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/cli-reference
- https://modelcontextprotocol.io/specification/2025-11-25/basic/transports
