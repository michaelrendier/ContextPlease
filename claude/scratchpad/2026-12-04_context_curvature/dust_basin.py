"""2026-12-04.  Cody: the basin is 'dust'; a thesaurus provides 'powder'; cheese is something that can BE a powder.  What does WordNet give for each step?  Read only.
No word is filtered by hand.  'cheese' was stated by Cody, so finding it is a lookup of his example, not a discovery."""
import re
from nltk.corpus import wordnet as wn
d = wn.synset("dust.n.01")
print("dust.n.01:", d.definition()); print("  same synset (synonyms):", d.lemma_names(), "| also_sees/similar:", d.also_sees() + d.similar_tos())
print("  is 'powder' a synonym of any sense of dust?", any("powder" in s.lemma_names() for s in wn.synsets("dust")))
print("  verb senses of dust that mention powder:", [(s.name(), s.definition()) for s in wn.synsets("dust", "v") if "powder" in s.definition()])
P = wn.synset("powder.n.01"); print("powder.n.01:", P.definition())
kinds = [s for s in P.closure(lambda x: x.hyponyms())]
comp = sorted({l for s in wn.all_synsets("n") for l in s.lemma_names() if re.search(r"(^|_)(powder|dust)$|powder$|dust$", l.lower()) and "_" in l})
gl = [s for s in wn.all_synsets("n") if re.search(r"\b(powder|powdered|powdery|dust)\b", s.definition())]
print(f"\ncan-be-a-powder, three sources: kinds of powder {len(kinds)}; compound names ending in powder/dust {len(comp)}; noun definitions using powder/powdered/powdery/dust {len(gl)}")
print("  kinds:", ", ".join(s.lemma_names()[0] for s in kinds))
print("  compounds:", ", ".join(comp))
cheese = [s for s in wn.all_synsets("n") if "cheese" in s.name() or "cheese" in " ".join(s.lemma_names()).lower()]
print("\ncheese senses reached by any of the three:", [s.name() for s in cheese if s in kinds or s in gl] or "none", "| compound with cheese:", [c for c in comp if "cheese" in c.lower()] or "none")
print("  cheese entries whose definition mentions grat/dry/powder:", [(s.name(), s.definition()) for s in cheese if re.search(r"powder|grated|dried|grating", s.definition())])
