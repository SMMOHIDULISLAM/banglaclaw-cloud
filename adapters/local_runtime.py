"""Offline MCP stdio service and CLI. Never sends calls, email, payments or API requests."""
import argparse
import json
import sys
import tempfile
from pathlib import Path
from registry.catalog import build, search
from executors.local import list_skills, run

MAX_INPUT=256000
TOOLS=[
    {"name":"list_local_skills","description":"List only executable offline skills and draft contracts.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
    {"name":"run_local_skill","description":"Create, test or run a scoped agent with agent-create, agent-test or agent-run. Also supports local calculations and drafts. No external actions.","inputSchema":{"type":"object","properties":{"name":{"type":"string"},"payload":{"type":"object"}},"required":["name","payload"],"additionalProperties":False}},
    {"name":"search_skills","description":"Search instruction metadata; entries are quarantined, not executable.","inputSchema":{"type":"object","properties":{"query":{"type":"string"},"limit":{"type":"integer","minimum":1,"maximum":30}},"required":["query"],"additionalProperties":False}},
]
for tool in TOOLS:
    tool["annotations"]={"readOnlyHint":True,"destructiveHint":False,"openWorldHint":False}

def dispatch(req,db):
    if not isinstance(req,dict) or req.get("jsonrpc")!="2.0":
        return {"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid request"}}
    if "id" not in req: return None
    ident=req["id"]; method=req.get("method"); params=req.get("params",{})
    def result(v): return {"jsonrpc":"2.0","id":ident,"result":v}
    def error(code,msg): return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":msg}}
    if method=="initialize":
        requested=params.get("protocolVersion") if isinstance(params,dict) else None
        return result({"protocolVersion":requested if requested in ("2024-11-05","2025-03-26","2025-06-18") else "2025-06-18","capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"banglaclaw-local","version":"0.1.0"}})
    if method=="ping": return result({})
    if method=="tools/list": return result({"tools":TOOLS})
    if method!="tools/call": return error(-32601,"Method not found")
    if not isinstance(params,dict): return error(-32602,"Invalid parameters")
    name=params.get("name"); args=params.get("arguments",{})
    try:
        if not isinstance(args,dict): raise ValueError()
        if name=="list_local_skills" and not args: out=list_skills()
        elif name=="run_local_skill" and set(args)=={"name","payload"}: out=run(args["name"],args["payload"])
        elif name=="search_skills" and db and set(args)<={"query","limit"}:
            limit=args.get("limit",10)
            if type(limit) is not int or not 1<=limit<=30 or not isinstance(args.get("query"),str): raise ValueError()
            out=search(db,args["query"],limit)
        else: raise ValueError()
        return result({"content":[{"type":"text","text":json.dumps(out,ensure_ascii=False)}],"isError":False})
    except (ValueError,TypeError,KeyError):
        return result({"content":[{"type":"text","text":"Invalid arguments or unsupported skill"}],"isError":True})

def serve(db):
    while True:
        line=sys.stdin.buffer.readline(MAX_INPUT+1)
        if not line: break
        if len(line)>MAX_INPUT:
            while line and not line.endswith(b"\n"): line=sys.stdin.buffer.readline(MAX_INPUT+1)
            reply={"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Request too large"}}
        else:
            try: reply=dispatch(json.loads(line),db)
            except (ValueError,UnicodeError): reply={"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Invalid JSON"}}
        if reply is not None: print(json.dumps(reply,ensure_ascii=True),flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",default="skills")
    parser.add_argument("--list",action="store_true")
    parser.add_argument("--run")
    args=parser.parse_args()
    if args.list: print(json.dumps(list_skills(),ensure_ascii=False,indent=2)); return
    if args.run:
        raw=sys.stdin.buffer.read(MAX_INPUT+1)
        if len(raw)>MAX_INPUT: parser.error("input too large")
        print(json.dumps(run(args.run,json.loads(raw)),ensure_ascii=False,indent=2));return
    with tempfile.TemporaryDirectory() as d:
        db=Path(d)/"skills.sqlite3"
        build(args.root,db)
        serve(db)
if __name__=="__main__": main()
