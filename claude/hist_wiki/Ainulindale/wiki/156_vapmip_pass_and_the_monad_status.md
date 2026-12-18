# 156 — The VAPMIP pass: where the Monad lands

| | |
|---|---|
| Written | 2026-12-15 (Claude Sonnet 5.5, `claude-sonnet-5-5`, at the author's request) |
| Code | `VAPMIP/` (88 root Python files, 563 in all, 363 commits, 20 GB with data); the overview `VAPMIP/docs/wiki/The-Monad-Through-Its-Incarnations.md`; the four measurements `ContextPlease/claude/scratchpad/2026-12-15_falsifiability_sweep/vapmip/exp0..exp3` |
| Confidence | the measurements are `:CALCULATED` (independent labels, baselines, nulls); the grades are the assistant's reading; depth is stated per row |
| What this page is not | not a judgement of the mathematics behind the project, and not a statement about intent |

> **Assistant note.** Same standard as [wiki 155](155_falsifiability_sweep_valaquenta_and_udeo.md): every engine is asked whether its output can differ from what was wanted, whether its checks can fail, and whether its prose matches its numbers. VAPMIP was read through its own paper (`paper/Forward_Propagation_of_Information.md`, which already has a section "Failure modes and limits"), its changelog, its git history, its tests (run: 194 passed in 25 s, working tree unchanged), a static scan of all its code (317 flags, most of them constant getters), and four new measurements. Nothing in VAPMIP was changed by this pass; its README declares it proprietary, and the findings below are reported, not fixed.

## 1. The measurements (what the Monad's reading does)

| test | result |
|---|---|
| resolution of the 19-number word vector | 117,659 WordNet synsets take **1,276** distinct vectors; 39 % share one vector; 4.3 bits per synset |
| topic: 6-way Brown genre, 60-word windows, 5-fold | chance 0.167; Monad sentence vector **0.390**; WordNet 45-field count of the same first senses **0.441**; bag of words **0.718**; shuffled-label null 0.14 |
| sense choice: SemCor, 1,500 polysemous nouns and verbs | random 0.243; **first sense 0.677** (what the sentence reader and the C read); Lesk 0.348; **the Monad's cold `UsageStore.disambiguate` 0.549**; 19-vector nearest to the sentence 0.164 (my test, not a claim of the repository) |
| orbweaver reply vs prompt | depends on the content words; **order-blind** (dog bites man = man bites dog; shuffled prompt = same reply); all seven `audit` checks pass for every prompt including nonsense |
| C voice, `ptol -turn` / `-say` | `-turn` echoes the prompt's words into slots; `-say` (legacy) returns unrelated rare words; the selection still shells out to `ptol_layer.py` |

## 2. Ratings

| component | grade | depth | evidence |
|---|---|---|---|
| `wordnet_boxkite.py` (19-vector, lossless address, `gamma_radial`) | B | P | exact deterministic functions of WordNet; measured resolution above |
| `sentence_context.py` | B | P | first-sense stub is declared; order-blind sum; "in" resolves to `inch.n.01`, "read" to the noun |
| `Currentwork/UserState/vocab_store.py` (`disambiguate`) | A | P | can be wrong, and measured to be: below the first-sense baseline on a cold store |
| `scaled_boxkite_orbweaver_monad.py`, `weave_cycle.py` | B | P | the audit measures wiring and cannot fail unless the wiring breaks (stated in the file) |
| `sedenion_window.py`, `tone_chord.py`, `lyndon_conjugation.py`, `numeric.py`, `tenseplan.py` | B? | M | tests pass; not read function by function |
| `harness.py` | B | P | engineering plumbing; `ok=True` means handed off (`spooled` counts as ok), not learned |
| `monad_harness.c`, `ptol.c` | B | P | C-Python parity tests pass; geometry mode works; legacy voice and `ptol_layer.py` dependency measured |
| `monad.c`, `monad.py`, `lshs.py`, `rotary_*`, `ZD_*`, `VQ_*`, `RF_monad.py` | C | M | earlier incarnations; metaphor-heavy docstrings; not read function by function |
| `Currentwork/UserState`, `Wernicke/{basin_rain,noncommuting,tone,word_paths,typical_steps}` | A | M | pre-registered probes and reported nulls (a frequency list beats WordNet closeness; the real Broca gate is no better than random); not re-run here |
| `skills/` (`meaning.py`, `fermat_lattice.py`, `github.py`, `search.py`) | B/D | P | see 3 |
| `tools/eval_checkpoint.py` | B/D | P | see 3 |
| `engines/e01..`, `SemPriCon`, `FourthAgePaper/ScalarContextPropagation`, galleries, `outreach`, `PtolC/corpora` | not rated | - | not reviewed in this pass |

## 3. Findings (reported, not changed)

1. **A failing check reads as safe.** `skills/meaning.py: meaning_check` and `skills/fermat_lattice.py: fermat_check` catch every exception and set the result to 0.0, so an engine that cannot load returns label `clear` / "no resonance with war geometry". A failure and a negative result are indistinguishable.
2. **A verdict branch that cannot change the verdict.** `tools/eval_checkpoint.py` (copy in `Currentwork/Wernicke/src/`): `elif not in_natural_band: verdict = 'PASS'` and the final `else: verdict = 'PASS'` are the same; the entropy and Gini bands never affect the verdict, only `poll_pct` does.
3. **A tautological test.** `tests/test_sedenion_window.py:205` asserts `st.n_tokens == st.n_tokens` under the comment "his own speech does not feed the statistics"; the line two above asserts the opposite direction (the user's speech feeds them). Which speech should not feed is the author's call.
4. **Narrative claims with no test**, in the old text: `CHANGELOG.md` v2.0.0 ("the mathematics spoke ... four words from conservation law, not from training data"); `PtolC/README.md` ("It is an LLH", "Not assigned. Forced."). These describe an event or a law; no function tests them.
5. **Documents that name the old defaults.** `PtolC/ptol.c` header still describes `-say` as the sentence creator's voice; the default has been the child's voice since 2026-11-25 (`/legacy` reaches the old one).
6. **`weave_cycle._store` imports `vocab_store`**, which lives in `Currentwork/UserState/`, not the repository root: it works only when that directory is on the path.
7. Already honest in the repository: the paper's section 11 lists the replies as not good English, the first-synset C reading, the lossy store, the one-meter user state and the choices that are not measurements; the orbweaver file says its replies are not claimed to be good English.

## 4. Where it lands

See section 8 of the overview. In one sentence: a working, offline, reproducible pipeline whose reading is WordNet's first-sense structure summed over the content words; real but modest signal; no demonstrated advantage over a plain count of WordNet's own fields; the replies depend on the prompt's words and are not English; the open questions are decided by tasks and baselines fixed in advance.
