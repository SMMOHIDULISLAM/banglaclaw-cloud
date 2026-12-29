"""Minimal local MCP stdio pilot: metadata search only; no skill execution."""
import argparse
import json
import sys
from pathlib import Path
from registry.catalog import search

PROTOCOL = "2025-06-18"
TOOL = {"name":"search_skills","description":"Find quarantined skill candidate metadata, not executable tools.",
        "inputSchema":{"type":"object","properties":{"query":{"type":"string","minLength":1,"maxLength":200},
        "limit":{"type":"integer","minimum":1,"maximum":30}},"required":["query"],"additionalProperties":False},
        "annotations":{"readOnlyHint":True,"destructiveHint":False,"openWorldHint":False}}

def dispatch(req, db):
    if not isinstance(req,dict) or req.get("jsonrpc") != "2.0":
        return {"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid request"}}
    if "id" not in req:
        return None
    ident=req["id"]
    method=req.get("method")
    params=req.get("params",{})
    def result(value): return {"jsonrpc":"2.0","id":ident,"result":value}
    def error(code,message): return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":message}}
    if method=="initialize":
        return result({"protocolVersion":PROTOCOL,"capabilities":{"tools":{"listChanged":False}},"serverInfo":{"name":"banglaclaw-registry","version":"0.1.0"}})
    if method=="ping": return result({})
    if method=="tools/list": return result({"tools":[TOOL]})
    if method=="tools/call":
        if not isinstance(params,dict) or params.get("name")!="search_skills": return error(-32602,"Unknown tool")
        args=params.get("arguments",{})
        if not isinstance(args,dict) or set(args)-{"query","limit"}: return error(-32602,"Invalid arguments")
        query=args.get("query"); limit=args.get("limit",10)
        if not isinstance(query,str) or type(limit) is not int or not 1<=limit<=30: return error(-32602,"Invalid arguments")
        try:
            rows=search(db,query,limit)
            return result({"content":[{"type":"text","text":json.dumps(rows,ensure_ascii=False)}],"isError":False})
        except Exception:
            return result({"content":[{"type":"text","text":"Registry unavailable or invalid query"}],"isError":True})
    return error(-32601,"Method not found")
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--db",required=True); a=p.parse_args()
    db=Path(a.db).resolve()
    if not db.is_file(): p.error("Build the registry before starting the server")
    for line in sys.stdin.buffer:
        try:
            if len(line)>65536: raise ValueError("oversize")
            req=json.loads(line)
        except (ValueError,UnicodeError):
            print(json.dumps({"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Invalid JSON"}}),flush=True); continue
        reply=dispatch(req,db)
        if reply is not None: print(json.dumps(reply,ensure_ascii=True),flush=True)
if __name__=="__main__": main()
