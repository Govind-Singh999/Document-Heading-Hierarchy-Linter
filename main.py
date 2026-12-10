"""Audit document heading levels for skipped hierarchy levels and multiple top-level headings."""
import argparse, json, math, re
from pathlib import Path

def require(ok):
    if not ok: raise ValueError('Invalid input schema or value')

def integer(x, low=0, high=10**12):
    require(type(x) is int and low <= x <= high)
    return x

def label(x):
    require(isinstance(x,str) and 0 < len(x) <= 200 and x.strip()==x and all(c.isprintable() for c in x))
    return x

def rows(x, maximum=10000):
    require(isinstance(x,list) and len(x)<=maximum)
    return x

def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()))
    return x

def analyze(p):
    fields(p,'headings')
    stack=[]; findings=[]; top=0
    for i,r in enumerate(rows(p['headings']),1):
        fields(r,'level title'); lev=integer(r['level'],1,6); label(r['title'])
        if lev==1: top+=1
        prev=stack[-1] if stack else 0
        if lev>prev+1: findings.append({'index':i,'reason':'skipped_level'})
        while stack and stack[-1]>=lev: stack.pop()
        stack.append(lev)
    return {'headings':len(p['headings']),'top_level_count':top,'multiple_top_levels':top>1,'findings':findings}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file())
        with args.input.open('rb') as f: data=f.read(4_000_001)
        require(len(data)<=4_000_000)
        result=analyze(json.loads(data))
        print(json.dumps(result,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')
if __name__=='__main__': main()
