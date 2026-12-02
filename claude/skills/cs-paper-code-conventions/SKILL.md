---
name: yoga-cs-paper-code-conventions
description: Standard conventions for presenting Python/code machinery inside a computer-science paper — when to show a runnable code Listing vs. when to describe an API in prose vs. when to use boxed pseudocode vs. a literal REPL transcript, how to caption/number/cite each, and the "perpetual now" rule that every Listing must read cold, without silently assuming the reader carried forward state from an earlier one. Also (§11, 2026-11-30): how to write the MANUAL for a tool, in the manual-page style (mount(8) and its sub-pages as the model) but in plain English that a reader who is not in the field can follow; measured reading targets and a worked example. Also (§12, 2026-12-02): the DERIVATION-CHAIN PROOF style (modelled on Wiles 1995): how to show a result as a chain of numbered statements, each justified by earlier numbers, so a reader who does not know the field can follow what is built from what. Use when writing or revising any paper in FourthAgePapers (or any other engineering-structure paper) that has running code behind a claim, whenever the draft is leaning on dense mathematical notation (Σ, ∫, custom symbols) to describe something that is actually a short function, whenever a section has more than one code Listing and you need to check none of them depends on invisible state from an earlier one, whenever the artifact is a console/REPL session rather than a function, or when the user says "show the code, not the maths" / asks how a CS paper should present code / asks to check a paper's code-block conventions.
version: 0.7.0
---

# CS Paper Code Conventions

The standing failure mode this skill corrects: writing a mechanism as a
mathematical formula (`H(w) = Σ_k ord(w_k)·95^(|w|−1−k)`) when the actual
artifact is eight lines of Python that already runs. That is leaning
mathematically on something that is not, in its native form, mathematics —
it is code. Established via direct research on real papers
(2026-09-19), not assumed.

## 0. Four real conventions, verified by reading the actual sources — not one

There is no single "how CS papers show code." Four different, equally
legitimate conventions exist, verified directly (not from memory):

**A — The software paper: no code in the body at all.**
Pedregosa et al., *Scikit-learn: Machine Learning in Python* (JMLR 12,
2011, `arxiv.org/abs/1201.0490`) — the paper most people cite as "the"
Python ML software paper — contains **zero code blocks**. Six pages,
all prose. The API is described entirely through inline `monospace`
identifiers in running text ("the central object is an `estimator`, that
implements a `fit` method... transformers... implement a `transform`
method"), one benchmark table, and "source code... can be downloaded
from `http://scikit-learn.sourceforge.net`." The paper describes the
*shape* of the interface; the repository is the code.

**B — The literate/annotated paper: the paper IS the notebook.**
Sasha Rush et al., *The Annotated Transformer* (Harvard NLP,
`nlp.seas.harvard.edu/annotated-transformer`) — a full re-presentation
of *Attention Is All You Need* — alternates markdown prose and complete,
runnable code cells, in the original paper's own order, each code block
placed immediately after the paragraph/equation it implements (verified
directly: `EncoderDecoder`, `Generator`, `Encoder` classes each follow
the one or two sentences of prose that motivate them, not a separate
appendix). Kept in sync with an executable `.py` via `jupytext` — the
paper *is* a notebook export, not a description of one. Original LaTeX
math is kept inline exactly as the source paper had it; the annotator's
own commentary is typographically set apart (blockquoted) from restated
original text, so a reader always knows which voice is speaking. Runnable
example code is gated behind a flag (`RUN_EXAMPLES`, `is_interactive_notebook()`)
so the paper can be read as a document or executed as a script without
forking the source.

**C — The mainstream ML paper: boxed pseudocode + a code-availability
statement, not literal source.** The convention used by the large
majority of NeurIPS/ICML-style papers: numbered, boxed `Algorithm`
environments in language-agnostic pseudocode (never a real language's
literal syntax), a one-line "Code available at [URL]" statement (often a
footnote), and, increasingly, a **Reproducibility Checklist** appendix —
a fixed list of yes/no/N-A items (data availability, hyperparameters,
compute used, seeds, number of runs) that a reviewer can scan without
reading the paper body. The checklist format is the closest existing
precedent to this project's own provenance-label system (`ESTABLISHED` /
`OURS` / `FIRST STATED HERE` / `THEORETICAL` / `THEORETICAL:CALCULATED` in
`FourthAgePapers/*/README.md` §2 or §0) — same job, per-component instead
of per-paper.

**D — The computational-algebra-system paper: a literal REPL transcript,
in the system's own language, not pseudocode and not a full listing.**
Bosma, Cannon, Playoust, *The Magma Algebra System I: The User Language*
(J. Symbolic Comput. 24, 1997 — verified directly, 2026-09-27) presents
its examples as bare interactive-session transcripts, prompt included:
input lines start with a literal `>`, followed by the system's own
printed output, exactly as a user would see it at a terminal (e.g. a
free-group element constructed, assigned, then echoed back by typing its
name alone at the next prompt) — not fenced as a language's syntax
block, not boxed as `Algorithm`, not narrated in prose first. This is
the natural convention wherever the "code" *is* a sequence of commands
typed at a live evaluator and the reader is meant to be able to retype
them at their own prompt and see the same output — the paper is a
transcript of a session, not a description of a program. Directly
relevant to this project's own console tools (`derivation`'s curses
SymPy console, `ptol.c`'s shell) — a worked example there is Convention
D, not B: show the literal prompt and its literal echoed result, not a
function definition.

