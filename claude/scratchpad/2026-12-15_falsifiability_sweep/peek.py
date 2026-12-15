#!/usr/bin/env python3
"""peek.py ENGINE_DIR [maxdoc]: compact view for review: module docstring head, public functions with first docstring line, status/verdict/claim literals."""
import ast,sys,os,re
d=sys.argv[1]; mx=int(sys.argv[2]) if len(sys.argv)>2 else 14
KEYS={'claim','verdict','confidence','status','conclusion','reading','theorem'}
for dp,dn,fn in os.walk(d):
    dn[:]=[x for x in dn if x!='__pycache__']
    for f in sorted(fn):
        if not f.endswith('.py') or f.startswith('test_') or f=='__init__.py' or f=='tools.py': continue
        p=os.path.join(dp,f); src=open(p,encoding='utf-8',errors='replace').read()
        try:t=ast.parse(src)
        except: continue
        print('##',p,len(src.splitlines()),'lines')
        doc=ast.get_docstring(t) or ''
        print('\n'.join('  | '+l[:150] for l in doc.splitlines()[:mx]))
        for n in t.body:
            if isinstance(n,ast.FunctionDef) and not n.name.startswith('_'):
                nargs=len([a for a in n.args.args]); nd=len(n.args.defaults)
                dd=(ast.get_docstring(n) or '').strip().splitlines()
                print(f"  - {n.name}({nargs}args/{nd}def) {n.end_lineno-n.lineno+1}L: {(dd[0] if dd else '')[:100]}")
        lits=[]
        for n in ast.walk(t):
            if isinstance(n,ast.Dict):
                for k,v in zip(n.keys,n.values):
                    if isinstance(k,ast.Constant) and k.value in KEYS and isinstance(v,ast.Constant) and isinstance(v.value,str): lits.append(f"{k.value}={v.value[:110]!r}")
        for l in sorted(set(lits))[:12]: print('  *',l)
