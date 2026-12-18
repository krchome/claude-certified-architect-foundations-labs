"""Optional live Claude Code CLI check. Run only with authorized Claude access.
Uses the local synthetic invoice as prompt text; no API key is required by this script.
Actual Claude CLI authentication/usage requirements still apply. Review evidence before sharing.
"""
import json, shutil, subprocess, sys
from pathlib import Path
from .extract import validate, SOURCE

ROOT=Path(__file__).resolve().parents[1]
def main():
    cli=shutil.which("claude")
    if not cli:
        print("Claude CLI not on PATH. Run claude --version first.",file=sys.stderr); return 2
    schema=json.dumps(json.loads((ROOT/"fixtures/invoice_schema.json").read_text(encoding="utf-8")),separators=(",",":"))
    prompt=("Extract the following fictional invoice into the supplied JSON schema. "
            "Keep amounts as two-decimal strings. Use null for missing dispatch date. "
            "Use only the source below; do not use tools or read files.\n\n"+SOURCE)
    args=[cli,"-p",prompt,"--output-format","json","--json-schema",schema,"--max-turns","3","--tools",""]
    print("Submitting only the fictional invoice to authorized Claude Code. This consumes plan usage.",flush=True)
    try:
        p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=180)
    except (OSError,subprocess.TimeoutExpired) as e:
        print("CLI did not complete:",type(e).__name__,file=sys.stderr); return 2
    if p.returncode:
        print("CLI returned",p.returncode,"; inspect error locally, redact before sharing.")
        print(p.stderr[:1500]); return 2
    try:
        envelope=json.loads(p.stdout)
        data=envelope["structured_output"]
        if isinstance(data,str): data=json.loads(data)
    except (ValueError,KeyError,TypeError):
        print("No parseable structured_output field; inspect CLI result locally; do not treat as success.")
        return 2
    problems=validate(data)
    evidence={"structured_output":data,"semantic_validation_errors":problems,"passed":not problems}
    (ROOT/"evidence").mkdir(exist_ok=True)
    (ROOT/"evidence/live-extraction.json").write_text(json.dumps(evidence,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(evidence,indent=2))
    return int(bool(problems))

if __name__=="__main__": sys.exit(main())
