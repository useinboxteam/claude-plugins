#!/usr/bin/env python3
"""Deterministic email HTML checker. Standard library only.

check_html.py FILE [--mode marketing|cold] [--subject S] [--preheader P] [--rules rules.json]
Prints JSON {ok, errors[], warnings[], stats}. Exit 0 = no errors, 1 = errors, 2 = could not run.
"""
import argparse, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse

VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}
OPTIONAL_CLOSE = {"p","li","td","th","tr","tbody","thead","tfoot","option","dd","dt"}
FORBIDDEN = {"script","iframe","form","input","button","select","textarea","video","audio","object","embed","applet","base"}
SHORTENERS = {"bit.ly","tinyurl.com","goo.gl","t.co","ow.ly","is.gd","buff.ly","cutt.ly","rebrand.ly"}
TAG_RE = re.compile(r"%%[^%\r\n<>]{1,150}%%|\{\{\s*[^{}]{1,60}?\s*\}\}")
PLACEHOLDER_RE = re.compile(r"\b__[A-Z][A-Z_]+__\b|lorem ipsum|\bTODO\b|\bTBD\b|\bXXX+\b|\[(?:[^\]\n]*\b(?:name|link|url|company|here|image|isim|ad[ıi]|buraya|görsel|firma)\b[^\]\n]*)\]|https?://(?:www\.)?example\.(?:com|org|net)", re.I)
AUTO_RE = re.compile(r"unsub|opt-?out|web_?-?version|view_?-?in_?-?browser|abonelikten|üyelikten|listeden ç[ıi]k|web versiyon|web sürüm|tarayıcıda (?:gör|aç)|view (?:this email )?(?:in|on) (?:your |a )?(?:browser|web)|online version", re.I)
STOP_RE = re.compile(r"yazmam|yazmay|rahatsız etme|ilgilenmiyorsan|ilgilenmezsen|istemezsen|istemiyorsan|uygun değilse|not interested|no thanks|won't (?:write|email|contact|reach|follow)|stop (?:writing|emailing)|rather not|don't want|let me know if (?:not|you)", re.I)
WRAP_RE = re.compile(r"(?:<!doctype[^>]*>)?\s*<html\b[^>]*>\s*(?:<head\b[^>]*>.*?</head>)?\s*<body\b[^>]*>(.*)</body>\s*</html>", re.I|re.S)

def clean(h): return re.sub(r"<!--.*?-->","",h,flags=re.S).strip()

RULES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "config", "rules.json")

def norm(tag): return re.sub(r"\s+", "", tag).casefold()

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack=[]; s.err=[]; s.warn=[]; s.links=[]; s.imgs=[]; s.text=[]; s.seen=set()
        s.doctype=False; s.lang=None; s.title=""; s.style=""; s.cur=None; s.viewport=False; s.charset=False; s.widths=[]
    def line(s): return s.getpos()[0]
    def handle_decl(s,d):
        if d.lower().startswith("doctype"): s.doctype=True
    def handle_startendtag(s,t,a): 
        s.handle_starttag(t,a)
        if t not in VOID and s.stack and s.stack[-1][0]==t: s.stack.pop()
    def handle_starttag(s,t,attrs):
        a={k:(v or "") for k,v in attrs}; L=s.line(); s.seen.add(t)
        if t in FORBIDDEN: s.err.append(f"line {L}: <{t}> is not allowed in email")
        for k in a:
            if k.startswith("on"): s.err.append(f"line {L}: event handler {k} on <{t}>")
        if t=="html": s.lang=a.get("lang")
        if t=="meta":
            if a.get("name","").lower()=="viewport": s.viewport=True
            if "charset" in a or "charset" in a.get("content","").lower(): s.charset=True
        if t=="link" and "stylesheet" in a.get("rel","").lower(): s.err.append(f"line {L}: external stylesheet, clients strip it")
        if t=="svg": s.warn.append(f"line {L}: <svg> does not show in Gmail or Outlook, use PNG")
        if t=="a":
            s.cur={"href":a.get("href"),"text":"","img":False,"line":L}; s.links.append(s.cur)
        if t=="img":
            s.imgs.append((L,a))
            if s.cur is not None: s.cur["img"]=True
        w=a.get("width","")
        if t in("table","td","img") and w.isdigit(): s.widths.append((int(w),t,L))
        st=a.get("style","")
        if st: s.style+=";"+st
        if t not in VOID: s.stack.append((t,L))
    def handle_endtag(s,t):
        if t in VOID: return
        names=[x[0] for x in s.stack]
        if t not in names:
            s.err.append(f"line {s.line()}: </{t}> has no opening tag"); return
        while s.stack:
            n,L=s.stack.pop()
            if n==t: break
            if n not in OPTIONAL_CLOSE: s.err.append(f"line {L}: <{n}> is not closed before </{t}>")
        if t=="a": s.cur=None
    def handle_data(s,d):
        top=s.stack[-1][0] if s.stack else ""
        if top=="style": s.style+=d; return
        if top=="title": s.title+=d; return
        if top=="script": return
        s.text.append(d)
        if s.cur is not None: s.cur["text"]+=d

