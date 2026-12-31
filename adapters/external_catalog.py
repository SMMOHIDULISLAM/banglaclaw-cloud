"""Local catalog discovery and bounded external-tool plans. No external execution."""
import argparse
import ipaddress
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]/"third-party"
NAMES={
"external-catalog-search":"Search the full Firecrawl catalog and Hermes reference inventory by name, category, or description.",
"external-catalog-detail":"Retrieve one exact namespaced catalog entry and its pinned source; not executable.",
"firecrawl-local-scrape":"Plan a local, public webpage scrape with cloud fallback disabled.",
"firecrawl-local-map":"Plan discovery of public website URLs using Firecrawl Local.",
"firecrawl-local-crawl":"Plan bounded site crawling with explicit local output and cloud fallback disabled.",
"firecrawl-local-batch":"Plan a small list of public-page scrapes with no cloud fallback.",
"firecrawl-cloud-plan":"Prepare a cloud capability request preview with cost and permission review.",
"mineru":"Plan local document conversion, OCR or Doclib reading with page and block citation guidance.",
"hermes-local-setup":"Prepare Hermes configuration and local Bangla Claw MCP setup without installing or migrating secrets."
}

def _keys(p,allowed,required=()):
    if set(p)-set(allowed) or not set(required)<=set(p): raise ValueError("invalid or missing arguments")
def _text(v,limit=500):
    if not isinstance(v,str) or not v.strip() or len(v)>limit or any(ord(c)<32 for c in v): raise ValueError("invalid text")
    return v.strip()
def _integer(v,lo,hi):
    if type(v) is not int or not lo<=v<=hi: raise ValueError("integer out of range")
    return v
def _catalog(provider):
    if provider not in ("all","firecrawl","hermes"): raise ValueError("invalid provider")
    paths={"firecrawl":"firecrawl-catalog","hermes":"hermes-catalog"}
    result=[]
    for key,val in paths.items():
        if provider not in ("all",key):continue
        rows=json.loads((ROOT/val/"manifest.json").read_text(encoding="utf-8"))["skills"]
        result.extend({"provider":key,**r} for r in rows)
    return result

def _search(p):
    _keys(p,("query","provider","offset","limit","category"))
    q=_text(p.get("query","*"),200).casefold()
    provider=p.get("provider","all")
    category=p.get("category")
    if category is not None: category=_text(category,100).casefold()
    limit=_integer(p.get("limit",20),1,50); offset=_integer(p.get("offset",0),0,100000)
    rows=[r for r in _catalog(provider) if (category is None or category in r["category"].casefold()) and (q=="*" or q in (r["name"]+" "+r["category"]+" "+r.get("description","")).casefold())]
    rows=sorted(rows,key=lambda r:r["id"])
    return {"total":len(rows),"offset":offset,"next_offset":offset+limit if offset+limit<len(rows) else None,"results":rows[offset:offset+limit],"executed":False}

def _detail(p):
    _keys(p,("id",),("id",));ident=_text(p["id"],300)
    row=next((r for r in _catalog("all") if r["id"]==ident),None)
    if not row: raise ValueError("unknown catalog entry")
    return {"record":row,"executed":False,"note":"Reference metadata only. Review upstream skill, license, dependencies, costs, and permissions before enabling."}

def _url(v):
    v=_text(v,2000)
    parsed=urlsplit(v)
    host=parsed.hostname
    if parsed.scheme!="https" or not host or parsed.username or parsed.password or parsed.fragment or (parsed.port not in (None,443)): raise ValueError("use a public HTTPS URL without credentials, fragment or custom port")
    try:
        ipaddress.ip_address(host)
    except ValueError: pass
    else: raise ValueError("literal IP URLs are not supported")
    if not re.fullmatch(r"(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}",host) or host.lower().endswith((".local",".internal",".localhost",".test",".invalid")):
        raise ValueError("use a public DNS host")
    return v

def _file(v):
    v=_text(v,180)
    if v.startswith(("-",".")) or v.endswith((" ",".")) or any(c in v for c in '/\\:<>"|?*'): raise ValueError("use a simple filename")
    if v.split(".")[0].upper() in {"CON","PRN","AUX","NUL",*(f"COM{i}" for i in range(1,10)),*(f"LPT{i}" for i in range(1,10))}: raise ValueError("reserved filename")
    return v

def _result(name,steps,**extra):
    return {"skill":name,"mode":"plan_only","executed":False,"approval_required":True,"steps":steps,**extra}
def _local(name,p):
    if name=="firecrawl-local-batch":
        _keys(p,("urls",),("urls",))
        urls=p["urls"]
        if not isinstance(urls,list) or not 1<=len(urls)<=10: raise ValueError("1–10 URLs required")
        urls=[_url(x) for x in urls]
        if len(set(urls))!=len(urls): raise ValueError("duplicate URLs")
        steps=[["firecrawl-local","scrape",u,"--markdown"] for u in urls]
    else:
        _keys(p,("url","limit") if name=="firecrawl-local-crawl" else ("url",),("url",))
        url=_url(p["url"])
        if name=="firecrawl-local-crawl":
            limit=_integer(p.get("limit",10),1,25)
            steps=[["firecrawl-local","crawl",url,"--limit",str(limit),"--out","OPERATOR_CHOSEN_NEW_OUTPUT_DIR"]]
        elif name=="firecrawl-local-map": steps=[["firecrawl-local","map",url]]
        else: steps=[["firecrawl-local","scrape",url,"--markdown"]]
    return _result(name,steps,environment={"FIRECRAWL_CLOUD":"off"},note="Operator-run only. Check robots.txt, authorization, redirects, DNS and network policy; public URL syntax is not SSRF protection. No automatic cloud fallback or network request by this handler.")