A large multi-file simulation suite takes a fifth shape worth naming
separately from A, though it is a scaled-up case of A, not a new
convention: Jansen & Urbach, *tmLQCD: A Program Suite to Simulate Wilson
Twisted Mass Lattice QCD* (Comput. Phys. Commun. 180, 2009,
`arXiv:0905.3331` — verified directly, 2026-09-27), a gauge-theory
(lattice QCD) codebase paper, carries **no inline code at all** across
44 pages — the Hybrid Monte Carlo algorithm and its variants are
described in closed-form update equations (the physics, in real
mathematical notation, because the *algorithm* genuinely is math here),
and the actual C code is covered by ordinary software-manual sections
("Prerequisites," "Configuring the package," "Building and Installing,"
"Benchmark Executable") that tell a reader how to obtain, build, and run
the suite, never what any specific function's body contains. This is
Convention A pushed to its natural limit: when the codebase is large
enough that no excerpt would be representative, the paper stops trying
to excerpt it at all and documents the *installation and use* of the
whole thing instead — the same move scikit-learn makes at six pages,
here stretched to forty-four because the domain (lattice gauge theory)
needs that much closed-form setup before "how to run it" makes sense.

## 0b. Three more conventions, from the permutation/indexing literature (verified 2026-09-29)

Found by pulling the most-cited papers on permutations, string rotations and permutation-based
indexing and reading the ones that were open (`Ainulindale/references/permutation_papers/`;
citation counts are OpenAlex, 2026-09-29). Each one is a real, working way to show code in a
paper that is a storage/indexing mechanism.

**E — Named-step algorithm + ONE running example, in prose.**
Burrows & Wheeler, *A Block-sorting Lossless Data Compression Algorithm* (DEC SRC-RR-124, 1994;
2,352 cites; read in full, 8 pp.). The two procedures are "Algorithm C" (compress transform)
and "Algorithm D" (inverse), each written as numbered, bracket-titled steps — "C1. [sort
rotations]", "C2. [find last characters of rotations]", "D1. [find first characters of
rotations]" — in Knuth's style, with no code in any language. One example string, `abraca`,
is carried through EVERY step, and the intermediate matrix M is printed after C1, so a reader
can check each step by hand. Natural fit for a reversible mapping whose round trip is the
claim (string ↔ address): state the forward and inverse as two lettered algorithms and
hand-run one short string through both.

**F — Short-paper pseudocode + the enumerated table for a tiny case.**
Myrvold & Ruskey, *Ranking and unranking permutations in linear time* (Inf. Process. Lett.
79, 2001; 127 cites; read in full, 4 pp.). Pascal-style `procedure unrank1(n, r, π)` /
`function rank1(...)`, a two-sentence correctness argument, and a figure listing ALL 24
permutations of n=4 with their ranks (Fig. 1, Fig. 2) — exhaustive over the smallest
non-trivial case instead of sampled. The order of the permutations is *defined by the
unranking algorithm*, and the paper says so. Natural fit for any bijection over a finite set:
show the whole table at n=4 and let the reader see the bijection.

**G — The algorithm lives in a numbered Figure; the running example is a drawing.**
Amato & Savino, *Approximate similarity search in metric spaces using inverted files*
(InfoScale 2008; 111 cites; read). "Figure 1: Example of perspective based space
transformation", "Figure 2: Inverted file obtained for the running example", "Figure 3: Basic
searching algorithm using inverted files" — the pseudocode is boxed as a Figure and referenced
by number, and each experiment is a numbered performance figure. This is Convention C
(boxed pseudocode) with the running example carried by the same Figure sequence.

## 1. Which one to use — decide per component, not per paper

Do not pick one convention for the whole paper. Decide **per component**,
the same granularity the provenance label already uses:

- **Established, cited, off-the-shelf mechanism, ships from a library**
  (Miller–Rabin primality, sieve of Eratosthenes, WordNet lookup) → **A**.
  Name it, cite it, point at the file and function that calls it. Do not
  reproduce it as a formula or a listing — it is not this paper's
  contribution and re-deriving it in notation implies more originality
  than is true.
