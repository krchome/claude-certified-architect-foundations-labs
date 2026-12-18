# ParcelDesk practical labs — CCAR-F expanded edition
These original teaching labs use fictional records, a fixed demo customer, and in-memory state. No actual shipments, customers or payments. Python 3.10+; no packages are required for the offline checks. Live checks require authorized access to Claude Code and consume the normal account allowance. No direct API key is needed for the demonstrated CLI approach.

## Quick start (Windows PowerShell or Command Prompt)
Open the extracted project folder itself in VS Code. Keep the hidden .claude directory and .mcp.json.
Run each command in its terminal:
```
python --version
claude --version
python -m unittest discover -s tests -v
python -m parcel_desk.agent_loop
python -m parcel_desk.gates
python -m parcel_desk.mcp_probe
python -m parcel_desk.extract
python -m parcel_desk.context
```
The core suite should pass all 12 tests. The MCP probe is an actual local stdio exchange, not a Claude call. The agent loop uses a scripted mock. Run the four live checks following LIVE_LABS_PRINT_MODE.md. The separate exercise has deliberate failures before repair. Do not replace its starter until you have examined the failures. The supplied solution is in solutions/normalize.py; the core and exercise test suites passed independently with it.

The interactive runbook is a reference rehearsal for optional checks and includes items not observed in the submitted live evidence. In particular, the interactive /mcp connection screen, /memory listing, separately captured subagent execution and live hook dispatch were not demonstrated. Inspect the code and permission requests; do not bypass access controls. The minimal MCP server and local policy are educational, not a production security system.
