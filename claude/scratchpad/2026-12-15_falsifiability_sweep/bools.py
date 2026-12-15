import sys,json,glob,importlib,inspect,signal,io,contextlib,warnings
warnings.filterwarnings('ignore'); sys.path.insert(0,'/home/rendier/Projects/ThePlace')
class TO(Exception):pass
signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TO()))
def leaves(r,p='',out=None,d=0):
    out=[] if out is None else out
    if d>6:return out
    if isinstance(r,dict):
        for k,v in r.items(): leaves(v,p+'/'+str(k),out,d+1)
    elif isinstance(r,(list,tuple)):
        for i,v in enumerate(r[:50]): leaves(v,p+f'[{i}]',out,d+1)
    elif isinstance(r,bool): out.append((p,r))
    return out
for modname in sys.argv[1:]:
    try:
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()): m=importlib.import_module(modname)
    except BaseException as e: print(modname,'IMPORT-ERR',str(e)[:80]); continue
    for n,f in sorted(vars(m).items()):
        if n.startswith('_') or not inspect.isfunction(f) or f.__module__!=m.__name__: continue
        try:
            sig=inspect.signature(f)
            if any(p.default is p.empty and p.kind in(p.POSITIONAL_ONLY,p.POSITIONAL_OR_KEYWORD,p.KEYWORD_ONLY) for p in sig.parameters.values()): continue
        except: continue
        signal.alarm(20)
        try:
            with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()): r=f()
        except TO: print(modname.split('engines.')[1],n,'TIMEOUT'); continue
        except BaseException as e: print(modname.split('engines.')[1],n,'ERR',type(e).__name__,str(e)[:60]); continue
        finally: signal.alarm(0)
        L=leaves(r); T=[p for p,v in L if v]; F=[p for p,v in L if not v]
        if L: print(modname.split('engines.')[1],n,f'true={len(T)} false={len(F)}',('FALSE:'+';'.join(x[-60:] for x in F[:6])) if F else '')
