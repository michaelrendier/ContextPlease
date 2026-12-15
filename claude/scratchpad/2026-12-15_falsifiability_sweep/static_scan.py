#!/usr/bin/env python3
"""Static scan of ValaQuenta for 'can only say one thing' signatures. Read-only.
Usage: static_scan.py ROOT [ROOT...]  -> JSON lines on stdout."""
import ast, sys, os, json, re

SKIP = {".git", ".venv", "__pycache__", "archive", "node_modules", "valaquenta.egg-info", "build"}
VERDICT_KEYS = re.compile(r"^(ok|passes|passed|pass|verified|holds|confirmed|valid|success|status|verdict|derived|consistent|agree|agrees|matches|match|zero_free_params|all_pass|proved|proven|established|result_ok)$", re.I)
VERDICT_FN = re.compile(r"(^|_)(validate|verify|check|confirm|holds|is_ok|self_test|selftest|sanity|assert)(_|$)", re.I)
VERDICT_STR = re.compile(r"^(ESTABLISHED|PASS|PASSED|OK|HOLDS|CONFIRMED|VERIFIED|DERIVED|PROVEN|PROVED|TRUE|SUCCESS|AGREES?|MATCH(ES)?)\b", re.I)

def lit(n):
    return isinstance(n, ast.Constant)

def names_in(n):
    return {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}

class V(ast.NodeVisitor):
    def __init__(self, path, src):
        self.path, self.src, self.out = path, src.splitlines(), []
        self.fn = []
    def add(self, node, rule, msg):
        ln = getattr(node, "lineno", 0)
        self.out.append(dict(file=self.path, line=ln, fn=(self.fn[-1] if self.fn else ""), rule=rule, msg=msg,
                             text=self.src[ln-1].strip()[:140] if 0 < ln <= len(self.src) else ""))
    def visit_FunctionDef(self, n):
        self.fn.append(n.name)
        params = [a.arg for a in n.args.args + n.args.kwonlyargs if a.arg not in ("self", "cls")]
        used = names_in(ast.Module(body=n.body, type_ignores=[]))
        body_no_doc = n.body[1:] if (n.body and isinstance(n.body[0], ast.Expr) and lit(n.body[0].value)) else n.body
        rets = [r for r in ast.walk(n) if isinstance(r, ast.Return) and r.value is not None]
        # R1: parameters never used
        unused = [p for p in params if p not in used]
        if params and unused and not n.name.startswith("_"):
            self.add(n, "R1-unused-param", f"{n.name}: parameters never read: {unused}")
        # R2: function returns only constants/literals (no param/global computing)
        if rets and all(self._const_expr(r.value) for r in rets) and not n.name.startswith("__"):
            self.add(n, "R2-returns-literal", f"{n.name}: every return is a literal expression")
        # R3: verdict-named function that contains a literal-true return
        if VERDICT_FN.search(n.name):
            for r in rets:
                if isinstance(r.value, ast.Constant) and r.value.value is True:
                    self.add(r, "R3-verdict-fn-returns-True", f"{n.name} returns literal True")
            if rets and not any(names_in(r.value) & set(params) for r in rets) and params:
                self.add(n, "R3b-verdict-fn-ignores-params-in-return", f"{n.name}: no return expression mentions a parameter")
        # R4: body is just a docstring + return
        if len(body_no_doc) == 1 and isinstance(body_no_doc[0], ast.Return) and self._const_expr(body_no_doc[0].value):
            self.add(n, "R4-trivial-return", f"{n.name}: body is a single literal return")
        self.generic_visit(n); self.fn.pop()
    visit_AsyncFunctionDef = visit_FunctionDef

    def _const_expr(self, v):
        if v is None: return False
        if lit(v): return True
        if isinstance(v, (ast.Tuple, ast.List, ast.Set)): return all(self._const_expr(e) for e in v.elts)
        if isinstance(v, ast.Dict): return all(k is not None and self._const_expr(k) and self._const_expr(x) for k, x in zip(v.keys, v.values))
        if isinstance(v, ast.UnaryOp): return self._const_expr(v.operand)
        return False

    def visit_Dict(self, n):
        for k, v in zip(n.keys, n.values):
            if isinstance(k, ast.Constant) and isinstance(k.value, str) and VERDICT_KEYS.match(k.value):
                if isinstance(v, ast.Constant) and (v.value is True or (isinstance(v.value, str) and VERDICT_STR.match(v.value))):
                    self.add(n, "D1-literal-verdict", f"dict key {k.value!r} = literal {v.value!r}")
        self.generic_visit(n)
    def visit_Call(self, n):
        for kw in n.keywords:
            if kw.arg and VERDICT_KEYS.match(kw.arg) and isinstance(kw.value, ast.Constant) and (kw.value.value is True or (isinstance(kw.value.value, str) and VERDICT_STR.match(kw.value.value))):
                self.add(n, "D2-literal-verdict-kw", f"keyword {kw.arg}={kw.value.value!r}")
        self.generic_visit(n)
    def visit_Assign(self, n):
        for t in n.targets:
            if isinstance(t, ast.Name) and VERDICT_KEYS.match(t.id) and isinstance(n.value, ast.Constant) and (n.value.value is True or (isinstance(n.value.value, str) and VERDICT_STR.match(n.value.value))):
                self.add(n, "D3-literal-verdict-assign", f"{t.id} = {n.value.value!r}")
        self.generic_visit(n)
    def visit_Compare(self, n):
        # same expression both sides
        if len(n.ops) == 1 and ast.dump(n.left) == ast.dump(n.comparators[0]) and isinstance(n.ops[0], (ast.Eq, ast.LtE, ast.GtE, ast.Is)):
            self.add(n, "C1-self-compare", "both sides the same expression")
        # literal vs literal
        if lit(n.left) and all(lit(c) for c in n.comparators):
            self.add(n, "C2-literal-compare", "comparison of two literals")
        self.generic_visit(n)
    def visit_Assert(self, n):
        t = n.test
        if isinstance(t, ast.Constant) and t.value is True:
            self.add(n, "A1-assert-True", "assert True")
        self.generic_visit(n)

def scan(path):
    try:
        src = open(path, encoding="utf-8", errors="replace").read()
        tree = ast.parse(src)
    except Exception as e:
        return [dict(file=path, line=0, fn="", rule="PARSE", msg=str(e), text="")]
    v = V(path, src); v.visit(tree); return v.out

if __name__ == "__main__":
    for root in sys.argv[1:]:
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in SKIP]
            for f in fn:
                if f.endswith(".py"):
                    for r in scan(os.path.join(dp, f)): print(json.dumps(r, ensure_ascii=False))
