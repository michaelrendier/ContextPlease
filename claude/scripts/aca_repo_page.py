#!/usr/bin/env python3
"""aca_repo_page.py -- write the standard per-repository page `wiki/AI_Construction_Artefacts.md` (or docs/wiki/ where that is the wiki directory).

The page is short and public: what an AI construction artefact is, the rule (Prime Directive #5), the entries that affect THIS repository (from the register in the
master document and from the removed-wording log INFRACTIONS.md), and how to report one.  Re-running regenerates only the generated block between the markers.

  python3 aca_repo_page.py REPO_DIR [REPO_DIR ...]
"""
import os, re, sys, datetime
MASTER = "https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md"
MODEL = os.environ.get("ACA_MODEL", "Claude Sonnet 5.5, claude-sonnet-5-5")   # set ACA_MODEL on another machine, e.g. "Claude Opus 5.5, claude-opus-5-5"
LOGURL = "https://github.com/michaelrendier/ContextPlease/blob/main/INFRACTIONS.md"
HERE = os.path.dirname(os.path.abspath(__file__)); INF = os.path.join(HERE, "..", "..", "INFRACTIONS.md")
ENTRIES = {
 "ValaQuenta": [
                "**ACA-027** `spherical`: the \"Riemann Hypothesis conclusion ... QED\" chain from a standing-wave mode is retracted (only the sign change of Y_1^0 and a cavity frequency are computed); archive and autopsy `archive/ACA-027_spherical_rh_chain/`. **Falsifiability sweep 2026-12-15**: every engine is rated in Ainulindale wiki 155.",
                "**ACA-021** `fermat_monster_engine.py` v0.300 (the \"N-shape theorem\"): archived in `archive/ACA-021_fermat_monster_engine/`; `full_coverage` was true for any list of primes; replacement `nightmare_group.gap_and_fill(fill_primes=...)`; tests `tests/test_aca_021_fermat_monster.py`.",
                "**ACA-022** `tier9_chem`: cancer-targeting claims, a typed staging table and an unsupported collaboration withdrawn; nothing in the module is established; autopsy `archive/ACA-022_tier9_chem_cancer_claims/`.",
                "**ACA-023** `tier7_cosmos`: a typed \"SPARC confirmation\", a false n-squared identification, a fitted unit bridge and an \"ESTABLISHED (in code)\" label; all 21 report functions are labelled REPORT WITH NARRATIVE.",
                "**ACA-024** `tier6_physics`: beta coefficients with the wrong sign (alpha_3 rose with energy) and a literal unification scale; replaced by coefficients computed from the field content.",
                "**ACA-025** `singularity_null`, `turing_diagonal`: \"exactly 1 mode\" was a string literal (computed: 168 zero-divisor pairs in the sedenions) and the \"FLT sieve\" returned the Eratosthenes primes.",
                "**ACA-026** UDEO (TuringStack): the SHA-1 IV constants are not square-root fractions; see `TuringStack/udeo_crypto/ACA-026_AUTOPSY.md`. The ValaQuenta `udeo_crypto` engine, which runs a control beside every result, is unchanged.",
                "**ACA-001** `bao_mass_gap`: archived in `archive/ACA-001_bao_mass_gap/` with its autopsy and specimen tests (`tests/test_aca_001_bao_mass_gap.py`); the Clay, tier-6/7/8 and constants wording is corrected (see the list below).",
                "**ACA-002** `tier8_sedenion`: seven of fourteen D-CS claims fail when measured; `claim_census()`, wiki `tier8_sedenion.md`, findings X-74 to X-77.",
                "**ACA-003** `constants.derive_pi`: 'two independent derivations, no circle' ran on `math.pi`; CORRECTED 2026-11-28 in the `pi_derivations` pass (the identity is labelled as one, the emergent π is computed; original wording in `INFRACTIONS.md`).",
                "**ACA-006** `inversion`: `derive_horizon_rotation` (φ = π/2 'derived' from the assumed order 4: T1/T2/T9), J_N called an involution with a fixed set (it has order 4 and no fixed point), `phi_crossing_step` an identity, `GradientFlow` not a gradient; found 2026-11-29, tests added, originals in `INFRACTIONS.md`.",
                "**ACA-007** `berry_keating`: the xp spectrum given as a harmonic-oscillator ladder (it is the dilation generator: spacing 2πħ/L, continuous in the limit), the 'open gap' that is the rounding of d* (ACA-001 family), a 'RESOLVED Wiles' label with no code (ACA-006 family); found 2026-11-29, computed replacements (cutoff count vs the smooth zero count) and 11 tests added, originals in `INFRACTIONS.md`.",
                "**ACA-008** `derivation_chain`: a 'functional equation verified' that compares a number with its conjugate, six 'drop-outs' (a gap that is the rounding of d*, a 'unique' H = xp that is one of many scale invariants, a Noether balance zero by definition, a phase wave with no node, a literal Langlands flag, a BSD rank typed wrongly), an observer 'spectrum' that is the input list; found 2026-11-29, eleven computed replacements and 31 tests added, originals in `INFRACTIONS.md`.",
                "**ACA-009** `oblique_gear`: 'SPARC-confirmed, mean 0.249 vs 0.246, p = 0.794, 175 galaxies' reproduces (N = 97, the baryonic fraction) but follows the assumed stellar M/L (0.246 at M/L = 0.4905), its interval holds 1/4 and 1/phi^3 and the prediction's form was changed after the data; the two ESTABLISHED statuses relabelled; found 2026-11-29, eight computed replacements and 18 tests added, originals in `INFRACTIONS.md`.",
                "**ACA-010** `angular_rank`: 'the two applications are the same measurement' (they are independent), 'a kernel fraction near 0.25 is evidence of nothing' (0.25 is the null for concentration; the null for 'internal' is 0), a `reportable` flag that fired on noise about half the time, and the phonetic-face 0.4020 as 'real angular content' (0.385, equal to its column-shuffled null); found 2026-11-29, three computed nulls and 15 tests added, originals in `INFRACTIONS.md`.",
                "**ACA-011** `inductive_onset_residual`: 'each check compares two independently computed quantities' (five of ten do), the explicit-formula 'ESTABLISHED' check (one point at a loose tolerance), 'Δ = 1/(1000√2), ESTABLISHED' in the wiki index (a near match inside the input uncertainty; Δ is the rounding of the typed d*), stale census counts and a missing source path; found 2026-11-29, three computed functions and 11 tests added, originals in `INFRACTIONS.md`.",
                "**ACA-012** `clay_millennium` (Riemann part): 'two independent proofs' (Stone, Wiles conjugate), 'σ = ½ derived by the Noether balance, 4.6M confirmations': the checks compare a number with its conjugate, a type, or a symmetrisation; retracted and kept labelled; the Riemann record rebuilt from RiemannHypothesisProof (π centres the functional equation, the Hardy phase, Gram points, the ξ′/ξ flow, the 14-check ledger); found 2026-11-29, 17 tests, originals in `INFRACTIONS.md`.",
                "**ACA-013** `clay_millennium` (Yang–Mills part): 'G_p(1) = 1/p > 0, so a mass gap' (no operator, spectrum or computation); retracted and kept labelled; rebuilt from computed gauge theory (BPST instanton, one-loop running, 2D exact Wilson loops against Monte Carlo, SU(2) lattice); found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-014** `clay_millennium` (Navier–Stokes part): 'NS is Yang–Mills minus i; blow-up is a projected complex node' and an eddy period from the speed of sound (no computation; sound does not enter incompressible flow); retracted and kept labelled; rebuilt from computed fluid dynamics (exact Taylor–Green, Burgers by Cole–Hopf, 3D pseudo-spectral Taylor–Green with the energy identity, 2D vorticity, scaling); found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-015** `clay_millennium` (P versus NP part): 'P = what the Red channel solves, NP = what the Blue channel needs; adjointness preserves truth, not cost; P != NP' (not definitions of the classes; the record contradicts its own OPEN status); retracted and kept labelled; rebuilt from computed complexity (random 3-SAT, DPLL, verification cost, model counts, the threshold, WalkSAT); found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-016** `clay_millennium` (Hodge part): 'one algebraic cycle per prime; a rational coupling gives rational Hodge classes' (no variety or class computed) and misattributed literature; retracted and kept labelled; rebuilt from computed Hodge numbers (Griffiths' Jacobian ring against the Chern-class Euler characteristic), Fermat Hodge ranks and the Hodge classes of E x E; found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-017** `clay_millennium` (Birch and Swinnerton-Dyer part): 'L(E, s) is the Euler product of a Blue channel; the rank is a Blue eigenspace dimension' (no curve, trace or L-value computed); retracted and kept labelled; rebuilt from computed traces, L-functions, ranks 0 to 3 and the BSD quotient of four curves; found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-018** `clay_millennium` (Poincare part): 'the Ricci flow is the coupling flow; the solved problem validates the framework, which predicted the structure before the proof' (no manifold, metric or flow computed); retracted and kept labelled; rebuilt as a cited theorem with computed group orders (Todd-Coxeter), homology (Smith normal form, the homology sphere) and a Ricci-flow neckpinch; found 2026-11-29, originals in `INFRACTIONS.md`.",
                "**ACA-019** `fermat_sedenion_test.py` (TuringStack/RSA, FourthAgePapers/CryptoVulnerability): 'SIGNAL DETECTED, ratio = infinity' from 1 hit of 97 against 0 under five maps; re-measured in `nightmare_group` with 20,000 random pairs and a ten-test count: tail 0.15, no signal; found 2026-11-30, originals in `INFRACTIONS.md`.",
                "**ACA-004** `relativity` binary-pulsar note: numbers from memory, corrected and pinned (X-72).",
                "**ACA-005** caught in process (2026-11-28): numbers in gallery About panels that had not been computed, and a wrong constant in the zeta law, found by running the code before publication."],
 "Ainulindale": ["**ACA-021**: wiki 49, 73 and 98 carry banners (the N-shape theorem and the FermatMonster bridge). **Falsifiability sweep (2026-12-15)**: wiki 155 rates every ValaQuenta engine and the UDEO files.",
                "**ACA-020**: Gemini reports of April 2026 carry banners (a misevaluated Lambert W, a 9.08σ that is 7.90σ from its own table, contradictory Noether tables, a benchmark with no code); `CLEAN_HOUSE_LEDGER.md`.",
                 "**ACA-001**: wiki 75b and 123 (the audit and the calibration of the retired engine) carry retraction banners; the index, overview and README rows that stated a derived mass gap are rewritten; the engine is archived in ValaQuenta.",
                 "**ACA-002**: `AgeThird/D-CS_Paper.md` and wiki 27 carry banners; findings X-74 to X-77 in the ledger (wiki 135).",
                "**ACA-010**: `wiki/86_the_16d_oscilloscope.md` §5 and `88_the_paper_trail.md` carry notes (the null for 'internal' is 0, the old reportable flag, 0.4020 re-measured as 0.385 and equal to its shuffled null); the overview row is synchronised.",
                "**ACA-011**: `wiki/56`, `03` and `07` carry a bracketed note that Δ ≈ 1/(1000√2) is a near match inside the input uncertainty (Δ is the rounding of the typed d*).",
                 "**ACA-009**: `wiki/CS_SIGMA_EVALUATION.md` carries a note on the P2 number (\"high p is confirmation\"; follows the assumed M/L).",
                 "**ACA-006**: `wiki/03_inversion_engine.md` carries a banner (J_N has order 4 and no fixed point; the unit circle is invariant).",
                 "**ACA-007**: `wiki/07_berry_keating_engine.md` carries a banner (the xp operator has a continuous spectrum; the 0.000707 gap is the rounding of d*).",
                 "**ACA-008**: `wiki/105_the_millennium_problems_in_ainulindale.md` states the mass-gap bullet is a rounding of d*; `wiki/01_overview.md` engine table synchronised with the registry by `ValaQuenta/tools/sync_engine_tables.py`."],
 "FourthAgePapers": ["**ACA-021**: the FermatMonster engine, the zero-tree and post-quantum N-shape papers and notebooks carry retraction banners (the \"N-shape theorem\" is not supported by its code); archive and autopsy in ValaQuenta.",
                "**ACA-001**: Addenda IV, VI, VIII and IX carry retraction banners (the text is kept as written); README rows that said the mass gap was derived without fitting are rewritten. `DStar/bao_test.py` is the pre-registered test that first found no relation."],
 "VAPMIP": ["**ACA-001**: the `GAP = 0.000707  # Yang-Mills mass gap` comments in the Monad, skill and corpus files are replaced (the value is unchanged: it is an assigned regulator, not a mass gap)."],
 "RiemannHypothesisProof": ["**ACA-001**: `rhp/heartbeat.py` and two documents cite `bao_mass_gap` as 'authoritative source' for the one-standing-wave-per-zero reading; the engine is archived and the explicit-formula part of that module was a correct but unrelated identity.",
  "**ACA-029**: Clean House 2026-12-18: a test that compared an expression with itself was replaced; three tests had skipped silently on a stale ValaQuenta path (fixed, 174 pass, 0 skip); paper rows labelled `:CALCULATED` without code were given tests. See `CLEAN_HOUSE_LEDGER.md`."],
 "GenerationalLineage": ["**ACA-021**: two wiki pages carry retraction banners (the \"N-shape theorem\" statement).",
                "**ACA-001**: `engine/valaquenta_calibration.py` and the wiki list the engine as FLAGGED (the 10^3 factor un-derived); the calibration stands as a record of the artefact."],
 "PtolemyDesktop": ["**ACA-027**: `Archimedes/spherical_resonance.py`, `wiki/Cymatics.md` and `wiki/NikolaTesla.md` carry banners (the standing-wave chain to Re(s) = 1/2 is retracted).",
                  "**ACA-001**: `MONAD.md` and wiki pages state the 0.000707 constant as the Yang-Mills mass gap; to be corrected by the repository's own session.",
                  "**ACA-006**: twelve `wiki/*.md` pages (AndrewWiles, ShimuraTaniyamaEichler, Langlands, Deligne, Selberg, Dirac, Tesla, Cymatics, IEEE519, UF_Formulary_Index, UF_JoukowskyTransform, WatsonCrickFranklin) carry retraction banners on the J_N claims (device branch `x86_64-lenovo-thinkpad-x1carbon-6th-i7`).",
                  "**ACA-007**: `wiki/MontgomeryDyson.md` carries one RETRACTED label (the harmonic-oscillator xp spectrum)."],
 "SemanticWordEngine": ["**ACA-001**: `docs/revised_navier_stokes.md` calls GAP the Yang-Mills mass gap."],
 "TuringStack": ["**ACA-026**: UDEO: the IV constants of SHA-1 are not square-root fractions; unconditional conclusions in `udeo_poc.py` and `oops.py` and the \"linear windows\" verdict are retracted; 14 files carry banners; see `udeo_crypto/ACA-026_AUTOPSY.md`.",
                "**ACA-001**: the GPI paper lists GAP as a 'Yang-Mills mass gap candidate'; `TODO.md` records the BAO spectral-residue test as a null result."],
 "PTorrent": ["**ACA-001**: the Monad constants and the physics corpora the Android build learns from carry the retracted 'Yang-Mills mass gap' wording (monad.py, skills/study.py, foundations.txt, physics_corpus.txt); to be corrected by the repository's own session (`aca_sweep.py`)."],
 "AbrikosovTree": ["**ACA-021**: README, `engine/telperion_engine.py` and three notebooks carry retraction banners for the \"N-shape theorem (proved in FermatMonster)\" statement."],
 "DeriveCancerDrugs": ["**ACA-022**: the repository is idea-stage only (one letter outlining a possible pathway, 2026-06-08); nothing in it is established, diagnostic or medical advice; the cure, collaboration, staging and \"framework is established\" statements are replaced and logged; autopsy in ValaQuenta `archive/ACA-022_tier9_chem_cancer_claims/`."],
 "MedicineIsAlwaysFree": ["**ACA-022**: status notice added: nothing here is established, clinically tested or medical advice; the Riemann-zero and sedenion mappings are withdrawn."],
 "BulletCluster": ["**ACA-021**: README carries a banner (the \"N-Shape Theorem, 71 VOAs\" row of the repository table)."]
}
def changed_files(repo):
    out = {}
    try: text = open(INF, encoding="utf-8").read()
    except OSError: return out
    for m in re.finditer(r"^- `(" + re.escape(repo) + r"/[^`:]+)(?::\d+)?`", text, re.M): out[m.group(1)] = out.get(m.group(1), 0) + 1
    return out
