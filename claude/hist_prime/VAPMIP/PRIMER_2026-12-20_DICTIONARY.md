# PRIMER 2026-12-20: the Dictionary (read this first)

STATE: discussion only. The database is NOT built; wait for Cody's go.

NAMES (Cody): Vocabulary = monad3_c.bin (speaking). Dictionary = SQLite + one file per word.

Cody's design: one dataclass per word with WordNet and VerbNet parts; SQLite row per word; per-word files as hard copy;
EMPTY baseline kept as backup (corrupt copies archived); background workers fill files and mirror to the DB; the
sedenion window updates it; WordNet/VerbNet updates propagate to each other. Pathway words = connectors, on the 15
edges of the 16-slot window. Friction (column chromatography): belonging/required words = HIGH friction, stay near basin.
Window per memory project_updating_the_vocabulary: e0 = oldest, linear stream.

PROPOSED, not yet accepted: friction = PMI, plus count/log-likelihood, requiredness, entropy (no fitted numbers);
path window -> journal -> word file (atomic replace) -> mirror -> SQLite; JSON over XML; LaTeX handler as a feed-in
step in swartz_harness (vendor untouched), [maths] slot token; engine/math_isolate.py already tokenises, keeps
originals in memory only.

OPEN QUESTIONS to Cody: (1) OK to download English Wiktionary dump (few GB, CC BY-SA)? (2) seed 708,899 entries or
530,763 alphabetic? (3) pathway words = whatever falls between two nouns/verbs, no list? (4) JSON?

MEASURED: union of local word lists 708,899 (alphabetic 530,763); WordNet definitions 14.6% of those, CMUdict 21.8%.
RAM: WordNet-only records 0.19 GiB (147,306) .. 296 GiB (1.5M heavily filled, fill sizes ASSIGNED).
html2text: $..$ passes, \( \) backslashes doubled, sup/MathML flattened (x2), script tex dropped.
Brown: 5-word windows 99.6% seen once. Wiktionary "run" 118 senses, "set" 97.

FILES (VAPMIP/Currentwork/NewSynsets, UNCOMMITTED): entry_schema.py (vocabularies, WordNet/VerbNet entry dataclasses,
section 6 WordRecord slots + save/load, round trip passed), ram_estimate.py.
OTHER THIS SESSION: ~/.claude/hooks/context_warn.py warning now #FF0000 (.bak_2026-12-19). It assumes a 200,000 window
unless CONTEXT_WARN_WINDOW is set; it also warns every turn past 90% though its docstring says once per 1% step.
C kernel: ~/.local/share/jupyter/venvs/c-kernel + kernels/c. Jupyter server on 8888 (jupyter notebook stop 8888).
Samples: claude/references/Wiktionary_kaikki_samples_2026-12-19 (INDEX.md + ~/.clauderc_citations updated).
Deleted datatype LLM_Datatype_Cl.py: PtolemyDesktop git, f0542ec^:Callimachus/LLM_Datatype/.
