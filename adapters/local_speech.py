"""Optional local speech synthesis using installed eSpeak NG; no cloud or calls."""
import argparse
import shutil
import subprocess
from pathlib import Path

def synthesize(text,language,output):
    if language not in {"bn","en"} or not isinstance(text,str) or not 1<=len(text)<=4000:
        raise ValueError("Use en or bn and 1–4000 characters")
    exe=shutil.which("espeak-ng")
    if not exe: raise RuntimeError("Install the free eSpeak NG package locally first")
    output=Path(output)
    if output.suffix.lower()!=".wav" or output.exists(): raise ValueError("Choose a new .wav file")
    subprocess.run([exe,"-v",language,"-w",str(output.resolve()),"--stdin"],input=text.encode("utf-8"),check=True,timeout=30)
    return output

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("language",choices=["bn","en"]);p.add_argument("output");p.add_argument("text")
    a=p.parse_args();print(synthesize(a.text,a.language,a.output))