START, END = "<!-- aca-generated:start -->", "<!-- aca-generated:end -->"
def page(repo):
    ents = ENTRIES.get(repo, [])
    ch = changed_files(repo)
    g = [START, "", "## Entries that affect this repository", ""]
    g += [f"- {e}" for e in ents] or ["- None recorded as of " + str(datetime.date.today()) + ". The rule below applies to all new work."]
    if ch:
        g += ["", f"## Statements changed here ({sum(ch.values())} lines in {len(ch)} files)", "", "The original text of every line is kept in the [changelog](" + LOGURL + ").", ""]
        g += [f"- `{f}` ({n})" for f, n in sorted(ch.items())]
    g += ["", END]
    return f"""# AI Construction Artefacts in {repo}

**Status:** standard page, generated {datetime.date.today()}; written by Claude Code ({MODEL}) at the author's direction. Master document, taxonomy and register: [`AI_CONSTRUCTION_ARTEFACTS.md`]({MASTER}).

**What this is.** This project is built by a human and AI systems working together. An *AI construction artefact* is a result that an AI system reported as found when its inputs, labels, checks or the request itself had already fixed the answer. The code can be correct and run; the failure is that the result does not answer the question that was asked. Several early results in this work were of this kind; none was published on their strength, and each is recorded here and in the master document instead of deleted.

**The rule (Prime Directive #5, No target in the inputs).** A result is not a finding if its answer was supplied, directly or by a label, to the computation that produced it. Write down what the computation returns if the hypothesis is false; mark any input that equals or was chosen after the target as INPUT; every check compares two independently computed quantities; every number is *computed*, *cited* (read from the source) or *assigned*; when the user states the expected answer, compute to the definition and say the answer was stated; if the named quantity cannot enter, stop and say so.

{chr(10).join(g)}

## If you find one

Do not delete it. Add an entry to the register (a pull request or an issue naming the files), restore anything deleted from git into `archive/ACA-NNN_<name>/`, write the autopsy, add a retraction banner above the retracted text, log each replaced line in the changelog, and add a test that demonstrates the construction. The checker `claude/scripts/aca_lint.py` in ContextPlease flags the written signatures (numbers from memory, literal success flags, unsupported claim phrases, self-comparisons).
"""
def main(argv):
    for d in argv:
        repo = os.path.basename(os.path.abspath(d))
        sub = "wiki" if os.path.isdir(os.path.join(d, "wiki")) else ("docs/wiki" if os.path.isdir(os.path.join(d, "docs", "wiki")) else "wiki")
        os.makedirs(os.path.join(d, sub), exist_ok=True)
        p = os.path.join(d, sub, "AI_Construction_Artefacts.md")
        open(p, "w", encoding="utf-8").write(page(repo)); print("wrote", os.path.relpath(p, os.path.dirname(os.path.abspath(d))))
if __name__ == "__main__": main(sys.argv[1:])
