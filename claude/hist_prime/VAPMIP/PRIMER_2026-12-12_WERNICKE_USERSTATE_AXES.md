# Primer 2026-12-12 (Yoga): Wernicke tests, UserState, the axis lists, DSM-5 neurotransmitters

Read after /clear. Companions: PRIMER_2026-12-10_* (basins, d*_RG, credscan), ContextPlease/Bleeding-Edge.md (notes for X1), the RESULTS_*.md in each directory named below. FIRST: Cody's rule of 2026-12-12: **follow instructions literally; add nothing; never hunt for sources for things he directs.**

## Aim and design (Cody)
* Bring an irrational mindset back to sanity, "Truth Be Told" style. **Sane vs irrational matters more than the emotions.** Cannabinoid receptors (CB1/CB2: anandamide, 2-AG, phytocannabinoids) stay: the funny, arbitrary, harmless irrational lives there.
* User State (read from the prompt) vs Ideal State: their difference selects Ptolemy's words. Emotions belong to the User State, not to Ptolemy. Most work is within 1 SD of the norm.
* Gate = Dijkstra's shortest path over reading-derived word probabilities (edge = -log2 P(next|word); path cost = bits). **His choice, cited as such.** Basins need per-emotion FACETS with gradients; two levels: a path across facets (the speech process) and a path of words within a facet. Pascal, "The Art of Persuasion" (Wight, Wikisource): know the person's principles AND what they love, join both.
* Two more mechanisms are planned and not built: one on standard deviations (the bell_curve engine), one on the Sanderson algorithm (arithmetic coding; Sanderson is the BRIDGE to it, not its originator, never Post-Hoc).

## Where things are (all under VAPMIP/Currentwork/)
| path | what |
|---|---|
| `Wernicke/swartz_harness/` | wrapper around Aaron Swartz's html2text, vendored UNALTERED (SHA-256 manifest checked on load); README holds the memorial; `SANITIZER_MISSES.md` M1-M8 |
| `Wernicke/basin_rain/` | gather_test 1-3: WordNet closeness gives signal only to 1 hop; a frequency list still wins; ~16-18 observed successors per word vs ~3,900 WordNet candidates at 1 hop |
| `Wernicke/tone/` | tone_test, goemotions_state_test (anger recall ~0.33, errors from polysemy: love/heart/scene/fit), leave_alone_test (distance from norm works, distance to an assigned ideal fails), genre_baselines, seven_census (no 7-way partition in WordNet/VerbNet/FrameNet/PropBank) |
| `Wernicke/noncommuting/` | commutator tests: POS gate aligned with WordNet flow; the REAL Broca gate (`context_pruner.coherent`) admits 84% because a focus with ONE non-zero entry matches any sparse vector |
| `Wernicke/word_paths/` | the Dijkstra demo: same endpoints give different cheapest chains per corpus |
| `UserState/` | the Nov 22-27 project: `prompt_to_state.py`, `recipes_v2.py`, `calib.json` (measured baseline/idle state, n=716), `axis_test/` (PREREG.md committed before the run; RESULTS) |
| `DSM5_NEUROTRANSMITTERS.md` | every neurotransmitter mention in the DSM-5 with line numbers |

## Key findings to carry
* The code's 7 (`user_state.py` NT) = OPI, GLU, GABA, DA, 5HT, NE, OXT; the Gemini primer's 7 = DA, 5HT, NE, OXT, GLU, GABA, CB1. DSM-5 support: DA and 5-HT strong (5-HT: the one passage on impulsive aggression, L27396); CB1/CB2 one explicit passage (L29561); opioid one or two; NE weak; GABA/GLU indirect; **oxytocin zero**. Not in either 7 but supported: **acetylcholine** (anticholinergic psychosis and delirium), **hypocretin/orexin**, **cortisol/HPA**. No DSM-5 passage cites a paper.
* Three lists A (+ORX), B (+GLU), C (+OXT) share DA, 5HT, ACh, CB, CORT, GABA: statistically indistinguishable for "needs calming" (AUC 0.59). Unsigned distance from the norm cannot tell play from threat (0.49). **Signed, each meter works**: CB high -> amusement 0.88; ACh low -> confusion 0.77; OXT high -> love/caring 0.72; CORT high -> needs-calming 0.71; 5HT low -> needs-calming 0.70; DA high -> positive 0.67. ORX fires in 3% of comments; GLU is collinear with NE/GABA. **Next: a signed, pre-registered test** (play = CB up with ACh/CORT quiet; threat = CORT up, 5HT down). Pick the list on design grounds.
* The estimator's weak link is anger (recall ~0.33) and polysemy (no sense disambiguation).
* `bell_curve` (standard deviation engine) lives in `ValaQuenta/engines/statistics_and_signal/bell_curve/` since the 2026-11-30 restructure; `VAPMIP/user_state.py` loaded it by the old file path and had failed to import since then (fixed, both paths tried).

## Rules and data
* Credential scan before every push: `ContextPlease/claude/scripts/credscan.py`, global hook `~/.githooks/pre-push`; never `--no-verify`. A probable live leak: PtolemyDesktop/CONTEXT_PRIMER.md line 11 (Cody revokes at GitHub; history is not rewritten).
* Licences for downloads: `~/.clauderc_licenses` `@LIC_EMOTION_LEXICONS`. Data (outside every repo): `~/Documents/Collections/{StanfordEncyclopedia,EmotionLexicons}`; novels read in memory from zips in `~/Documents/Literature-Fiction/eBooks`. `$PROJ/DataSets` is a symlink to an UNMOUNTED drive: never write through it.
* monad3_c.bin read-only; WordNet.bin (VAPMIP/Currentwork/NewSynsets) is the test target.

## Not done / open
Signed pre-registered axis test; per-facet gradients; sense disambiguation scored on GoEmotions; the user-state tilt of the word path (mixture of per-facet models, smoothing for unread bigrams); the in-situ `.ptorrent` evaluator test on the SEP corpus (design discussed, no code); LeanScratch has no remote; BulletCluster_pages (gh-pages) has an uncommitted change that removes the favicon link from three pages (left alone).
