"""Explicit, bounded staging checks; default mode is offline and never prints credentials."""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError

URL="https://openrouter.ai/api/v1/chat/completions"
MAX_RESPONSE=256000
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
def online_request(key, opener=None):
    if not isinstance(key,str) or not key.strip(): return {"ok":False,"reason":"provider key missing"}
    request=Request(URL,data=json.dumps({"model":"openrouter/free","messages":[{"role":"user","content":"Reply with the single Bangla word ঠিক"}],"max_tokens":16,"stream":False}).encode(),
                    headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"},method="POST")
    try:
        with (opener or build_opener(NoRedirect())).open(request,timeout=20) as response:
            raw=response.read(MAX_RESPONSE+1)
            if len(raw)>MAX_RESPONSE: return {"ok":False,"reason":"response too large"}
            data=json.loads(raw)
            choices=data.get("choices")
            if not isinstance(choices,list) or not choices: return {"ok":False,"reason":"no completion"}
            reply=choices[0].get("message",{}).get("content")
            if not isinstance(reply,str) or not reply.strip(): return {"ok":False,"reason":"invalid completion"}
            usage=data.get("usage",{})
            return {"ok":True,"model":data.get("model"),"bangla_check":"ঠিক" in reply,"usage_reported":isinstance(usage,dict) and "total_tokens" in usage}
    except HTTPError as e: return {"ok":False,"reason":"HTTP "+str(e.code)}
    except (URLError,ValueError,TypeError,AttributeError,TimeoutError): return {"ok":False,"reason":"provider or response error"}
def local_mcp(db):
    if not Path(db).is_file(): return {"ok":False,"reason":"registry DB missing"}
    messages=[
        {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18"}},
        {"jsonrpc":"2.0","method":"notifications/initialized"},
        {"jsonrpc":"2.0","id":2,"method":"tools/list"},
        {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"search_skills","arguments":{"query":"bank","limit":3}}}]
    try:
        r=subprocess.run([sys.executable,"-m","adapters.hermes_registry","--db",str(db)],input="\n".join(map(json.dumps,messages))+"\n",text=True,encoding="utf-8",capture_output=True,timeout=20,check=True)
        responses={x["id"]:x for x in map(json.loads,r.stdout.splitlines())}
        ok=responses[1]["result"]["protocolVersion"]=="2025-06-18" and responses[2]["result"]["tools"][0]["name"]=="search_skills" and not responses[3]["result"]["isError"]
        return {"ok":ok,"live_hermes_client":False}
    except (OSError,ValueError,KeyError,IndexError,subprocess.SubprocessError): return {"ok":False,"reason":"local MCP subprocess check failed"}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--db",required=True)
    p.add_argument("--live-free-openrouter",action="store_true",help="Explicitly permit one synthetic request to the free model router; check provider terms and credit cap first.")
    a=p.parse_args(); key=os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    result={"local_mcp":local_mcp(a.db),"hermes_cli_detected":bool(shutil.which("hermes")),"openrouter_key_configured":bool(key),
            "openrouter":{"ok":False,"reason":"not requested; no network call"}}
    if a.live_free_openrouter: result["openrouter"]=online_request(key)
    print(json.dumps(result,indent=2))
    return 0 if result["local_mcp"]["ok"] and (not a.live_free_openrouter or result["openrouter"]["ok"]) else 1
if __name__=="__main__": raise SystemExit(main())
