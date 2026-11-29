"""Checks for aca_lint.py: every rule fires on its signature, stays quiet on marked or clean lines, and the baseline holds old findings while new ones fail."""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import aca_lint as A

def lint(text, name="x.py"): return A.lint_text(name, text)

def test_each_rule_fires_on_its_signature():
    assert [f["rule"] for f in lint("v = 2.40e-12  # observed value from memory")] == ["L1"]
    assert [f["rule"] for f in lint("r = {'zero_free_params': True}")] == ["L2"]
    assert [f["rule"] for f in lint("# the engine self-organises to one half")] == ["L3"]
    assert [f["rule"] for f in lint("assert gap == gap")] == ["L4"]

def test_marked_and_clean_lines_pass():
    assert lint("v = 2.40e-12  # from memory: Oops: corrected, ACA-004") == []
    assert lint("# zero free parameters FAILS (test_census C1)") == []
    assert lint("assert measured == reference") == [] and lint("x = compute()") == []

def test_baseline_holds_old_findings_and_fails_new_ones():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "a.md"); b = os.path.join(d, "base.json")
        open(p, "w").write("the result is derived without fitting\n")
        assert A.main([p, "--write-baseline", b]) == 0 and A.main([p, "--baseline", b]) == 0
        open(p, "a").write("another zero free parameters claim\n")
        assert A.main([p, "--baseline", b]) == 1

def test_diff_mode_looks_only_at_added_lines():
    with tempfile.TemporaryDirectory() as d:
        run = lambda *a: subprocess.run(["git", "-C", d, *a], capture_output=True, text=True, check=True)
        run("init", "-q"); run("config", "user.email", "t@t"); run("config", "user.name", "t")
        open(os.path.join(d, "n.md"), "w").write("old line derived without fitting\n"); run("add", "."); run("commit", "-qm", "base")
        assert A.main(["--diff", "HEAD", "--repo", d]) == 0
        open(os.path.join(d, "n.md"), "a").write("new line value from memory\n")
        assert A.main(["--diff", "HEAD", "--repo", d]) == 1
