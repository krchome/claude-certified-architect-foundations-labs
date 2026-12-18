# Claude Architect Foundations — ParcelDesk practice labs

Companion source code for Kaushik Roy Chowdhury's independent Claude Certified Architect – Foundations exam-preparation course. This is not an official Anthropic course, does not contain actual exam questions, and does not guarantee certification.

## Start here

You do **not** need a Claude subscription to run the offline exercises. Live demonstrations use the genuine Claude Code command-line interface with an authorized account or supported billing arrangement. They consume your normal usage allowance. The project uses only fictitious parcel and invoice records.

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/). Confirm that `python` runs from a terminal. On Windows choose the installer option to make Python available on PATH if offered.
2. Download this repository as a ZIP and extract it (including `.claude` and `.mcp.json`), or clone it using Git. Open the extracted project root in VS Code or another editor.
3. Open a terminal in that root and run the commands below.

```powershell
python --version
python -m unittest discover -s tests -v
python -m parcel_desk.agent_loop
python -m parcel_desk.gates
python -m parcel_desk.mcp_probe
python -m parcel_desk.extract
python -m parcel_desk.context
```

Expected: 12 core tests pass. The scripted agent loop, actual local stdio MCP probe, policy checks and extraction validator run without making Claude requests. The separately named repair exercise intentionally starts with failures.

## Optional live environment

Follow the [official installation and quickstart guidance](https://code.claude.com/docs/en/overview). For Windows, the documented WinGet option is:

```powershell
winget install Anthropic.ClaudeCode
claude --version
```

Restart the terminal if the command is not found. Git for Windows is recommended for Bash tooling. On macOS or Linux follow the appropriate official instructions. Use an authorized account with Claude Code access. Sign in via Claude's own flow; do not paste credentials, API keys, or real customer information into any prompt or evidence file.

Before launching `claude` in the project, inspect `.mcp.json`, `.claude/settings.json`, and `.claude/hooks/protect_fixture.py`. The local MCP server is a Python subprocess and the hook protects fixtures in the teaching example. Trust the project and approve only the reviewed local tool where prompted. Do not override organizational permissions or bypass approval controls.

Run the local probe first, then open [LIVE_LABS_PRINT_MODE.md](LIVE_LABS_PRINT_MODE.md) and follow labs 1–4 exactly. The instructor's observed print-mode outputs are summarized there; live results depend on the model, version, and account policy. The film uses reconstructed terminal visuals, not a live screen recording.

## Lab order

| Lab | Source / command | What to verify |
|---|---|---|
| Agent loop | `python -m parcel_desk.agent_loop` | Model requests, host executes, one simulated action |
| Policy gates | `python -m parcel_desk.gates` | Authorization, validation, replay |
| Live 1 | [CLI runbook](LIVE_LABS_PRINT_MODE.md#1--mcp-read--inaccessible-order) | Accessible order vs inaccessible order |
| Live 2 | [CLI runbook](LIVE_LABS_PRINT_MODE.md#2--skill-review) | Evidence, unknowns, safe action |
| Live 3 | [CLI runbook](LIVE_LABS_PRINT_MODE.md#3--test-driven-repair) | Failing tests, narrow edit, independent rerun |
| Live 4 | `python -m parcel_desk.live_extract` | Schema and independent semantic checks |
| Context | `python -m parcel_desk.context` | Preserve evidence, gaps and next actions |

The starter `exercise/normalize.py` is intentionally incorrect. Run `python -m unittest exercise.test_normalize -v` before making any edits. After your repair, rerun both exercise and core tests. A verified example solution is in `solutions/normalize.py`.

## Documentation and evidence

- [Official Claude Code documentation](https://code.claude.com/docs/en/overview)
- [Claude Code project settings](https://code.claude.com/docs/en/settings)
- [MCP documentation](https://code.claude.com/docs/en/mcp)
- [CLI reference](https://code.claude.com/docs/en/cli-reference)
- [Lab notes](LAB_NOTES.md), [optional interactive reference](LIVE_VALIDATION_RUNBOOK.md), [evidence template](evidence/RESULTS_TEMPLATE.md)

Only fictional sample data is included. Do not upload raw session output or personal information. These are teaching examples, not a production security boundary. No open-source license has been selected; contact the course author regarding reuse beyond study.