- **A short (≤ 40 line), OURS or FIRST-STATED-HERE mechanism that IS the
  paper's contribution** (the Horner hash, the pencil accessor, the
  combined-address construction) → **B**. Show the real function verbatim
  as a numbered Listing, immediately after the paragraph that motivates
  it, exactly as it runs in the repo today — not a paraphrase, not a
  formula standing in for it. If the mechanism only *becomes* clear by
  reading the code (e.g. why two prime tiers can't collide), the listing
  carries weight the prose can't.
- **A long or many-file mechanism** (the full monad, the box-kite module)
  → **A**, with a path + function name, same as scikit-learn's "download
  the source" move. A 40-line listing of a 2,000-line file is not
  transparency, it's a sample.
- **An open/THEORETICAL construction with no running code yet** → **C**'s
  pseudocode box, clearly labeled `THEORETICAL`, so a reader can see the
  intended shape without being told it already runs.
- **An interactive session at a live console/REPL is the actual artifact**
  (a `derivation` curses-console walkthrough, a `ptol.c` shell trace) →
  **D**. Show the literal prompt and its literal echoed output, not a
  function body — the point is "type this, see this," reproducibility
  at the prompt, not reproducibility of a definition.

## 2. Mechanical rules once a Listing (convention B) is chosen

- Fence it as real code (` ```python `), not a math block. If it isn't
  valid Python today, it doesn't get a Listing — it gets C's pseudocode
  box and the `THEORETICAL` label instead.
- Number and caption it: `**Listing 3 — token → prime address (`monad.py`,
  `_word_zero_idx`)**`. Reference it by number in prose afterward
  ("Listing 3 is what actually runs"), the same way de Marrais or any
  cited paper is referenced by name, not restated each time.
- One listing = one complete, runnable unit (a function or a small class),
  not a fragment that only makes sense pasted into a larger file. If it
  needs an import to run standalone, include the import line.
- State the source path and whether it is verbatim or extracted (this
  project's own `001_original_2026-05-27_word_zero_idx.py` header —
  "Extracted verbatim from `VAPMIP/monad.py` as it stood at commit
  `204c75d`... Confirmed byte-identical... today" — is the right model:
  it tells a reader exactly what they're looking at and how stale it
  might be).
- Reserve actual mathematical notation (Σ, Π, ζ, ↦) for results that are
  genuinely mathematics first and code second — a closed-form identity,
  a conserved quantity, a group-theoretic fact. A hash function, a sieve,
  a string encoder are code first; write them as code.

## 3. What NOT to do (the failure this skill exists to stop)

Do not write `H(w) = Σ_k ord(w_k) · 95^(|w|−1−k)` for something that is
`v = 0; for ch in w: v = v*95 + (ord(ch)-32)`. The formula is not wrong,
but it is the wrong register — it borrows mathematics's authority for
something that has no proof obligation, only a running-or-not obligation.
A reader who wants to check it has to re-derive code from notation instead
of reading the four lines that are already sitting in the repo. This is
the concrete thing to watch for when revising a draft: any Σ/Π/↦ block
that is describing a loop, not a theorem, is a candidate to become a
Listing instead.

## 4. Applying this to an engineering-structure paper specifically

For papers following the `CollatzShift`/"departure from the template"
posture (provenance label per component, no claim beyond what's proven —
see `FourthAgePapers/ScalarContextPropagation/README.md` §0), convention
B is the natural default for every `OURS`/`FIRST STATED HERE` component,
because the paper's whole posture is "here is the code, it works, look at
it" rather than "here is a proof." Convention A stays correct for every
`ESTABLISHED` component (don't re-derive de Marrais's box kite in
notation; cite it and point at `maths.py`). Convention C's checklist slot
is already filled by the paper's own desk-rejection gate (G1–G10) — do
not also bolt on a generic NeurIPS checklist; the project already has the
sharper, component-scoped version of the same idea.

## 5. The "perpetual now" — every listing is a fresh arrival, not a checkpoint

Named by Cody (2026-09-27): an old console RPG's opening-town NPCs still
say their day-one line if you walk back through after finishing the
game — that dialogue layer was never wired to the player's progress, so
it reads the same on visit one and visit forty. A paper's code listings
should have the same property, deliberately: **no Listing may assume
the reader is silently carrying forward variable values, object state,
or "what we did three listings ago."** Convention B (§0) already
requires each listing to be "one complete, runnable unit... not a
fragment that only makes sense pasted into a larger file" (§2) — this
section names *why*, and extends it past syntax into content: even when
a later listing genuinely consumes an earlier one's output, restate
that input inline (a literal value, a one-line stub, a `# from
Listing 3: addr = 91847...`) rather than relying on the reader having
mentally executed the paper in reading order.

The audience these papers are written for (§4 — "assumes minimal
knowledge of the codebase") is not assumed to have read every prior
page attentively or in one sitting. A reader who jumps straight to
Listing 7 because a citation pointed them there must be able to read it
cold, the same way a save file loaded mid-game still gets correct
dialogue in the first town. A paper that requires "you saw this mutate
in Listing 4" to understand Listing 7 has made the reader's position in
the document part of the program's state — the same "opaque, not
independently readable" failure this project's own papers exist to
argue against in the *model's* representations; the rule says the
prose has to clear that bar too, not just the mechanism it describes.

**Verification note (2026-09-27):** checked directly against the 8
papers fetched for `ScalarContextPropagation`'s citation pass
(`Ainulindale/references/cs_hashing_overhead/`) — Bloom 1970, Broder
1997, Weinberger 2009, Jégou 2011, Matias's FKS exposition, Mikolov
2013, Miller 1995, Elhage 2022. None of these actually carry a
sequential, multi-listing code narrative — they describe mechanisms in
prose plus closed-form notation (Convention A/C territory, §0), not a
run of dependent Listings — so this specific batch does not
independently confirm the pattern one way or the other. The clean
positive example stays the one already in this skill: *The Annotated
Transformer* (§0-B), whose per-class listings (`EncoderDecoder`,
`Generator`, `Encoder`...) each stand next to the sentence that
motivates them without requiring the reader to have run the previous
cell to follow the next one. Recorded here rather than overclaimed —
sound on its own technical-writing merits, but this citation batch
happens not to be where it was directly observed.

**Mechanical check**, when a draft has more than one Listing in a
section: read each in isolation, as if the ones before it didn't exist.
If it doesn't parse that way, it's carrying invisible reader-state —
restate the missing piece inline. A Listing may still *reference* an
earlier one by number in prose ("as in Listing 3") — that's citation,
not a dependency. Genuine pipelines are fine (Listing 5 really does
consume Listing 4's output); what's not fine is a *silent* one. Show
the seam.

## Sources (verified directly, 2026-09-19; §5 added 2026-09-27; Convention D added 2026-09-27)

- Pedregosa, F. et al. *Scikit-learn: Machine Learning in Python.* JMLR 12
  (2011), 2825–2830. `arxiv.org/abs/1201.0490` — read in full (6 pp.);
  confirmed zero code blocks.
- Rush, A. et al. *The Annotated Transformer.* Harvard NLP.
  `nlp.seas.harvard.edu/annotated-transformer` — fetched and parsed
  directly; confirmed prose/code interleaving order and the
  `jupytext`-paired-script production method.
- Bosma, W., Cannon, J., Playoust, C. *The Magma Algebra System I: The
  User Language.* J. Symbolic Comput. 24 (1997), 235–265. 874 citations
  (verified 2026-09-27). Downloaded and read directly
  (`Ainulindale/references/cs_hashing_overhead/Bosma_1997_magma_algebra_system.pdf`);
  confirmed the `>`-prompt transcript convention (Convention D) firsthand.
- Jansen, K., Urbach, C. *tmLQCD: A Program Suite to Simulate Wilson
  Twisted Mass Lattice QCD.* Comput. Phys. Commun. 180 (2009), 2717–.
  `arXiv:0905.3331`. Downloaded and read directly (same directory,
  `JansenUrbach_2009_tmLQCD.pdf`, 44 pp.); confirmed zero inline code
  blocks and the software-manual structure described above.
- The 8 papers in `Ainulindale/references/cs_hashing_overhead/` (Bloom
  1970, Broder 1997, Weinberger 2009, Jégou 2011, Matias/FKS, Mikolov
  2013, Miller 1995, Elhage 2022) — checked directly for §5's pattern;
  none carry a multi-listing code narrative, noted honestly rather than
  forced to fit.

## 6. Applying it to an API reference, not a paper (ValaQuenta, 2026-09-28)

The same conventions worked for an API reference site (Sphinx). Worked example:
`ValaQuenta/docs/gen_listings.py` builds `docs/listings.rst`.

- **A** for everything: the API pages name each function and point at its file;
  the README's Code Reference is an index (import path, one line, links), never a listing.
- **B** for five short OURS mechanisms, but *generated*, not pasted: the generator
  extracts each unit from source by name (docstrings removed, statements verbatim), joins
  it with exactly the constants and imports it needs so it is ONE self-contained unit,
  executes it cold in an empty namespace, and records the REPL output it printed. The
  page says "extracted", the line count and the source path. `tests/test_listings.py`
  re-runs the extraction and compares it to the real module, so a listing that stops
  running fails CI — the "perpetual now" rule (§5) enforced by machine, not by reading.
- **D** for the README's `>>>` session, which `tests/test_readme.py` runs as a doctest.
  Running it found a real bug the first time (registering 38 modules printed 38 lines).
- A listing that needs a class shell (a method) is shown inside a minimal `class X:` wrapper
  and labelled as extracted.

## 7. A white paper on a storage mechanism (HyperindexingSystem, 2026-09-29)

Cody, 2026-09-29: "this paper does not demand narrative. it's straight a white paper on
hyperindexing storage." What that changes:

- **No lineage story in the body.** How the idea was reached (tools used, videos watched,
  who suggested what) is not the paper's job; the premise, definitions, mechanism, measurements
  and limits are. Provenance survives only as (a) the premise citation under the title
  (here: Borges, "The Library of Babel", and libraryofbabel.info's About page + forum) and
  (b) the citation list, tagged built-against (no tag) vs `Post-Hoc:`.
- **Order of a storage white paper:** premise → definitions (address, chunk, layer) → the
  mechanism as Listings (B) or named-step algorithms with one running example (E) → the
  exhaustive small-case table (F) → measurements as `>`-transcripts (D) → limits and negative
  results stated as results → citations. The two orders in which the reader can be lost are
  "measurement before definition" and "claim before limit".
- **Convention per component (this paper):** the string↔address bijection → E with a running
  example (or B); the rank of a string within a composition class → F (n=4 table) ; the
  benchmark sessions → D; the 256-bit fold and any unbuilt construction → C, labelled
  THEORETICAL; established ranking/generation algorithms (Myrvold–Ruskey, Fisher–Yates,
  Burrows–Wheeler) → A, cite and point at the file.
- **Every number in the paper is a measured number** with its script path, or is labelled
  as arithmetic. A claim the code audit could not reproduce (2026-09-29: vocabulary-reduction
  factors, the spectral-range search, the 97% figure) is not in the paper as a result.

## Sources added 2026-09-29 (§0b, §7)
- Burrows, M., Wheeler, D. J. *A Block-sorting Lossless Data Compression Algorithm.* SRC-RR-124 (1994). Read: `Ainulindale/references/permutation_papers/Burrows_Wheeler_1994.pdf`.
- Myrvold, W., Ruskey, F. *Ranking and unranking permutations in linear time.* IPL 79 (2001) 281–284. Read: `MyrvoldRuskey_2001.pdf`.
- Amato, G., Savino, P. *Approximate similarity search in metric spaces using inverted files.* InfoScale 2008. Read: `Amato_Savino_2008.pdf`.
- Not opened (paywalled, listed in `FourthAgePapers/HyperindexingSystem/citations.md`): Sedgewick 1977, Durstenfeld 1964, Ehrlich 1973, Cover 1973, Manber–Myers 1993, Ferragina–Manzini 2000, Chávez et al. 2008, Fagin et al. 2003, Bayer–Diaconis 1992.

## 8. Papers written with an assistant (added 2026-10-14, Cody)

Standing rules for every paper the author now writes with a model, first applied to `FourthAgePapers/CollatzShift/paper/` (*A Bit Shift Wearing A Disguise*), which is the worked example.

* **The assistant note comes first, not hidden.** An opening box, before the abstract: the model's name and id; that a transformer wrote the paper with this skill running (link to the skill in ContextPlease); who the author is and what he is not; the author's method of NOT telling the model what result he is looking for, so he is not handed the answers he wants (stated as a safeguard, not a guarantee); and what kind of paper this is.
* **Labels and hedging.** `ESTABLISHED` (cited), `OURS`, `THEORETICAL`, `OPEN`; the suffix `:CALCULATED` goes on any result the paper's own code produces (CALCULATED is not DERIVED). Keep the academic hedging; do not drop an academic label because code exists, append `:CALCULATED`.
* **A paper that uses GenerationalLineage describes the engine in its own section BEFORE it presents results from it,** and says plainly that engine and paper share an author and an assistant.
* **Every paper ends with an appendix: what in ContextPlease was used, and what ContextPlease is** (a short purpose paragraph so any model can come up to speed with historical access, then a table of files, skills and scratchpads used, each linked).
* **FourthAgePapers holds two kinds of paper** (author's ruling, 2026-11-16): hypotheses under test (One Claim, One Engine, One Set of Notebooks, One Wiki, prediction first) and workbench papers for anything headed for arXiv that is not Ainulindalë or VAPMIP work. A results/code paper with no prediction is a Fourth Age paper of the second kind; there is no rule that a Fourth Age paper must carry a prediction. Say which kind in a scope section. Notation and Disambiguation (five labels; no tag = built against, `Post-Hoc:` = noticed afterwards) follow `ScalarContextPropagation` §2.
* **A code paper has no proofs.** Show the programs (B for short mechanisms, A for long files, D for transcripts). Generate the paper from the engines (`paper/make_paper.py`): numbers taken from fresh runs, listings extracted verbatim and executed cold, and a `--check` mode so the committed text cannot drift from the code.
* **Literature:** every download of another person's work follows the Literature Download Protocol (`ContextPlease/claude/references/INDEX.md`; copy beside the paper; verify each file by its title page), and requests carry a browser-style User-Agent.

## 9. What an introduction is (added 2026-10-15, Cody; measured on six published white papers)

**Rule.** An introduction is **the problem and the intended way around it.** It is not the paper. Cody's formula: the abstract states the problem engineered against; the introduction says how the author plans to avoid it; results follow the code, and the code follows the definitions, in the order the code runs (define the machinery, then employ it).

**Shape (what all six exemplars share).** (1) the constraint in the field, stated plainly; (2) why the existing fixes do not remove it; (3) "we propose X", one or two sentences; (4) optionally one payoff sentence. Target **250–600 words.** At most a two-sentence pointer to where the construction starts. The shortest and most-read exemplars (Transformer, Bitcoin) have no results section, no definitions and no roadmap.

**Never in an introduction (unless asked):** result tables or numbers beyond one payoff sentence; definitions of the mechanism; the history of the project; a contributions list that restates the whole paper; a section-by-section tour; anything that is not in the code being described. **Do not draft a paper the author has not discussed yet.** Take the author's content section by section; ask nothing that the repositories already answer (check git and the code first).

**Exemplars** (public works; copies and title-page verification in `ContextPlease/claude/skills/cs-paper-code-conventions/references/WhitePaperIntroExemplars/`, ledger rows in `references/INDEX.md`; introduction lengths from `pdftotext`, approximate ±10 %):

| paper | engineered against | proposes | results (in the abstract) | intro | results in intro? |
|---|---|---|---|---|---|
| Vaswani et al. 2017, *Attention Is All You Need* | recurrence is sequential, blocks parallelism | the Transformer: attention only | 28.4 BLEU WMT14 En→De (+2 over best incl. ensembles); 41.8 En→Fr single model, 3.5 days on 8 GPUs | ~280 words | one payoff sentence ("twelve hours on eight P100 GPUs") |
| Radford et al. 2018, GPT-1 | scarce labelled data; unclear objective and transfer | generative pre-training + discriminative fine-tuning, task-aware inputs | SOTA on 9 of 12 tasks; +8.9 % Stories Cloze, +5.7 % RACE, +1.5 % MultiNLI, +5.5 % GLUE | ~600 | yes, a closing results paragraph |
| Nakamoto 2008, *Bitcoin* | payments need trusted third parties; double-spending | peer-to-peer timestamp server, proof of work | none; a security condition (honest nodes hold the CPU majority) | ~270 | no |
| Stevens et al. 2017, *The first collision for full SHA-1* | SHA-1 deprecated yet deployed because a collision looked impractical | combined cryptanalytic attack; chosen-prefix PDF forgery | first SHA-1 collision; 2^63.1 compressions, ~6,500 CPU-years + 100 GPU-years; >100,000× faster than brute force | ~920 | mostly history of MD5/SHA-1 attacks |
| Nemec et al. 2017, *The Return of Coppersmith's Attack* (ROCA, CVE-2017-15361) | an entropy flaw in the primes of a widely deployed RSA library | practical factorisation from the primes' structure; fast fingerprint test | 1024-bit < 3 CPU-months, 2048-bit < 100 CPU-years (worst case); tens of millions of devices | ~950 | contributions list (4) + a section roadmap |
| Kocher et al. 2018, *Spectre Attacks* (CVE-2017-5753/-5715) | speculative execution leaks across protection boundaries | practical attacks combining side channels, faults, ROP | arbitrary memory read; Intel, AMD, ARM | ~1,900 | background; results later |

**Observation to keep.** In all six, the numbers sit in the **abstract**; the introduction repeats the problem at length with citations. Cody's structure (abstract = problem, introduction = how it is avoided) matches the Transformer/Bitcoin pattern; the longer papers add contributions, history or a results paragraph, which he does not want here.

## 10. The CS engineering white paper (added 2026-11-22, Cody; measured on `~/Desktop/Desktop Archive/thesearecool/`)

Cody's request: engineering white papers, from that directory, as the model for the VAPMIP paper (a Google engineer's reading: the work is good but needs to be an actual engineering white paper; CS framing only, no narrative, the code's own names). **Corpus:** 515 PDFs: `technical-whitepapers-master/` (150: Gregg on performance, Windows NT/Cutler design notes, xv6, Ousterhout, TCP Fast Open, the Linux scheduler, hardening and OWASP guides; 62 Polish security papers), `Blockchain-master/` (352) and `Crypto Info/` (13: Bitcoin, Tether, Chainlink, XRP, TON, THORChain, Hedera). 179 have a recognisable paper structure (an Abstract, or an Introduction and a Conclusion). Inventory: `references/thesearecool_inventory.tsv` (in `ContextPlease/claude/skills/cs-paper-code-conventions/`).

**What the 179 share (section headings found, share of papers):** Introduction 78 %; References 71 %; Abstract 64 %; Conclusion(s) 60-70 %; Background 16 %; **Related work 14 %**; Discussion 9 %; Design 7 %; Implementation 7 %; Results 6 %; **Evaluation 4 %**; Future work 4 %; Limitations 2 % (as a heading; the word occurs in about a third). Figures in about 80 %, tables in about 90 %. Median length: crypto/ledger white papers 24 pages (quartiles 15 and 37); systems and security papers 27 (16 and 79). A white paper is **mechanism-first**: it rarely carries a related-work section or an evaluation heading; a research paper does.

**Five skeletons found (take the one that fits; do not blend them):**
1. **Mechanism white paper**, Nakamoto 2008 (9 pp): one-paragraph abstract (the problem, the mechanism, the condition under which it holds); Introduction; then **one short numbered section per component of the mechanism** (Transactions, Timestamp Server, Proof-of-Work, Network, Incentive, Reclaiming Disk Space, Simplified Payment Verification, Combining and Splitting Value, Privacy); **a Calculations section that carries a literal C function and its literal printed output** (`AttackerSuccessProbability`, then the table for q = 0.1 and 0.3); Conclusion; 8 references. This is Convention B plus D inside a white paper, and it is the model for the VAPMIP paper.
2. **Attack / analysis paper**, *Decimalisation table attacks for PIN cracking* (13 pp): Introduction; the setting; the generation and verification techniques; the attacks, each its own subsection (initial, adaptive, offset adaptive); **Results; Prevention; Conclusions.** The "Prevention" slot is where a white paper states failure modes.
3. **Case study with tools**, Lozi et al. 2016, *The Linux Scheduler: a Decade of Wasted Cores* (16 pp): the finding; each bug as its own subsection (the Group Imbalance bug …); **Tools** (what was built to see it); **Lessons Learned.**
4. **Measurement-driven design**, *TCP Fast Open* (12 pp): the problem measured first; the design (the cookie exchange as numbered steps); server-farm issues; whole-page download performance.
5. **Systems description with a stability and attack section**, the Tangle (21 pp): general description of the system; weights; stability and cutsets; possible attack scenarios (each a subsection). Also: Zinke on system-call tracing overhead (51 pp: introduction, background, related work, the tools, performance test, conclusion and future work); Gregg's methodology papers (a method and a checklist, not an argument); Cutler's 1989 design notes (terse specification); Ousterhout's *Why Threads Are A Bad Idea* (a position, in slides).

**Rules for a CS engineering white paper (what to do with this):**
* **Order.** Title; the assistant note (§8); one-paragraph abstract; introduction of 250-600 words (§9); the **mechanism as numbered sections, one component each, titled with the code's own identifiers**; a **Calculations / Measurements section of literal code (B) and literal output (D)**; **Failure modes and limits** as a numbered section, stated as results; Conclusion; References; the ContextPlease appendix (§8).
* **No narrative.** No lineage, no how-the-idea-arrived, no analogy as argument. The corpus supports this: none of the five skeletons tells the story of the work.
* **Related work is a table, not a section,** if it appears at all (14 % of the corpus has the section): alternatives against the same problem, one row each.
* **Evaluation is a measurement section with transcripts,** not an evaluation chapter; every number has its script path; a number not reproduced is not a result.
* **Name things as the code does** (`ScaledMindEyeBoxkiteKernelMonad`, `WordNetBoxkite`, `BoxkiteOrbweaverMonad`, `Monad`, `LiveVocabulary`, `SedenionWindow`); a symbol not in the code is not used.
* **Length:** 9 to 30 pages; the Bitcoin paper is 9.
* **Skeleton for the VAPMIP engineering white paper:** 1 Problem and approach (abstract, introduction); 2 The address (the word-to-prime listing); 3 The context hash (`context_vector`, `context_code`, `gamma_radial`; the map); 4 The store (`monad3_c.bin`: layout, the repack, `ptol -M`); 5 The two webs (w_s picks a word, W_s places it); 6 The window (read, write, rescale, repass); 7 Learning (the live vocabulary, the usage statistics, the context gearbox); 8 Measurements (transcripts: bits per word, energy per reply, the learning curves, the F21 check); 9 Failure modes and limits (what does not yet work: prose, sense choice, the class backoff); 10 Conclusion; References; appendix.

**Sources (read directly 2026-11-22, `pdftotext`):** Nakamoto, *Bitcoin* (`Crypto Info/bitcoin-whitepaper.pdf`); Bond and Zieliński (Cambridge), *Decimalisation Table Attacks for PIN Cracking* (`technical-whitepapers-master/base/`); Lozi et al., *The Linux Scheduler: A Decade of Wasted Cores*; Radhakrishnan, Cheng, Chu, Jain (Google) and Raghavan (ICSI), *TCP Fast Open* (a Google engineering paper; skeleton 4); Popov (for Jinn Labs, v0.5, 2015), *The Tangle* (`Blockchain-master/tangle.pdf`); Zinke (Potsdam), *System call tracing overhead* (slides); Gregg's methodology papers; Cutler, *Windows NT Alerts Design Note* (1989, Windows Research Kernel licence); Ousterhout, *Why Threads Are A Bad Idea*. The share figures come from a heading scan of all 515 PDFs (first 60 pages of each), not from reading each one; a heading the scan cannot see (an unnumbered or image heading) is missed, so treat the shares as a floor.

## 11. The manual page family (added 2026-11-30, Cody; measured on 41 real man pages installed on the Yoga)

Cody's request: documentation-style writing, **in English a person who is not highly educated, and not in the field, can understand**, with a good selection of the **longest** man pages and the ones with the **most sub-pages** as models; `mount` and all of its sub-pages are the anchor example. This is **Convention H: the manual page family**. It is what Convention A ("name it, point at it") points *at*: where §0-A says "the paper describes the shape of the interface; the repository is the code", the manual is the thing that describes the interface to the person who has to use it. Use it for any tool, daemon, command or file format a user will run (PTorrent's `README.md` is written this way, 2026-11-30).

**What was measured.** `references/man_page_survey.py` renders each page and prints counts; `references/man_page_survey.tsv` is its output (re-run it on any Linux machine; the heuristic, syllables counted by vowel groups, is stated in the script). Selection: the **mount family** (mount(8) 2,503 lines and 14,259 words, umount(8), fstab(5), mount_namespaces(7), mount.cifs(8), mount.fuse(8), mount.ntfs-3g(8), mountpoint(1), findmnt(8), losetup(8): 12 pages share the `mount` name), the **families with the most sub-pages** (systemd 235 pages, git 186, openssl 65, dpkg 33, apt 19, ssh 14), and the **longest single pages** (git-config(1) 6,521 lines, systemd.exec(5) 4,313, bash(1) 6,678, rsync(1) 5,009, curl(1) 6,402, smb.conf(5) 11,021, postconf(5) 14,468, rclone(1) 53,477, ffmpeg-all(1) 49,196), plus short ones (mountpoint(1): 75 lines, one sentence of description; fstab(5): 153 lines).

**The family shape (what mount shows).**
1. **One page per command, one per file format, one per concept.** `mount(8)` is the command; `fstab(5)` is the file it reads; `mount_namespaces(7)` is the concept behind one of its features; `umount(8)` is the opposite command, named in the first paragraph. Sub-pages are split by **a different backend or audience** (`mount.cifs(8)`, `mount.fuse(8)`, `mount.ntfs-3g(8)` for each filesystem type), never just because a page got long; the parent has a section (EXTERNAL HELPERS) that says which sub-page to read. git does the same at scale: `git-<verb>(1)` per command, `gitglossary(7)`, `gittutorial(7)`, `gitrevisions(7)` for concepts.
2. **The sections come in a fixed order, so the reader always knows where to look.** NAME (one line: `name - what it does`), SYNOPSIS (the literal command forms), DESCRIPTION, OPTIONS, EXIT STATUS, ENVIRONMENT, FILES, NOTES or HISTORY, BUGS, SEE ALSO. The heading survey: 18 headings in mount(8), 13 in git-config(1), 10 in systemd.service(5), 11 in mountpoint(1). A short tool uses the same headings and a few lines each; a long one adds sections *between* these (mount(8) adds FILESYSTEM-INDEPENDENT MOUNT OPTIONS, LOOP-DEVICE SUPPORT), it does not reorder them.
3. **The first paragraph describes the world, then the command.** mount(8) opens: "All files accessible in a Unix system are arranged in one big tree, the file hierarchy, rooted at /. These files can be spread out over several devices. The mount command serves to attach the filesystem found on some device to the big file tree. Conversely, the umount(8) command will detach it again." The reader meets the idea (one tree, several devices) before the tool. mountpoint(1) says its whole job in one sentence.
4. **A literal example is followed at once by a plain sentence about it.** "`mount -t type device dir`" is followed by "This tells the kernel to attach the filesystem found on device ... at the directory dir. The option -t type is optional. The mount command is usually able to detect a filesystem." Example, gloss, default, in that order.
5. **What you need and what happens if you do not** are stated where the reader will trip: "The root permissions are necessary to mount a filesystem by default. See section 'Non-superuser mounts' below."
6. **Every option is: the flag as typed, one plain sentence, the default.** Exit codes are a list of numbers and meanings. FILES and ENVIRONMENT name each thing the tool reads or writes. BUGS states limits as plain facts.

**How plain are real man pages? Not very.** Flesch-Kincaid grade of each page's DESCRIPTION (first 600 words; a heuristic): **median 11.8, range 6.8 to 20.6** over the 39 of the 41 pages that have a DESCRIPTION section (mount.cifs(8) and smb.conf(5) do not). mount(8) 10.2 (15.3 words per sentence); umount(8) 10.8; fstab(5) **7.6** (13.6); mountpoint(1) 11.3; git-config(1) 12.1; systemd.service(5) 14.0; systemd.exec(5) 13.8; bash(1) 11.2; rsync(1) 16.2; find(1) 14.9; openssl(1ssl) 20.6; curl(1) **6.8** (15.5). The structure is the model; the wording is not. The lowest two (curl, fstab) are the nearest to what is wanted here.

**Rules for the plain-English manual (targets, not guesses: the numbers above are the baseline they beat).**
* **DESCRIPTION: grade 8 or lower; about 15 words per sentence or fewer; under 12 % long words** (three syllables or more). Measure with `man_page_survey.py`'s `reading()`; the worked example scores **4.6 / 10.2 words / 4.7 %**.
* **Say what it is in the reader's world first** (one folder holds everything; the page talks to the program), then the command. No history in DESCRIPTION: it goes in HISTORY.
* **Each new word is explained once, in the sentence that first uses it**, in the reader's words ("A token is a long random password for that one run."). The same word means the same thing everywhere; the code's own names are kept (`--engine`, `ptorrent.settings`), never renamed to be friendly.
* **A literal example, then one plain sentence about it** (point 4 above). Literal means the real command or text, exactly as typed, indented.
* **Say what you need and what happens if you do not do it** (the folder is missing: it stops and tells you; the token is old: you see this message, do this).
* **Every option: flag, one sentence, default.** Every exit code: number, meaning. Every file and environment variable: name, what it holds.
* **BUGS and limits are plain facts** ("A daemon that stops while a job is running puts that job on hold"), never apologies and never denials.
* **Same skeleton for every page in a family**, and the parent page names its sub-pages and when to read each.
* **No jargon the page has not defined; no "simply", "just", "obviously".** A sentence a reader has to read twice is two sentences.

**Worked example:** `references/ptorrentd.8.example.md` (ptorrentd(8): NAME to SEE ALSO, every section, plain English). Checklist for a new manual page: (1) NAME is one line; (2) SYNOPSIS is real, copy-and-run; (3) DESCRIPTION opens with the reader's world and passes the measure; (4) every literal example has its plain sentence; (5) options, exit codes, files, environment are complete and each is one line; (6) BUGS says what does not work yet; (7) SEE ALSO names the sub-pages; (8) run the measure and record the grade in the commit message.

**Sources (read directly 2026-11-30 on the Yoga, `man` plus `col -bx`; nothing copied except one short quotation, from `mount(8)`, util-linux, to show the opening move):** the pages named above, installed by the util-linux, git, systemd, openssl, dpkg, apt, bash, rsync, curl, openssh, findutils, tar, samba, postfix, rclone and ffmpeg packages; each page is the licence of its own package. The counts and grades are in `references/man_page_survey.tsv`, produced by `references/man_page_survey.py`.


## 12. The derivation-chain proof (Convention I; added 2026-12-02, Cody; read directly on Wiles, "Modular elliptic curves and Fermat's Last Theorem", Annals of Mathematics 141 (1995), 443–551)

Cody's request: show the mathematics as an **equation derivation chain**, "this is the exact reason I wanted engines made: so you can show me the maths", for a reader who is **wholly unfamiliar** with the subject (his words about Hamiltonian mechanics: "what it's built from, what it's used to build"). The model is the structure of Wiles' proof, not its content. The paper is in `ContextPlease/claude/references/wiles_flt_1995/` (copy `~/Desktop/SpaceClaude/literature/`; title page checked: "Annals of Mathematics, 141 (1995), 443-551"). Use this when the claim is "this follows from that": a derivation, a reduction, a construction of one equation out of others. Convention A–H say how to show code and manuals; this one says how to show a proof.

**What was measured on the paper (109 pages; `pdftotext -layout`, counts by regular expression, so approximate).** 48 distinct numbered statements (Theorem, Proposition, Lemma, Corollary; the numbering restarts per chapter as 1.1, 1.2 ..., with the introduction's as 0.1–0.6); **176 cross-references by number** inside the text (about 3.7 per statement); 97 numbered equations (1.1), (1.7); 210 bracketed citations to other works ([TW], [Ri1], [Fr]); 14 Remarks; 7 "We claim"; one explicit "Proof." marker per statement that has one.

**The shape, in the order Wiles uses it.**
1. **The whole chain is stated before any step is proved.** The introduction states the goal (Theorem 0.4: every semistable elliptic curve over Q is modular), then the one-line reduction that makes it matter (Theorem 0.5, Fermat's Last Theorem, follows by Frey, Serre and Ribet), then the two theorems that carry the work (0.2, 0.3) and names the chapter where each is proved. The reader holds the **map** before walking it.
2. **Every chapter opens by saying what it builds and who uses it.** "The main results needed are Proposition 1.2 which is used to interpret various generalized cotangent spaces as Selmer groups and (1.7) which later will be used to study them." What is **not** needed is said too ("this connection is not needed for the proofs of our main results").
3. **What is cited is separated from what is proved, at the point of use.** Theorem 0.1 is stated in full and attributed in the same sentence ("due to Eichler and Shimura for k = 2 and Deligne for k > 2"); a cited theorem is stated with its hypotheses and then used by number.
4. **Each statement has a number, a hypothesis, a conclusion; each proof cites earlier numbers by number**, and names a case split when there is one: the closing Theorem 5.2 splits on "ρ̄_E,3 irreducible" (then Theorem 0.2 applies) and "ρ̄_E,3 reducible" (then pass to the 5-division points, show ρ̄_E,5 irreducible, and apply Theorem 0.2 with p = 5). The last proof is **short**, because everything it uses already has a number.
5. **The failure is part of the record.** The acknowledgements and the "origins of this work" paragraphs say where the first argument failed (the Euler system argument; the problem found in 1993) and how it was repaired (the companion paper [TW]). Compare Prime Directive #2 (failures stay) and §8 (the assistant note first).

**Rules for a derivation chain in this project.**
* **Number everything, per section: S1.1, S1.2 ...; each equation gets a tag (1.3).** A statement is one of: **Given** (an input, labelled INPUT), **Cited** (from a named source, read now; title page checked), **Definition**, **Step** (a derived equality or inequality), **Check** (an independent computation of the same quantity), **Result**.
* **Every Step names its justification in the line itself:** the operation applied, and the numbers it uses: "(1.4) = (1.2) with m·dv in place of F dt, by F = ma [Given 1.1]". No step is justified by "clearly", "obviously" or "it is well known".
* **A chain page has three parts: the map (what is given, what is derived, which step uses which); the steps; the ledger** (every input listed; every step with its test id; every step that could not be made and why). The map is a table or a drawn graph, steps as nodes, "uses" as edges.
* **Computed against cited, step by step.** A numeric step shows the executed value next to the symbolic one and the difference (the symbolic check is a sympy `simplify` that returns 0, or a numeric residue with its tolerance). A cited fact is marked CITED and carries its source. An ASSIGNED value is marked ASSIGNED. This is Prime Directive #5 written into the layout.
* **The reader who does not know the field gets a primer first:** a chain-of-definitions page ("what it is built from", "what it is used to build"), every term defined once, in the sentence that first uses it, with a literal example (the §11 rule). The primer is itself a chain: each definition is numbered and the chain's steps cite them.
* **Show the engine's own output.** The derivation is produced by code that executes each Step; the page prints the code's output verbatim beside the line it checks (§0-B, §5: every listing reads cold). The code's own names are kept.
* **The last step is short.** If the final proof needs a long argument, the missing pieces are steps that were not numbered: number them.
* **Failure steps are chain steps.** A Step that does not close is printed as a Step with the residue and the diagnosis, and the chain's Result says what it does and does not establish. Never delete a failed Step to make the chain look closed.

**Worked example:** `FourthAgePapers/EquationSpace/derivation_chain/` (2026-12-02): the Hamiltonian primer and the ideal-gas chain. Generator: `derivation_chain_pdf.py`; the executed steps: `build_ideal_gas.py` and `hamiltonian_primer.py`.

**Sources (read directly 2026-12-02):** Wiles (1995), full text, 109 pages, from the author-hosted mirror at wstein.org (Math 252, Fall 2003); the numbers above come from `pdftotext -layout` and regular expressions. Nothing from the paper is copied except the titles of its theorems in one line each in the worked example. The Taylor–Wiles companion paper (Annals 141, 553–572) was not found as a free copy and was not read.
