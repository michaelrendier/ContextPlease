# 149 — Pivots, Crossings, Intersections and Above/Below: Many Definitions, Three Jurisdictions

| | |
|---|---|
| Scope | twelve definitions of a pivot for three struts that need not meet; definitions of crossing, intersection, chirality and above/below; the same questions for moving origins in Minkowski space (special relativity) and for the zero of the phases in the scalar boxkite's tension law |
| Origin | the author, 2026-12-02: "as many different functions and definitions of a pivot, crossing, intersection, above or below … within the jurisdiction of this equation … variable zeros require variable axes and variable intersection mechanics"; "special relativity is the relationship between two moving points of origin" |
| Predecessors | [147](147_orthogonality_and_the_emergence_of_i.md) §11 (Hilbert–Schmidt and the moving pivot), `VAPMIP/docs/wiki/Boxkite-Deformation-Record-2026-10-12.md` §2 (the tension law) |
| Code | `ValaQuenta/Testing/test_pivot_definitions.py` (E1–E5, M1–M4, T1; all pass) |
| Confidence | the properties and counterexamples: ESTABLISHED (computed; the three optimiser-based pivots carry the solver precision, shown) · "which definition is the right pivot": not decided, it depends on what the pivot must do (§5) |
| Last verified | 2026-12-02 |

## 1. Rule for a pivot

A definition is a pivot only if it is equivariant under the group of the jurisdiction, consistent (it returns the common point when the struts meet), independent of the labels, and continuous. A definition that fails is listed, not dropped.

## 2. (E) Three struts in Euclidean R³: twelve definitions

Least squares to the lines · the same weighted by length² · centroid of the six vertices · centroid of the three centres · mean of the three common-perpendicular midpoints · circumcentre of their "miss triangle" · geometric median of those midpoints · minimax distance to the lines · minimum sum of distances · centre of the enclosing sphere of the vertices · moment balance (the central axis of three unit forces along the struts) · "two struts cross, project that point on the third".

- **E1, equivariance** (25 random skew kites): nine of the twelve are equivariant under rigid motion, scale and relabelling to 10⁻¹⁵; the three optimiser-based ones (minimax 5.8×10⁻⁴, minimum sum 3.5×10⁻⁴, enclosing sphere 8.6×10⁻⁴) are equivariant as definitions (convex problems) and carry the solver's precision. (The first solvers, Nelder–Mead and a slack-variable SLSQP, were 0.07–0.15 off: artefacts, replaced by an annealed soft-max.) The last definition is label-free by construction and rigid and scale equivariant.
- **E2, consistency.** When the three struts do meet at q, the line-based definitions return q whether or not the segments are centred on the crossing. The **segment-based ones do not** when the arms are unequal: centroid of the six vertices, centroid of the three centres, centre of the enclosing sphere, moment balance. The pivot of the lines and the centre of the figure are different things.
- **E3.** The mean of the eight octahedron face centroids is the vertex centroid, to 10⁻¹²: faces add no new pivot.
- **E4, continuity and spread.** The ratio |Δp|/|ΔS| is 0.29–0.77 for all twelve. The mean distance between the definitions grows with the skew: 0.0000 (struts concurrent), 0.042 (skew 0.05), 0.159 (0.2), 0.304 (0.5), 0.813 (1.0). By the result of 147 §11 the spread of outputs under a half-turn is twice this: **the choice of definition is an uncertainty of the output** whenever the struts do not meet.
- **E5, crossing, chirality, above/below** (tested on constructed cases): miss distance |(c_j − c_i)·(d_i × d_j)|/|d_i × d_j| equals the distance between the closest points, and is 0 for concurrent struts; the crossing parameters give where on each strut the closest points lie (inside or beyond the end); the **chirality** sign[(c_i − c_j)·(d_i × d_j)] of an oriented pair is unchanged by rotations and flipped by a mirror; over/under for a viewing direction is the sign of (a − b)·v at the crossing; the number of octahedron faces whose inner side contains the pivot (8 = inside): every definition lies inside the octahedron in at least 95 % of 40 skew kites; the vertex centroid in all 40.

## 3. (M) Moving origins: Minkowski R^(1,2)

Special relativity relates observers whose origins move; the transformation is a Lorentz transformation plus a translation of origins (the Poincaré group), a boost being a rotation by an imaginary angle (K² = +1 where a rotation has J² = −1). The pivot of three worldlines must be covariant under that group.

- **M1.** The Euclidean least-squares point is **not** Lorentz covariant (worst error 4.9–6.2 over 60 random boosts + translations). The event minimising the sum of squared **proper distances** to the worldlines, each judged in its own rest frame (for a timelike line the orthogonal complement is spacelike, so this is a genuine minimum), is covariant to 7×10⁻¹³.
- **M2.** The closest events of two skew timelike worldlines are **always spacelike-separated** (400 of 400): the common perpendicular lies in the orthogonal complement of a timelike plane. The first version of the test expected some timelike pairs and was wrong (kept as found). So which closest event is "above" has **no invariant answer**: a boost reverses the time order in 400 of 400 pairs (relativity of simultaneity). The interval is invariant.
- **M3.** A forward boost about the event A and the reverse boost about B leave a translation (Λ⁻¹ − I)(A − B) (zero for a shared origin): the return comes back only about the same origin. The axes of a boosted frame are orthogonal for η and not Euclidean-orthogonal: the form must be named.
- **M4, an invariant above/below.** For a worldline and an event p with foot proper time τ₀ and proper distance d, the worldline is **below** p for τ < τ₀ − d, **beside** it for |τ − τ₀| < d, **above** it for τ > τ₀ + d. τ is the worldline's own proper time, so the three ranges are invariant under every Lorentz transformation (200 cases, random boosts and translations).

## 4. (T) The tension law: the zero of the phases

The deforming equation H = −cos(Σ ε_k φ_k) (record §2): the swings of H along the Noether path reproduce the record from the product of the box-kite module itself (struts 1–7: 0, 1.2225, 0, 2.0, 0.3765, 0, 1.2225). The sign sums Σε are {1, −1, 1, 7, 1, 1, −1}: **never 0**, so a common shift of the phase zero φ_k → φ_k − δ changes the argument by δ·Σε for every strut. **Moving the zero of the phases is a deformation.** The reference δ* = Σεφ / Σε restores the rest tension H = −1 (checked on struts 2, 4, 5): the variable zero and the deformation are interchangeable.

## 5. What this does not decide

Which of the twelve is the pivot depends on what the pivot must do: if it must be a property of the lines, only the line-based ones; if it must be the centre of the figure, the vertex centroid; if it must survive a change of observer, the proper-distance minimum (M1). The anchor (where the pathway starts and the string attaches) is a second variable zero that this page does not define. `INTERPRETATION`: an anchor is a pivot plus a direction of travel; not tested.
