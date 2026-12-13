# 151 — The Equation Network and the Reach Ledger: Deriving the Archimedes Equations from Ĥ_RB, Reassessed

| | |
|---|---|
| Scope | the 503 rows of the Archimedes `CANONICAL_MATHS.md` ledgered against a grammar fixed before the run; which are reached by an executed derivation and from which generators; the density and orientation of the equation network; what the Gamma function, the σ-output and the constants change in the EquationSpace paper (tests 1–9) |
| Origin | the author, 2026-12-02: "find a derivation from H_hat_RB to every equation in the Archimedes folder in PtolemyDesktop, including the fractals … a hypercomplex network nodal with connecting edge graph 'tree' … reassess the work with this context"; "is that hypercomplex network dense with connecting lines or sparse but hyperoriented?" |
| Predecessors | `FourthAgePapers/EquationSpace/` (README and tests 1–9), [97](97_units_as_the_equation_index.md), [148](148_the_gamma_function_in_the_red_blue_pair.md), [150](150_the_scalar_output_of_h_rb_hat_and_the_irrational_constants.md), [14](14_redblue_hamiltonian.md) |
| Code / data | `FourthAgePapers/EquationSpace/reach_ledger.py`, `render_graph.py`, `18_registered_reach_ledger.md`, `19_results_reach_ledger.md`, `ledger/reach_ledger.csv`, `ledger/equation_graph.json`, `images/archimedes_equation_network.svg` |
| Confidence | the counts and densities: ESTABLISHED (computed; the edge definitions are the author-of-the-test's choices) · "Γ is the ADD↔SCALE interface": ESTABLISHED as the Mellin–Barnes identity, `INTERPRETATION` as a reading of the paper's open "interface operator" · the facets of Ĥ_RB: still named, not derived |
| Last verified | 2026-12-02 |

![the Archimedes equation network](images/archimedes_equation_network.svg)

## 1. The answer to "derive every equation"

Not achieved, and not achievable as stated from the evidence here. A fixed grammar (ADD = D, SCALE = θ = xD = i·xp, SIGN = P; the dilation flow of R̂; Hamilton flow; the Mellin pairing; the prime sum) was registered, then every row was run through it. **28 of 503 rows (5.6 %) are reached by an executed derivation whose output satisfies the row**; **none of the 28 needs ℘, the prime sum or Γ**; none of the 140 engineering rows is reached (the table defines them as empirical). The other 475 are placed with a reason (other physics 155, definition/identity 125, engineering-empirical 85, field-space 66, numerical 23, statistical 19, empirical constant 2, unparsed 4). The registered LG2 (40–80 % SCALE-covariant) failed: 96.2 % are, so covariance is the floor and not a discriminator. Details and the derivations: `19_results_reach_ledger.md`.

## 2. The network: sparse, one-directional, not aligned with the octonion addresses

On the definition network (A uses a symbol that B defines) the density is 0.63 % (1,556 edges, 499 rows), the reciprocity 1.2 %, the largest strongly connected component 103 rows (name collisions, 73 symbols with several defining rows). On shared symbols the density is 5.4 %, falling to 0.1 % when three shared symbols are required. The fractal catalog: 0.17 % of formula pairs share a loop skeleton (4,500 skeletons for 6,268 formulas). So the network is **sparse and strongly oriented**; it is **not** oriented along the octonion-half addresses beyond chance (same-address share 25.2 % against 26.6 ± 1.7 %). SIGN-covariance occurs only together with SCALE (addresses e4 and e5 are empty; e1 has two rows).

## 3. What the new context changes

- The "interface operator" of test 5: Γ, as the overlap between the ADD and SCALE eigenbases (e^(−x) = (1/2πi)∫Γ(s)x^(−s)ds, verified to 10⁻²⁷ or better), with the SIGN phase e^(iπs/2); the quarter turn Q squares to the parity P on x^s, closing the 2026-11-20 open item as an identity.
- The σ = 0 → σ > 0 selection is measured: the participation ratio of the primes falls from 20 to 6.76 at σ = 1 and to 1 by σ = 20.
- σ is an inverse temperature (the primon gas, [150](150_the_scalar_output_of_h_rb_hat_and_the_irrational_constants.md) §10), and the independent constants span the occupation-number axes of a free Hamiltonian whose degeneracies are the integer relations.
- Unchanged: the equations are reached by the grammar, not by Ĥ_RB's own structure (EQ4, LG5); the facets are named, not derived.

## 4. Not shown

The fractals and the 65 Python formulas are placed (test 5), not derived. The edges are definitions chosen here. No claim is made that a different grammar, or the author's own drawing of the tree, would not reach more.
