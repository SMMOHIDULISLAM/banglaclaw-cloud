"""Deterministic, bounded generation of quarantined draft skills; never executes or publishes."""
import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path
from registry.catalog import parse, NAME

FIELDS = {"name", "description", "bangla_trigger", "required_inputs", "method", "output", "checks"}
MAX_BATCH = 100
MAX_SOURCE_BYTES = 500_000

def clean(value, limit):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= limit:
        raise ValueError("invalid field")
    if any(ord(c) < 32 for c in value) or "<!--" in value or "---" in value:
        raise ValueError("unsupported control or delimiter")
    return value.strip()

def render(spec):
    if not isinstance(spec, dict) or set(spec) != FIELDS:
        raise ValueError("unexpected or missing fields")
    name = clean(spec["name"],64)
    if not NAME.fullmatch(name):
        raise ValueError("invalid skill name")
    description = clean(spec["description"],500)
    trigger=clean(spec["bangla_trigger"],200)
    inputs=clean(spec["required_inputs"],1000)
    method=clean(spec["method"],2000)
    output=clean(spec["output"],1000)
    checks=clean(spec["checks"],1000)
    lines=["---",f"name: {name}",f"description: {json.dumps(description,ensure_ascii=False)}",
           "version: 1.0.0","triggers:",f"  - {json.dumps(name.replace('-', ' '))}",
           f"  - {json.dumps(trigger,ensure_ascii=False)}","---","",f"# {name.replace('-', ' ')}",
           "", "## Required inputs", inputs, "", "## Method", method, "", "## Output", output,
           "", "## Validation", checks, "", "## Boundaries",
           "Use only authorized data. Ask for missing inputs. Draft-only; no external side effects, credential access, account changes, or claims of execution. Respond in Bangla or English as requested.", ""]
    return "\n".join(lines)

def fingerprint(text):
    body=text.split("\n---\n",1)[1]
    return hashlib.sha256(" ".join(body.casefold().split()).encode()).hexdigest()

def plan(specs,active):
    if not isinstance(specs,list) or not 1<=len(specs)<=MAX_BATCH:
        raise ValueError("batch must contain 1–100 candidates")
    active=Path(active)
    if not active.is_dir() or active.is_symlink(): raise ValueError("invalid active directory")
    used_names=set(); used_bodies=set()
    for path in active.glob("*/SKILL.md"):
        row=parse(active,path) # fail closed on malformed existing corpus
        used_names.add(row[0]); used_bodies.add(row[4])
    candidates=[]
    for spec in specs:
        text=render(spec); name=spec["name"].strip(); digest=fingerprint(text)
        if name in used_names or digest in used_bodies:
            raise ValueError("duplicate active or candidate skill: "+name)
        used_names.add(name); used_bodies.add(digest)
        candidates.append((name,text,{"name":name,"sha256":hashlib.sha256(text.encode()).hexdigest(),
          "body_sha256":digest,"status":"quarantined","origin":"operator-authored candidate",
          "license_review":"pending owner confirmation","execution_test":"not run"}))
    return candidates

def stage(candidates, output, active):
    output=Path(output).resolve(); active=Path(active).resolve()
    if output==active or output.is_relative_to(active) or active.is_relative_to(output):
        raise ValueError("quarantine must be separate from active skill directory")
    # Exclusive directory creation; never overwrite existing batch.
    output.mkdir(parents=False,exist_ok=False)
    try:
        for name,text,_ in candidates:
            p=output/name; p.mkdir(); (p/"SKILL.md").write_text(text,encoding="utf-8",newline="\n")
        report={"schema_version":1,"candidate_count":len(candidates),"verified_executable":0,
                "candidates":[r for _,_,r in candidates]}
        (output/"review.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        return report
    except Exception:
        shutil.rmtree(output)
        raise

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--specs",required=True); p.add_argument("--active",default="skills")
    p.add_argument("--stage",help="explicit new quarantine directory; otherwise dry-run")
    a=p.parse_args(); source=Path(a.specs)
    if source.stat().st_size>MAX_SOURCE_BYTES: p.error("source too large")
    candidates=plan(json.loads(source.read_text(encoding="utf-8")),a.active)
    report=stage(candidates,a.stage,a.active) if a.stage else {
        "candidate_count":len(candidates),"verified_executable":0,"candidates":[r for _,_,r in candidates]}
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
