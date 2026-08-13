import argparse, json, sys
from pathlib import Path
from .analyzer import analyze

def main():
    p=argparse.ArgumentParser(description="Advanced word, readability, and reading-time analysis.")
    p.add_argument("file",nargs="?",type=Path,help="Text file; stdin is used when omitted")
    p.add_argument("--json",action="store_true")
    a=p.parse_args(); text=a.file.read_text(encoding="utf-8") if a.file else sys.stdin.read(); result=analyze(text)
    if a.json: print(json.dumps(result,indent=2))
    else:
        for key,value in result.items(): print(f"{key.replace('_',' ').title()}: {value}")
    return 0
if __name__=="__main__": raise SystemExit(main())
