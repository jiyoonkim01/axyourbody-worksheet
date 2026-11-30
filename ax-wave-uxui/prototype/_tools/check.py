"""Prototype polish checker.  Usage: python3 -I _tools/check.py [screen_id ...]

Prints per-screen findings and one summary line:
  CHECK SUMMARY: emoji=0 emdash=0 buzz=0 english=0 unwired=0 implied=0 flow_missing=0 numbers_added=0 build_stale=0
Exit code 0 only when every count is 0.
"""
import re, sys, pathlib, subprocess
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCREENS = ["s01","s02","s03","s04","s05_1","s05_2","s06","s07","s08","s09","s10","s11","x02","x03","x04","x05"]

# Representative flow: each screen must contain at least one element with data-goto="<target>".
FLOW = {
  "s01":"s02", "s02":"s03", "s03":"s04", "s04":"s05_1", "s05_1":"s06", "s05_2":"s06",
  "s06":"s01", "s07":"s09", "s08":"s07", "s09":"s10", "s10":"s09", "s11":"s01",
  "x02":"s08", "x03":"s05_1", "x04":"s10", "x05":"s01",
}
BUZZ = ["스마트한","새로운 경험","한 단계 높은","손쉽게","혁신","완벽한","최적의","Seamless","Elevate","Empower","Unlock","Robust","Cutting-edge","Next-level"]
ENGLISH_OK = {"AX YOUR BODY","kg","KG","%","x","AM","PM"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⭕️]")
NUM = re.compile(r"\d+(?:[.:]\d+)?")
INTERACTIVE = {"button","a","select","textarea","input"}
HANDLER_ATTRS = ("onclick","onchange","oninput","onsubmit","data-goto","data-path","data-action")
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","param","source","track","wbr"}

class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.stack=[]; s.texts=[]; s.scripts=[]; s.els=[]; s.skip=0; s.inscript=False
    def handle_starttag(s, tag, attrs):
        a=dict(attrs); cls=a.get("class") or ""
        if tag in ("script","style"): s.inscript = tag=="script"; s.skip+=1
        if "material-symbols" in cls and tag not in VOID: s.skip+=1; s.stack.append((tag,True,a)); return
        if tag not in VOID: s.stack.append((tag,False,a))
        s.els.append((tag,a,[t for t,_,_ in s.stack[:-1]] if tag not in VOID else [t for t,_,_ in s.stack], [x for _,_,x in s.stack[:-1]] if tag not in VOID else [x for _,_,x in s.stack]))
    def handle_endtag(s, tag):
        if tag in ("script","style"): s.skip=max(0,s.skip-1); s.inscript=False
        for i in range(len(s.stack)-1,-1,-1):
            if s.stack[i][0]==tag:
                if s.stack[i][1]: s.skip=max(0,s.skip-1)
                del s.stack[i:]; break
    def handle_data(s, d):
        if s.inscript: s.scripts.append(d); return
        if s.skip: return
        t=d.strip()
        if t: s.texts.append(t)

def parse(path):
    p=P(); p.feed(path.read_text()); return p

def wired(tag,a,ancestors_attrs,script):
    if any(k in a for k in HANDLER_ATTRS): return True
    if a.get("type") in ("submit","reset"): return True
    if tag in ("textarea",) or (tag=="input" and a.get("type","text") in ("text","number","search","email","tel","time","date")): return True
    if a.get("id") and re.search(r"['\"#]%s['\"\]]" % re.escape(a["id"]), script): return True
    for c in (a.get("class") or "").split():
        if re.search(r"\.%s(?![\w-])" % re.escape(c), script) and len(c)>2: return True
    if a.get("name") and re.search(r"name=[\\'\"]?%s" % re.escape(a["name"]), script): return True
    for anc in ancestors_attrs:  # delegated handler on an ancestor
        if any(k in anc for k in HANDLER_ATTRS): return True
        if anc.get("id") and re.search(r"['\"#]%s['\"\]]" % re.escape(anc["id"]), script) : return True
    return False

def check(sid):
    p=parse(ROOT/sid/"code.html"); script="\n".join(p.scripts); text=p.texts
    r={}
    r["emoji"]=[t for t in text if EMOJI.search(t)]
    r["emdash"]=[t for t in text if "—" in t]
    r["buzz"]=[t for t in text if any(b.lower() in t.lower() for b in BUZZ)]
    r["english"]=[t for t in text if re.fullmatch(r"[A-Za-z][A-Za-z0-9 .,&'/·:-]{3,}", t) and t not in ENGLISH_OK]
    unwired=[]; implied=[]
    for tag,a,anc_tags,anc_attrs in p.els:
        if tag=="input" and a.get("type")=="hidden": continue
        label=(a.get("aria-label") or a.get("id") or a.get("placeholder") or a.get("class","")[:40])
        if tag in INTERACTIVE or a.get("role")=="button":
            if tag=="a" and a.get("href") not in (None,"#","") and not a.get("href","").startswith("javascript"): continue
            if not wired(tag,a,anc_attrs,script): unwired.append(f"<{tag}> {label}")
        elif ("cursor-pointer" in (a.get("class") or "")) and not any(t in INTERACTIVE or t=="label" for t in anc_tags) and tag!="label":
            if not wired(tag,a,anc_attrs,script): implied.append(f"<{tag}> {label}")
    r["unwired"]=unwired; r["implied"]=implied
    src=(ROOT/sid/"code.html").read_text()
    gotos=set(re.findall(r'data-goto="([^"]+)"', src))
    r["flow_missing"]=[] if FLOW[sid] in gotos else [f"no data-goto=\"{FLOW[sid]}\""]
    r["flow_missing"]+= [f"bad target {g}" for g in gotos if g not in SCREENS]
    base=ROOT/"_baseline"/sid/"code.html"
    if base.exists():
        before=set(NUM.findall(" ".join(parse(base).texts))); after=set(NUM.findall(" ".join(text)))
        r["numbers_added"]=sorted(after-before)
    else: r["numbers_added"]=["(no baseline)"]
    return r

KEYS=["emoji","emdash","buzz","english","unwired","implied","flow_missing","numbers_added"]
def main():
    ids=[a for a in sys.argv[1:] if a in SCREENS] or SCREENS
    tot={k:0 for k in KEYS}
    for sid in ids:
        r=check(sid)
        line=" ".join(f"{k}={len(r[k])}" for k in KEYS)
        print(f"[{sid}] {line}")
        for k in KEYS:
            for item in r[k][:12]: print(f"    {k}: {item}")
            if len(r[k])>12: print(f"    {k}: ... {len(r[k])-12} more")
        for k in KEYS: tot[k]+=len(r[k])
    out=subprocess.run([sys.executable,"-I",str(ROOT/"_tools"/"build.py"),"--stdout-check"],capture_output=True,text=True).stdout
    stale=int(out.strip().split()[-1]) if out.strip() else 1
    print("CHECK SUMMARY: "+" ".join(f"{k}={tot[k]}" for k in KEYS)+f" build_stale={stale}")
    sys.exit(0 if sum(tot.values())+stale==0 else 1)

if __name__=="__main__": main()