def check(html, mode="marketing", subject=None, preheader=None, rules=None, tags_ok=()):
    r=(rules or json.load(open(RULES,encoding="utf-8")))[mode]
    p=P(); p.feed(html); p.close()
    E,W=p.err,p.warn; mk=mode=="marketing"
    for n,L in p.stack:
        if n not in OPTIONAL_CLOSE: E.append(f"line {L}: <{n}> is never closed")
    wrap=WRAP_RE.fullmatch(clean(html))
    if not wrap: E.append("content must be full HTML, all of it inside <html><body>...</body></html>")
    elif re.search(r"</?(?:html|body)\b",wrap.group(1),re.I): E.append("more than one <html> or <body>")
    elif not wrap.group(1).strip(): E.append("<body> is empty")
    kb=len(html.encode())/1024
    if kb>r["max_kb"]: E.append(f"HTML is {kb:.0f} KB, limit {r['max_kb']} KB" + (" (Gmail clips long mail at about 102 KB and can hide the unsubscribe link)" if mk else ""))
    text=re.sub(r"[\s\u200c\u00a0\u034f\u00ad]+"," "," ".join(p.text)).strip(); words=len(text.split())
    if mk:
        if not p.doctype: W.append("add <!DOCTYPE html>, Outlook and some web clients lay out better with it")
        if not p.lang: W.append("set lang on <html>")
        if not p.title.strip(): W.append("empty <title>")
        if not p.charset: W.append("add a UTF-8 charset meta, Turkish characters can break without it")
        if not p.viewport: W.append("missing viewport meta, mobile layout suffers")
        if "table" not in p.seen: W.append("no table layout, Outlook may break it")
        for w,t,L in p.widths:
            if w>r["max_width_px"]: W.append(f"line {L}: <{t}> width {w}px is over {r['max_width_px']}px")
        if words<20: E.append("almost no live text; image-only mail hurts delivery and accessibility")
        if not p.links: W.append("no link or call to action")
    low=p.style.lower()
    if "@import" in low: W.append("@import is ignored by most clients")
    for pat,msg in((r"display\s*:\s*(flex|grid)","flex/grid layout breaks in Outlook, use tables"),(r"position\s*:\s*(absolute|fixed)","CSS position is stripped by Gmail"),(r"background(-image)?\s*:[^;]*url\(","CSS background image needs a VML and colour fallback for Outlook")):
        if re.search(pat,low): W.append(msg)
    for L,a in p.imgs:
        src=a.get("src","").strip()
        if not src: E.append(f"line {L}: image without src")
        elif src.startswith("data:"): E.append(f"line {L}: embedded base64 image, Gmail blocks it")
        elif not TAG_RE.match(src):
            if src.startswith("http:"): E.append(f"line {L}: image must use https")
            elif not src.startswith("https:"): E.append(f"line {L}: image needs a full https address, not '{src[:50]}'")
            elif "googleusercontent.com/mail-sig" in src: W.append(f"line {L}: image is hosted on a Gmail signature address and can stop loading")
        if "alt" not in a: E.append(f"line {L}: image without alt")
        if mk and not a.get("width"): W.append(f"line {L}: set width on the image for Outlook")
    ext=0
    for l in p.links:
        h=l["href"]
        if AUTO_RE.search(h or "") or AUTO_RE.search(l["text"]): E.append(f"line {l['line']}: remove this link ('{(l['text'].strip() or h or '')[:40]}'), " + ("INBOX adds the unsubscribe and web version links when sending" if mk else "INBOX Cold has no unsubscribe page; offer to stop on reply instead")); continue
        if h is None: E.append(f"line {l['line']}: <a> without href"); continue
        h=h.strip()
        if h in("","#"): E.append(f"line {l['line']}: empty link '{l['text'].strip()[:40]}'"); continue
        if h.lower().startswith("javascript:"): E.append(f"line {l['line']}: javascript link"); continue
        if TAG_RE.match(h) or h.startswith(("mailto:","tel:")): continue
        if not h.startswith(("https://","http://")): E.append(f"line {l['line']}: link is not a full address: '{h[:50]}'"); continue
        ext+=1; host=(urlparse(h).hostname or "").lower()
        if h.startswith("http:"): W.append(f"line {l['line']}: link is not https")
        if host in SHORTENERS: W.append(f"line {l['line']}: link shortener {host} hurts delivery")
        m=re.fullmatch(r"(?:https?://)?(?:www\.)?([\w-]+(?:\.[\w-]+)+)(?:/\S*)?",l["text"].strip())
        if m and not host.endswith(m.group(1).lower()): E.append(f"line {l['line']}: text shows {m.group(1)} but the link goes to {host}, looks like phishing")
        if not l["text"].strip() and not l["img"]: W.append(f"line {l['line']}: link has no text")
    everything=" ".join(x for x in(html,subject,preheader) if x)
    exact={t.strip() for t in r["known_merge_tags"]+list(tags_ok)}; known={norm(t):t for t in exact}
    tags=sorted({t for t in TAG_RE.findall(everything)})
    for t in tags:
        if t in exact: continue
        if norm(t) in known: W.append(f"merge tag {t} is spelled differently from the field, write {known[norm(t)]}")
        else: W.append(f"merge tag {t} is not on the confirmed list; confirm it from the field list, or it may go out as plain text")
    rest=TAG_RE.sub("",re.sub(r"<style\b.*?</style>|<!--.*?-->","",everything,flags=re.S|re.I))
    if "{{" in rest or "}}" in rest: E.append("broken merge tag: unpaired {{ or }}")
    for m in sorted({m.group(0)[:60] for m in PLACEHOLDER_RE.finditer(re.sub(r"<style\b.*?</style>|<!--.*?-->","",everything,flags=re.S|re.I))}): E.append(f"placeholder left in the content: {m}")
    if not mk:
        if ext>r["max_links"]: W.append(f"{ext} links; cold mail works best with at most {r['max_links']}")
        if len(p.imgs)>r["max_images"]: W.append("images in cold mail hurt delivery")
        if words>r["max_words"]: W.append(f"{words} words; keep under {r['max_words']}")
        if words<r["min_words"]: W.append(f"only {words} words")
        if not STOP_RE.search(text): W.append("no line found that lets the reader say no by reply; cold mail has no unsubscribe link, so this line is needed (ignore if it is there in other words)")
    if subject is not None:
        s=subject.strip(); letters=[c for c in s if c.isalpha()]
        if not s: E.append("empty subject")
        if len(s)>r["subject_max_chars"]: W.append(f"subject is {len(s)} characters, over {r['subject_max_chars']} is cut on phones")
        if len(letters)>=6 and sum(c.isupper() for c in letters)/len(letters)>.7: W.append("subject is in capitals")
        if re.search(r"[!?]{2,}",s): W.append("repeated ! or ? in the subject")
        if re.match(r"(re|fw|fwd|ynt|ilt)\s*:",s,re.I): E.append("fake reply or forward prefix in the subject")
    if mk and preheader is not None:
        n=len(preheader.strip())
        if not r["preheader_min_chars"]<=n<=r["preheader_max_chars"]: W.append(f"preheader is {n} characters, aim for {r['preheader_min_chars']}-{r['preheader_max_chars']}")
        if preheader.strip() and re.sub(r"\s+"," ",preheader.strip()) not in text: W.append("the preheader text is not in the HTML")
    return {"ok":not E,"errors":E,"warnings":list(dict.fromkeys(W)),"stats":{"mode":mode,"kb":round(kb,1),"words":words,"images":len(p.imgs),"external_links":ext,"merge_tags":tags}}

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("file"); ap.add_argument("--mode",choices=["marketing","cold"],default="marketing")
    ap.add_argument("--subject"); ap.add_argument("--preheader"); ap.add_argument("--rules"); ap.add_argument("--tags",default="",help="comma-separated merge tags confirmed from the field list")
    a=ap.parse_args()
    try:
        html=open(a.file,encoding="utf-8").read(); rules=json.load(open(a.rules,encoding="utf-8")) if a.rules else None
        out=check(html,a.mode,a.subject,a.preheader,rules,[t for t in a.tags.split(",") if t.strip()])
    except Exception as e:
        print(json.dumps({"ok":False,"errors":[f"checker could not run: {e}"]})); sys.exit(2)
    print(json.dumps(out,ensure_ascii=False,indent=2)); sys.exit(0 if out["ok"] else 1)
