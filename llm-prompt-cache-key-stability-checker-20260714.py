#!/usr/bin/env python
import argparse, re, sys, pathlib
PATTERNS=[('timestamp',r'\b\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}'),('uuid',r'\b[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\b'),('random_hex',r'\b[0-9a-f]{24,}\b'),('absolute_user_path',r'([A-Z]:\\Users\\[^\\\s]+|/home/[^/\s]+|/Users/[^/\s]+)'),('nonce_word',r'\b(nonce|random|session_id|trace_id|request_id)\b')]
def scan_text(text):
    findings=[]
    for n,pat in PATTERNS:
        for m in re.finditer(pat,text,re.I):
            line=text.count('\n',0,m.start())+1
            findings.append((line,n,m.group(0)[:80]))
    return findings
def report(paths):
    out=['# Prompt Cache Stability Report','', '| file | line | volatile key | sample |','|---|---:|---|---|']; count=0
    for p in paths:
        txt=pathlib.Path(p).read_text(encoding='utf-8')
        for line,n,s in scan_text(txt):
            count+=1; out.append(f'| {p} | {line} | {n} | `{s}` |')
    out.insert(2,f'Findings: {count}\n')
    out.append('\nTip: move volatile values after stable prompt prefixes or pass them as tool metadata.')
    return '\n'.join(out)
def main(argv=None):
    ap=argparse.ArgumentParser(description='Find volatile strings that destroy LLM prompt cache hits.')
    ap.add_argument('files',nargs='+'); a=ap.parse_args(argv); print(report(a.files))
if __name__=='__main__': main()
