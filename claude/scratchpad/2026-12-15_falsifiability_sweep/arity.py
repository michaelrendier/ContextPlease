import ast,os,sys,collections
rows=[]
for d in sorted(os.popen("ls -d engines/*/*/").read().split()):
    tot=zero=0; zl=0; lines=0
    for dp,dn,fn in os.walk(d):
        dn[:]=[x for x in dn if x!='__pycache__']
        for f in fn:
            if not f.endswith('.py'): continue
            src=open(os.path.join(dp,f),encoding='utf-8',errors='replace').read()
            try:t=ast.parse(src)
            except: continue
            for n in t.body:
                if isinstance(n,ast.FunctionDef) and not n.name.startswith('_'):
                    tot+=1
                    req=[a for a in n.args.args if a.arg not in('self','cls')]
                    nd=len(n.args.defaults)
                    if len(req)-nd<=0 and not n.args.args or len(req)-nd<=0 and len(req)==nd and len(req)==0:
                        zero+=1; zl+=n.end_lineno-n.lineno+1
    rows.append((zl,zero,tot,d))
for zl,z,t,d in sorted(rows,reverse=True): print(f"{zl:5d} lines in {z:3d} no-parameter fns of {t:3d}  {d.replace('engines/','')}")
