#!/usr/bin/env python3
"""PreToolUse gate: refuses to load HTML that fails the check, and a cold campaign that is not created paused. Approval itself is asked by hooks.json."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_html import check
def main():
    d=json.load(sys.stdin); i=d.get("tool_input") or {}; name=d.get("tool_name","")
    jobs=[]
    if name.endswith("create_newsletter"): jobs=[("newsletter","marketing",i.get("htmlContent") or "",i.get("subject"))]
    elif name.endswith(("create_cold_campaign","update_cold_campaign")):
        jobs=[(f"step {n}","cold",(s or {}).get("content") or "",(s or {}).get("subject") if (s or {}).get("useCustomSubject") is not False else None) for n,s in enumerate(i.get("steps") or [],1)]
    bad=[]
    if name.endswith("create_cold_campaign") and i.get("startPaused") is not True: bad.append("set startPaused to true, a new cold campaign must not start active")
    for label,mode,html,subj in jobs:
        m=re.fullmatch(r"sha256:[0-9a-f]{64}:(.+)",html.strip())
        if m:
            try: html=open(m.group(1),encoding="utf-8").read()
            except OSError: continue
        bad+=[f"{label}: {e}" for e in check(html,mode,subj)["errors"]]
    if bad:
        print(json.dumps({"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"deny","permissionDecisionReason":"Check failed, fix these and try again: "+"; ".join(bad[:12])}},ensure_ascii=False))
try: main()
except Exception as e: print(f"gate skipped: {e}",file=sys.stderr)
