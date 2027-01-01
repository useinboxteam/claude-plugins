#!/usr/bin/env python3
"""Finds send days and hours from INBOX history. Standard library only.

send_time.py campaigns.json --tz Europe/Istanbul [--min-recipients 200] [--months 18] [--now YYYY-MM-DD]
Input: raw get_campaigns result (or several files). Only finished newsletters count.
"""
import argparse, json
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
DAYS=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
def parse(t): return datetime.fromisoformat(t.replace("Z","+00:00").split(".")[0]+("+00:00" if "." in t else "")).astimezone(timezone.utc) if t else None
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("files",nargs="+"); ap.add_argument("--tz",required=True)
    ap.add_argument("--min-recipients",type=int,default=200); ap.add_argument("--months",type=int,default=18); ap.add_argument("--now")
    a=ap.parse_args(); tz=ZoneInfo(a.tz)
    now=datetime.fromisoformat(a.now).replace(tzinfo=timezone.utc) if a.now else datetime.now(timezone.utc)
    items={}
    for f in a.files:
        d=json.load(open(f,encoding="utf-8")); d=d.get("resultObject",d) if isinstance(d,dict) else d
        for c in (d.get("items",[]) if isinstance(d,dict) else d): items[c["id"]]=c
    used=[]; skipped=defaultdict(int)
    for c in items.values():
        t=parse(c.get("plannedTime"))
        if c.get("campaignType")!="Newsletter": skipped["not a newsletter"]+=1
        elif c.get("status")!="Done": skipped["not finished"]+=1
        elif c.get("totalRecipients",0)<a.min_recipients: skipped["too few recipients (tests)"]+=1
        elif not t or t<now-timedelta(days=30.4*a.months): skipped["too old"]+=1
        else: used.append((c,t.astimezone(tz)))
    def group(key):
        g=defaultdict(list)
        for c,t in used: g[key(t)].append(c)
        out=[]
        for k,cs in g.items():
            n=sum(c["totalRecipients"]*(1-c.get("bounce",0)/100) for c in cs)
            out.append({"slot":k,"campaigns":len(cs),"delivered":round(n),**{m+"_rate":round(sum(c.get(m,0)*c["totalRecipients"]*(1-c.get("bounce",0)/100) for c in cs)/n,2) if n else 0 for m in("open","click")}})
        return sorted(out,key=lambda x:(-x["click_rate"],-x["open_rate"]))
    day=group(lambda t:DAYS[t.weekday()]); hour=group(lambda t:f"{t.hour//3*3:02d}:00-{t.hour//3*3+3:02d}:00")
    n=len(used); solid=[x for x in day if x["campaigns"]>=3]
    conf="none" if n<4 else "low" if n<12 or len(solid)<2 else "medium" if n<30 or len(solid)<3 else "high"
    T=sum(c["totalRecipients"] for c,_ in used) or 1
    print(json.dumps({"timezone":a.tz,"campaigns_used":n,"skipped":dict(skipped),"confidence":conf,
      "meaning":{"none":"Not enough history. Do not claim a best day; suggest a test plan.","low":"A hint only. Suggest a test plan and say the data is thin.","medium":"Usable, name the evidence. Prefer slots with 3+ campaigns.","high":"Reliable for days with 3+ campaigns."}[conf],
      "average":{m:round(sum(c.get(m,0)*c["totalRecipients"] for c,_ in used)/T,2) for m in("open","click","bounce","unsubscribe","spam")},
      "by_day":day,"by_hour":hour,
      "campaigns":[{"sent":t.strftime("%Y-%m-%d %a %H:%M"),"subject":c["subject"],"recipients":c["totalRecipients"],"open":round(c.get("open",0),1),"click":round(c.get("click",0),1),"bounce":round(c.get("bounce",0),1)} for c,t in sorted(used,key=lambda x:x[1],reverse=True)[:20]]},ensure_ascii=False,indent=2))
main()
