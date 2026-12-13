# 148 — The Two Trees engine (ValaQuenta `two_trees`)

| | |
|---|---|
| Status | **Built 2026-11-30 (0.1, floor OPEN).** Re-measures the Two Trees code that lived in AbrikosovTree, RiemannHypothesisProof and VAPMIP; the loose `telperion.py`, `zero_lattice.py` and the renders are not yet ported |
| Code | `ValaQuenta/engines/riemann_and_primes/two_trees/` (14 equations); tests `ValaQuenta/tests/test_two_trees.py`; notebook `ValaQuenta/notebooks/engines/33_two_trees.ipynb`; API page `ValaQuenta/wiki/two_trees.md` |
| Not to be confused with | the Tolkien correspondence ([47](47_the_two_trees.md)), the Broca/Wernicke trees, and the L_(I\|O) intertwiner |

Telperion is the primes, Laurelin is the factors, the Mingling is {0, 1}. What the engine computes (all `:CALCULATED`): the partition by two methods, the three crossings of running primes and running composites at n = 9, 11, 13 (composites exceed primes at every n to 10⁶ after 13), the first Cayley-Dickson dimension where the norm fails (16) with the 42 / 7 / 84 / 336 zero-divisor counts, the Dirichlet split T = −ζ′/ζ, L = ζ − 1 − T to 10⁻¹⁸, the unfolded zeros (mean n − w_n = 1.375 as the counting formula predicts), the primes on the Niemeier-gap residues mod 16 (3/8, as Dirichlet's theorem gives), the factor census.

Findings that correct the older text: (1) the Dirichlet L is not "the composites": it has weight 1 − ln p on every prime; the split of ζ is by weight; (2) B + R + M = 1 is an identity of the definitions; (3) the twist Θ(k) = k × 22.5° and the windings are assigned inputs; (4) the author's seven Fano lines are a Fano plane in the cyclic labelling and do not close in the engine's Cayley-Dickson labelling; (5) the share of silver-leaf primes is a property of mod 16. Open: any map from an integer to a zero-divisor pair.
