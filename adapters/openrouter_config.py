"""Offline validation of the existing OpenAI-compatible backend settings."""
import os
import re
import json
MODEL = re.compile(r"^[a-zA-Z0-9._~-]+/[a-zA-Z0-9._~:-]+$")
def check(env):
    base=env.get("BANGLACLAW_BASE_URL","").rstrip("/")
    model=env.get("BANGLACLAW_MODEL","")
    key=env.get("OPENAI_API_KEY","")
    issues=[]
    if base!="https://openrouter.ai/api/v1": issues.append("Use exact OpenRouter base URL")
    if not MODEL.fullmatch(model): issues.append("Use provider/model identifier")
    if not key or key.startswith("replace-"): issues.append("Configure a provider key securely")
    return {"ready_for_staging_test":not issues,"issues":issues,"network_calls":0}
if __name__=="__main__":
    result=check(os.environ); print(json.dumps(result,indent=2)); raise SystemExit(0 if result["ready_for_staging_test"] else 1)
