import ast,sys,os,re,json
SKIP={".git",".venv","__pycache__","archive","build"}
KEY=re.compile(r"^(ok|passes|passed|pass|verified|holds|confirmed|valid|success|verdict|derived|consistent|agrees?|matches|match|within_tol\w*|status|all_pass|proved|is_\w+)$",re.I)
FN=re.compile(r"(validate|verify|check|confirm|holds|self_test|sanity|derive|prove|test_)",re.I)
out=[]
for root in sys.argv[1:]:
  for dp,dn,fn in os.walk(root):
    dn[:]=[d for d in dn if d not in SKIP]
    for f in fn:
      if not f.endswith('.py') or f.startswith('test_'): continue
      p=os.path.join(dp,f)
      try: t=ast.parse(open(p,encoding='utf-8',errors='replace').read())
      except Exception: continue
      for n in ast.walk(t):
        if isinstance(n,(ast.FunctionDef,)) and FN.search(n.name):
          nargs=len([a for a in n.args.args if a.arg not in('self','cls')])
          out.append((p,n.lineno,n.name,nargs,n.end_lineno-n.lineno+1))
import collections
by=collections.defaultdict(list)
for o in out: by[o[0]].append(o)
for p in sorted(by): print(p.replace('engines/',''), [(o[2],o[1]) for o in by[p]])
print(len(out))
