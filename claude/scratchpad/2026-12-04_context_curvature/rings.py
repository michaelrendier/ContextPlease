"""2026-12-04.  Words in each successive ring from 'dust', Lin thesaurus, until no new word appears.  Noun lists and verb lists separately.  Also: where flour, sugar, garlic, creamer, sawdust first appear."""
from nltk.corpus import lin_thesaurus as lin
tables = {fid: th for fid, th in lin._thesaurus.items()} if hasattr(lin, "_thesaurus") else None
for tag in ("simN.lsp", "simV.lsp"):
    th = tables[tag]
    total = len(th); seen, ring, k, first = {"dust"}, {"dust"}, 0, {}
    print(f"== {tag}: {total} head words in the file")
    while ring:
        k += 1
        nxt = {m for w in ring if w in th for m in th[w]} - seen
        if not nxt: break
        seen |= nxt; ring = nxt
        for w in ("flour", "sugar", "garlic", "Garlic", "creamer", "coffee creamer", "sawdust", "chocolate", "sprinkle", "cake"):
            if w in nxt: first.setdefault(w, k)
        print(f"  ring {k:2}: {len(nxt):6} new   total {len(seen)-1:6}   {100*(len(seen)-1)/total:5.1f}% of the file")
    print("  first ring:", ", ".join(f"{w} {r}" for w, r in sorted(first.items(), key=lambda x: x[1])))