def _cloud(p):
    _keys(p,("operation","query","url","purpose","limit"),("operation",))
    op=p["operation"]
    if op not in ("search","scrape","crawl","map","batch-scrape","agent","interact","monitor","parse","research-index","developer-index","alexandria"):
        raise ValueError("unsupported cloud capability")
    for key in ("query","purpose"):
        if key in p: _text(p[key],500)
    if "url" in p: _url(p["url"])
    if "limit" in p: _integer(p["limit"],1,25)
    return _result("firecrawl-cloud-plan",[],operation=op,request_preview={k:v for k,v in p.items() if k!="operation"},cost_review_required=True,note="Check current API contract, data permissions and estimated credits before any Cloud, provider or browser action. No credentials, request execution, automatic feedback, signup or payments.")

def _miner(p):
    _keys(p,("operation","input","output","format","tier","pages","query","locator"),("operation",))
    op=p["operation"]
    if op=="convert":
        _keys(p,("operation","input","output","format","tier","pages"),("operation","input","output"))
        src,dest=_file(p["input"]),_file(p["output"])
        ext=Path(src).suffix.lower()
        native={".doc",".docx",".xls",".xlsx",".ppt",".pptx",".wps",".et",".dps",".odt",".ods",".odp",".pages",".numbers",".key",".rtf",".csv",".tsv",".tex",".latex",".epub",".ofd",".html",".mhtml"}
        raster={".pdf",".png",".jpg",".jpeg",".webp",".tif",".tiff",".bmp"}
        if ext not in native|raster: raise ValueError("unsupported document extension")
        fmt=p.get("format","markdown"); suffix={"markdown":".md","middle_json":".json","zip":".zip"}
        if fmt not in suffix or Path(dest).suffix.lower()!=suffix[fmt] or src.casefold()==dest.casefold():raise ValueError("output extension does not match format")
        command=["mineru-kit","parse",src]
        if fmt!="markdown":command+=["-f",fmt]
        if "tier" in p:
            if ext not in raster or p["tier"] not in ("flash","basic","standard","advanced"):raise ValueError("tier is PDF/image-only")
            command+=["--tier",p["tier"]]
        if "pages" in p:
            pages=_text(p["pages"],80)
            if ext!=".pdf" or not re.fullmatch(r"all|[1-9][0-9]{0,4}(?:-[1-9][0-9]{0,4})?(?:,[1-9][0-9]{0,4}(?:-[1-9][0-9]{0,4})?)*",pages):raise ValueError("PDF pages must be one-based ranges or all")
            for part in pages.split(","):
                if "-" in part and int(part.split("-")[0])>int(part.split("-")[1]):raise ValueError("range reversed")
            command+=["--pages",pages]
        command+=["-o",dest]
    elif op=="read":
        _keys(p,("operation","input"),("operation","input"));command=["mineru","parse",_file(p["input"]),"--json"]
    elif op=="cached-read":
        _keys(p,("operation","locator"),("operation","locator"));loc=_text(p["locator"],250)
        if not loc.startswith("doc:") or not re.fullmatch(r"[A-Za-z0-9:/._-]+",loc):raise ValueError("use a returned Doclib locator")
        command=["mineru","read",loc,"--json"]
    elif op=="search":
        _keys(p,("operation","query"),("operation","query"));q=_text(p["query"],250)
        if q.startswith("-"):raise ValueError("invalid query")
        command=["mineru","search",q,"--json"]
    elif op=="status":
        _keys(p,("operation",),("operation",));command=["mineru","server","status","--json"]
    else:raise ValueError("unsupported MinerU operation")
    return _result("mineru",[command],note="Local operator only. Confirm local models/server, no remote-enabled parsing rules, model download permission, no overwrite, and review OCR/tables/formulas against original pages. Read continuation cursors and preserve page/block citations. No document is uploaded by this plan.")

def _hermes(p):
    _keys(p,("operation",),("operation",));op=p["operation"]
    if op=="diagnose":steps=[["hermes","doctor"]]
    elif op=="mcp":steps=[] 
    elif op=="skills":steps=[]  # use /skills in an interactive Hermes session
    else:raise ValueError("unknown Hermes operation")
    return _result("hermes-local-setup",steps,mcp={"command":"python","args":["-m","adapters.local_runtime","--root","skills"],"cwd":"ABSOLUTE_BANGLA_CLAW_REPOSITORY"} if op=="mcp" else None,note="Use installed Hermes and its own MCP configuration format. For skill browsing, enter /skills in its interactive session. No installs, gateway starts, secret migration, OAuth clients, schedule activation or paid model calls.")

def run(name,p):
    if name not in NAMES or not isinstance(p,dict):raise ValueError("unsupported external skill")
    if name=="external-catalog-search":return _search(p)
    if name=="external-catalog-detail":return _detail(p)
    if name.startswith("firecrawl-local-"):return _local(name,p)
    if name=="firecrawl-cloud-plan":return _cloud(p)
    if name=="mineru":return _miner(p)
    return _hermes(p)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("skill",choices=sorted(NAMES));args=parser.parse_args()
    raw=sys.stdin.buffer.read(256001)
    if len(raw)>256000:parser.error("payload too large")
    print(json.dumps(run(args.skill,json.loads(raw)),ensure_ascii=False,indent=2))
