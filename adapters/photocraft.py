"""PhotoCraft local CLI plans and opt-in execution. No downloads, shell or network.

Source interface: https://github.com/storytold/photocraft (MIT OR Apache-2.0).
Original integration code; no upstream engine or brand assets vendored.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

FLAT={".png",".jpg",".jpeg",".webp",".tif",".tiff"}
LAYERED={".psd",".psb",".pcraft"}
INPUTS=FLAT|LAYERED
NAMES={
    "photocraft-inspect":"Inspect image dimensions, color mode, layer metadata and font warnings.",
    "photocraft-convert":"Convert one image to a separate raster or layered file.",
    "photocraft-invert":"Invert colors on a copy using the documented engine command.",
    "photocraft-web-export":"Export a separate web image with optional quality and privacy metadata settings.",
    "photocraft-metadata-scrub":"Export a separate flat image without XMP, free-form text or EXIF.",
    "photocraft-layered-save":"Save a new PSD, PSB or native layered document.",
    "photocraft-batch-export":"Plan conversions of an explicit set of separate input files.",
    "photocraft-command-discovery":"Discover installed engine command identifiers.",
    "photocraft-layer-review":"Plan a scoped MCP document inspection and bounded image preview.",
    "photocraft-mcp-setup":"Prepare a local headless MCP setup checklist with restricted roots."
}

def filename(value, extensions):
    # Flat names only, including on Windows; reject alternate data streams and flag-like values.
    if (not isinstance(value,str) or not 1<=len(value)<=180 or value.startswith(("-",".")) or
        any(ch in value for ch in '/\\:<>"|?*') or any(ord(ch)<32 for ch in value) or
        value.endswith((" ",".")) or Path(value).suffix.lower() not in extensions):
        raise ValueError("use a single supported image filename")
    if value.split(".")[0].upper() in {"CON","PRN","AUX","NUL",*(f"COM{i}" for i in range(1,10)),*(f"LPT{i}" for i in range(1,10))}:
        raise ValueError("reserved filename")
    return value

def step(kind, source=None, output=None, metadata=None, quality=None):
    result={"kind":kind}
    if source is not None: result["input"]=source
    if output is not None: result["output"]=output
    if metadata is not None: result["metadata"]=metadata
    if quality is not None: result["quality"]=quality
    return result

def plan(name,payload):
    if name not in NAMES or not isinstance(payload,dict): raise ValueError("unsupported PhotoCraft skill")
    def keys(allowed, required):
        if set(payload)-set(allowed) or not set(required)<=set(payload): raise ValueError("invalid or missing arguments")
    def src(): return filename(payload.get("input"),INPUTS)
    def dest(exts): return filename(payload.get("output"),exts)
    def conversion(kind, extensions, metadata=None, quality=None):
        a,b=src(),dest(extensions)
        if a.casefold()==b.casefold(): raise ValueError("output must differ from source")
        return step(kind,a,b,metadata,quality)
    result={"skill":name,"mode":"plan_only","executed":False,"approval_required":True,"steps":[]}
    if name=="photocraft-inspect":
        keys({"input"},{"input"}); result["steps"]=[step("info",src())]
    elif name=="photocraft-command-discovery":
        keys(set(),set()); result["steps"]=[step("commands")]
    elif name=="photocraft-mcp-setup":
        keys(set(),set())
        result["setup"]={"command":"photocraft-cli","args":["mcp","--headless","--automation-read-root","ABSOLUTE_INPUT_DIR","--automation-write-root","ABSOLUTE_OUTPUT_DIR"],"note":"Operator must replace placeholders with separate, existing private directories; do not expose to shared cloud."}
    elif name=="photocraft-layer-review":
        keys({"input"},{"input"})
        result["mcp_steps"]=[{"name":"doc_open","arguments":{"path":src()}},{"name":"doc_inspect","arguments":{}},{"name":"render_preview","arguments":{"max_side":1024}}]
    elif name=="photocraft-batch-export":
        keys({"files"},{"files"}); files=payload["files"]
        if not isinstance(files,list) or not 1<=len(files)<=25: raise ValueError("provide 1–25 explicit conversions")
        targets=set(); sources=set()
        for item in files:
            if not isinstance(item,dict) or set(item)!={"input","output"}: raise ValueError("invalid batch item")
            a,b=filename(item["input"],INPUTS),filename(item["output"],FLAT)
            if a.casefold()==b.casefold() or b.casefold() in targets: raise ValueError("colliding output")
            targets.add(b.casefold());sources.add(a.casefold())
            result["steps"].append(step("convert",a,b,"scrub"))
        if targets & sources: raise ValueError("batch target overlaps source")
    elif name=="photocraft-web-export":
        keys({"input","output","quality"},{"input","output"})
        ext=Path(dest({".png",".jpg",".jpeg",".webp"})).suffix.lower()
        q=payload.get("quality")
        if q is not None and (type(q) is not int or not 1<=q<=100 or ext==".png"): raise ValueError("quality is 1–100 for JPEG/WebP only")
        result["steps"]=[conversion("convert",{".png",".jpg",".jpeg",".webp"},"scrub",q)]
    else:
        keys({"input","output"},{"input","output"})
        if name=="photocraft-layered-save": result["steps"]=[conversion("convert",LAYERED)]
        elif name=="photocraft-metadata-scrub": result["steps"]=[conversion("convert",FLAT,"scrub")]
        elif name=="photocraft-invert": result["steps"]=[conversion("invert",FLAT,"scrub")]
        elif name=="photocraft-convert": result["steps"]=[conversion("convert",INPUTS)]
        else: raise ValueError("unsupported skill")
    return result

def args_for(s, source=None, output=None):
    # The step was generated by plan(), never accepted from an untrusted file.
    if s["kind"]=="commands": return ["commands"]
    if s["kind"]=="info": return ["info",str(source),"--compact"]
    if s["kind"]=="convert": args=["convert",str(source),str(output)]
    elif s["kind"]=="invert": args=["run",str(source),"--cmd","image.adjustments.invert","--out",str(output)]
    else: raise ValueError("unsupported command")
    if "metadata" in s: args.extend(["--metadata",s["metadata"]])
    if "quality" in s: args.extend(["--quality",str(s["quality"])])
    return args

def _directory(p):
    p=Path(p)
    if p.is_symlink() or not p.is_dir(): raise ValueError("choose an existing real directory")
    return p.resolve()

def execute(name,payload,input_dir,output_dir,binary="photocraft-cli"):
    """Operator-invoked CLI only; no invocation through shared runtime/MCP."""
    p=plan(name,payload)
    if not p["steps"]: raise ValueError("MCP plans require manual setup")
    source_root,target_root=_directory(input_dir),_directory(output_dir)
    if source_root==target_root or source_root.is_relative_to(target_root) or target_root.is_relative_to(source_root):
        raise ValueError("use separate, non-nested input and output directories")
    exe=shutil.which(binary)
    if not exe: raise RuntimeError("install PhotoCraft CLI from its official release")
    completed=[]
    # Validate all files before starting a batch. Separate staging avoids overwrites by CLI.
    jobs=[]
    for s in p["steps"]:
        source=source_root/s["input"] if "input" in s else None
        target=target_root/s["output"] if "output" in s else None
        if source and (source.is_symlink() or not source.is_file() or source.stat().st_size>100_000_000):
            raise ValueError("input must be an existing regular image of at most 100 MB")
        if target and (target.exists() or target.is_symlink()): raise ValueError("output already exists")
        jobs.append((s,source,target))
    for s,source,target in jobs:
        with tempfile.TemporaryDirectory(prefix="photocraft-",dir=target_root) as tmp:
            staged=Path(tmp)/target.name if target else None
            r=subprocess.run([exe,*args_for(s,source,staged)],cwd=tmp,shell=False,stdin=subprocess.DEVNULL,capture_output=True,timeout=120,check=True)
            if target:
                if not staged.is_file() or staged.is_symlink() or staged.stat().st_size==0: raise RuntimeError("CLI produced no regular output")
                # Link is exclusive: no existing destination can be overwritten.
                os.link(staged,target)
            completed.append({"kind":s["kind"],"output":target.name if target else None,"stdout":r.stdout.decode("utf-8",errors="replace")[:20000],"warnings":r.stderr.decode("utf-8",errors="replace")[:4000]})
    return {"skill":name,"executed":True,"results":completed,"note":"Successful process exit and output existence only; visually inspect fidelity. Batches are not atomic."}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("skill",choices=sorted(NAMES))
    a.add_argument("--execute",action="store_true")
    a.add_argument("--input-dir");a.add_argument("--output-dir")
    a.add_argument("--binary",default="photocraft-cli")
    ns=a.parse_args()
    import sys
    raw=sys.stdin.buffer.read(256001)
    if len(raw)>256000: a.error("payload too large")
    data=json.loads(raw)
    if ns.execute:
        if not ns.input_dir or not ns.output_dir: a.error("both directories are required")
        result=execute(ns.skill,data,ns.input_dir,ns.output_dir,ns.binary)
    else: result=plan(ns.skill,data)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__": main()
