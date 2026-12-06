import re, html, glob, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from patterns import P
rx = {k: re.compile(v[0]) for k, v in P.items()}
sub = lambda k, s: rx[k].sub(P[k][1], s)
keep = lambda k, s: [m.group(1) if rx[k].groups and k == "sentence" else m.group(0) for m in rx[k].finditer(s)]
def check(name, got, want):
    print(("PASS " if got == want else "FAIL ") + name + ("" if got == want else f"\n     got  {got!r}\n     want {want!r}"))
check("control", sub("control", "a\x00b\ufeffc\ufffd\td\n"), "abc\td\n")
check("hyphen", sub("hyphen", "consti-\n  tution of Gaul-\nRome"), "constitution of Gaul-\nRome")
check("spaces", sub("spaces", "a \t\u00a0 b\nc"), "a b\nc")
check("teiheader", sub("teiheader", "<teiHeader x='1'><a/></teiHeader><p>Gallia<note n='1'>editor</note> est.</p>"), " <p>Gallia  est.</p>")
check("tags", sub("tags", "<?xml v?><p a=\"1\">x &lt; y and 2<3</p>").split(), "x &lt; y and 2<3".split())
check("urls", sub("urls", "See https://a.org/x?y=1, or write to me@x.edu."), "See , or write to .")
check("citations", sub("citations", "Rome[1] fell[2, 3][citation needed] [Gallia]"), "Rome fell [Gallia]")
check("menus", sub("menus", "Home\nAbout Us\nSearch\nThe senate met at dawn and would not disperse.\nContact\n"), "The senate met at dawn and would not disperse.\n")
check("sentence", keep("sentence", "Home Menu Search\nThe legion marched to the Rhine. Short. Dr. Smith paid 3.5 denarii for it! a fragment without an end"), ["The legion marched to the Rhine.", "Dr. Smith paid 3.5 denarii for it!"])
check("latin_abbr+sentence", keep("sentence", sub("latin_abbr", "C. Iulius Caesar et M. Tullius consules erant."))[0].count("\u2024"), 2)
check("greek_sent", len(keep("greek_sent", "Ῥωμαίοις ἀρχὴ τῶν ἐμφυλίων ἐγένετο. τίς οὖν ἦν ὁ πρῶτος ἄρξας τούτων; ναί.")), 2)
check("words4", bool(rx["words4"].match("The senate met at dawn.")) and not rx["words4"].match("Home | About"), True)
check("numbers", keep("numbers", "At 2.73 K and 1,420 MHz, 6.02×10^23 items, −5 °C, 45%, v2 and jw02739."), ["2.73 K", "1,420 MHz", "6.02×10^23", "−5 °C", "45%"])
check("latex", keep("latex", r"Energy $E=mc^2$ costs $5 and \[x^2\] with \begin{align*}a&=b\end{align*}"), [r"$E=mc^2$", r"\[x^2\]", r"\begin{align*}a&=b\end{align*}"])
check("mathlines", len(keep("mathlines", "We have\n∇·E = ρ/ε₀\nwhich is Gauss.")), 1)
check("py_lines", len(keep("py_lines", "import re\n    return x\nFor the record, this is prose.\n")), 2)
check("c_lines", len(keep("c_lines", "#include <stdio.h>\nint x = 1; // one\nPlain prose here.\n")), 2)
print("\n--- on your own files (first 400,000 characters)")
base = os.path.expanduser("~/Downloads/PTorrent/seeds/")
for pat in ("*Gaius Julius*", "*War Corpus (part 1*"):
    f = glob.glob(base + pat + "/*.txt")[0]; s = open(f, encoding="utf-8").read(400000)
    t = html.unescape(sub("tags", sub("teiheader", sub("control", s))))
    lines = [l for l in sub("spaces", t).split("\n") if l.strip()]
    sents = keep("sentence", sub("latin_abbr", sub("spaces", sub("hyphen", t))))
    print(f"{os.path.basename(os.path.dirname(f))[:40]:40} chars {len(s):,} -> tags removed {len(t):,}; non-empty lines {len(lines):,}; menus rule drops {sum(bool(rx['menus'].match(l)) for l in lines):,}; usage sentences {len(sents):,}")
    print("     samples:", [x[:90] for x in sents[len(sents)//2:len(sents)//2+2]])
