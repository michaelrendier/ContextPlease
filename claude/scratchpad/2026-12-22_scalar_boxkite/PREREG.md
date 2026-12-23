# PREREG: scalar_boxkite engine (Cody's Scalar Boxkite, WordNet 19D only), 2026-12-22

Written BEFORE any code. Engine: ValaQuenta/engines/sedenion_algebra/scalar_boxkite/. Scope: the WordNet 19-relation design only (VerbNet is a later,
separate discussion). Hard line: imports the Cayley-Dickson table (cdp.py: the doubling rule) and nothing of De Marrais's box-kite structure.
Cody's request (2026-12-22): Full Engine Protocol; visuals of every object at work: the Blackjack group, the pencil/hyperstring with its connection
points, a windspeed slider with anchoring, deformation in real time, and where the 19 relations sit. He asked to SEE where the 19 live in the kite.

## What the sources say (read now, 2026-12-22)
- Paper v4.0 sections 9.1-9.8, 11; Tuning-the-Engine pages 30, 40, 41; Boxkite-Deformation-Record-2026-10-12; Boxkite-Catalog; blackjack_pencil.py.
- GAP 1: nothing in the paper or code places the 19 relations on the sedenion labels. The 19 counts become 19 prime exponents (an address) and fold into ONE
  scalar, the Gamma-Radial Windspeed w. The kite sees only w. The engine therefore shows the 19 where they really are (their exact contribution to w) and
  carries an explicit OPEN placeholder for a placement; it does NOT invent a placement.
- GAP 2: Phi_w (sail pressure -> strut angle) is unbuilt. The deformation shown is the paper's PROXY (station phases, H, Joukowsky crossing), labelled so.
- GAP 3: the literal Joukowsky reading z -> z + c/z, c = H/q(w) was measured NOT to reproduce the tear-off claim (c -> 0 as w grows; real ZDs stay ZDs).
  It stays in as a data point.
- DISCREPANCY: bench blackjack_pencil.py builds F21 from x^3+x+1; the 21 sign-free maps of the current table are the x^3+x^2+1 group (overlap 3). Recorded, not edited.

## Inputs, marked
COMPUTED: the doubling table; the 168 line-preserving maps; the sign-free set; every station product; H; the sign vector eps (measured by two-station probes,
 NOT supplied); the windspeed fold; the 19 contributions; the primes (from a sieve).
CITED (paper, read today): RELATION_METHODS order; CONTEXT_PRIMES[:19] = 73..167; compress_count = round(log2(n+1)); gamma_radial = tanh(0.5 ln(L/L_A)),
 L_A = sum over the 18 non-hyponym relations of ln p; Noether path phi_k = t (pi/2)(k+1)/7; station-unequal wind r_k = (k+1)/7 (1 + d u_k); Joukowsky c = H/q, q = rho w^2/2.
ASSIGNED: rho = 1; the map from the slider w to the path parameter t = (1 + w)/2 (a display convention, not a law); the seed for random unequal wind u_k.
NOT AVAILABLE: WordNet data in the ValaQuenta venv, so the paper's recorded windspeed("tree") = -0.151155 is NOT re-checked here. Reported as unavailable.

## Claims, and what each returns if FALSE
T1 table == doubling rule (compare printed De Marrais table is the other engine's job; here: associativity fails, alternativity holds only for octonion sub-table).
T2 168 line-preserving maps; 21 sign-free (checked directly: table[P i, P j] == (s, P k)); closed; orders 1/3/7 = 1/14/6; transitive on the 7 struts.
   False -> a different count. Control: a table with one unit sign flipped must give a different (conjugate) sign-free set.
T3 stabiliser C3 of a strut splits pencil(s) stations 1+3+3. False -> other orbit sizes. Control: a non-sign-free C3 (outside F21) need not preserve it.
T4 H = -cos(sum eps_k phi_k): eps MEASURED from two-station probes, then compared on 200 random phase vectors. False -> error >> 1e-12.
   Control: a shuffled eps must fail by a large margin. Perturbation: moving one phase by delta moves H by the predicted amount only.
T5 scalar wind moves one signed phase; struts 1,3,6 pinned under the Noether path, 2,4,5,7 swing; station-unequal wind reaches 1,3,6 (swing > 0).
T6 anchoring: 128 subsets -> 7 distinct groupings. False -> another number.
T7 windspeed fold: tanh(0.5 ln r) == (r-1)/(r+1); anchor vector gives w = 0 exactly (BY CONSTRUCTION, labelled so, not a finding); rapidities add under velocity addition.
   Perturbation: the 19 contributions sum to L_c exactly; zero counts give no contribution.
T8 Joukowsky: f(zeta) = f(c/zeta); c/(c/zeta) = zeta; fixed point sqrt(c); f not an involution.
T9 bracketing: pencils 1, 2, 4, 8: one-phase law for all 132 bracketings; pencil 10: for none (records bench 13). False -> other counts.
Every test must be able to fail; the shuffled-eps, flipped-sign and perturbed-input controls are in the test file.

## Out of scope / open (stay open)
Phi_w; why the sign vectors are Hadamard rows (fitted, not derived); where the 19 relations sit on the labels; VerbNet; A-Matrix windspeed.
