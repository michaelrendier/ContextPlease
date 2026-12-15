import ast,os,collections
res=collections.defaultdict(lambda:[0,0,0,0])  # reportfns, fns, lits-chars in them, total fn lines
for dp,dn,fn in os.walk('engines'):
    dn[:]=[d for d in dn if d!='__pycache__']
    for f in fn:
        if not f.endswith('.py'): continue
        p=os.path.join(dp,f); eng='/'.join(p.split('/')[1:3])
        try:t=ast.parse(open(p,encoding='utf-8',errors='replace').read())
        except: continue
        for n in t.body:
            if not isinstance(n,ast.FunctionDef) or n.name.startswith('_'): continue
            res[eng][1]+=1
            keys={k.value for d in ast.walk(n) if isinstance(d,ast.Dict) for k in d.keys if isinstance(k,ast.Constant) and isinstance(k.value,str)}
            if keys & {'claim','confidence','reading','physical_insight','interpretation','theorem','statement'}:
                res[eng][0]+=1; res[eng][3]+=n.end_lineno-n.lineno+1
for e,(r,t,_,l) in sorted(res.items(), key=lambda x:-x[1][3]):
    if r: print(f"{r:3d} narrative-report fns of {t:3d} ({l:5d} lines)  {e}")
