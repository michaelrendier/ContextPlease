# 154 — The UNS arena: a coordinate system, and what it does not claim

| | |
|---|---|
| Written | 2026-12-10 (Claude Sonnet 5.5, at the author's request) |
| Code | `ValaQuenta/engines/foundations/uns/` (API: [ValaQuenta wiki/uns.md](https://github.com/michaelrendier/ValaQuenta/blob/main/wiki/uns.md)); the viewer `ValaQuenta/gallery/uns/canvas2d_uns_arena.html` |
| Confidence | ESTABLISHED coordinate geometry; the numbers are `:CALCULATED` (20 tests, 106 browser-against-engine comparisons) |
| What this page is not | not a derivation, not a claim about d\*, ln 10, the four faces, strata or string theory |

## 1. What was asked for

A coordinate system, not a transformer: a place to put points and curves, the radial complex spherical space the project calls UNS, to be put in a graphing calculator and rotated with the mouse. The author (2026-12-10): "a sphere is 2 angles and a distance to travel ... this must be an arena, not a particular cutout of that arena", and the engine is built in UNS coordinates, not in Add:Scale:Sign (that was an analogy used to pass context; ledger X-85 of [135](135_engine_findings_ledger.md)).

## 2. The arena

A point is a **depth** u and two angles. The depth is the logarithm of the distance, u = log_base(ρ / unit), so ρ = unit·base^u is never negative; u is negative inside the unit sphere and the centre is the one point with no depth. The **polar angle** θ runs from the +z axis (0 to π) and the **azimuth** φ turns round it from +x towards +y. Cartesian coordinates are a projection out of this: x = ρ sinθ cosφ, y = ρ sinθ sinφ, z = ρ cosθ. The maps are exact (largest round-trip error 2.8×10⁻¹⁵ over 2,007 points, the centre, the poles and the axes included). The same construction in n dimensions (a distance and n−1 angles) is in the code and agrees with the three-dimensional one at n = 3.

The **base** and the **unit** are parameters. The record's UNS divides by ln 10 (decades); here that is `Arena(base=10, unit=1)` and any other base can be used. Changing them multiplies the depth by a constant and moves no angle: the engine compares the placement of every curve under five bases and two units and finds identical angles and identical placement (the depth scales exactly by ln 10/ln base, error 4×10⁻¹⁵). So the base is a convention of the radial coordinate. It is not a quantity the picture depends on.

## 3. Flat curves

A flat curve is a curve that lies in a plane, and the arena shows it as it is: the point z = x + i f(x) goes on the **equatorial plane** (θ = π/2, φ = arg z, u from |z|). Nothing lifts it into a third axis. The ten curves of the author's graph (e^x, ln x, x², √x, x + 1, sin x, cos x, 1/x, y = 0, y = 1; window −3 ≤ x ≤ 6, −3 ≤ y ≤ 11) are placed this way: 51 crossings and tangent touches, each with native coordinates. Seen down the pole (the "top" view) the picture is the graph in log-polar form; seen from the side it is a flat disc, and the empty third axis is the point: these curves need two axes. Crossings found by scanning agree with closed forms that the scan was not given: e^x meets 1/x at x = W(1) = 0.567143, ln x meets 1/x at x = 1/W(1) = 1.763223, x² meets x + 1 at the golden ratio, sin x meets cos x at π/4.

## 4. The viewer

`gallery/uns/canvas2d_uns_arena.html`: raw Canvas 2D, no libraries. Drag to rotate (left-right turns about z, up-down tilts), wheel to zoom, double-click to reset to the isometric view (yaw 45°, elevation 35.264°), buttons for the top, front and side views, a three-axis gizmo in the corner, shells at whole steps of the chosen base, a switch between the decade (depth) radius and the linear radius, and the line Re z = ½. The page recomputes the ten functions, the native coordinates and the shells in the browser and compares them with the Python engine on load (106 comparisons).

## 5. What it does not claim

It does not say what an equation means, how many axes an equation needs, or why the record's UNS uses ln 10. The four values of d\* and the strata are not in the engine and nothing in the picture depends on them; if they are to be tested in this arena, the engine must not be given them. The next layer (author, 2026-12-10) is the classifier: from the terms of an equation, whether it is flat, how many orthogonal planes it needs and which terms say so.

*See also:* [133](133_canonical_maths.md) §1 · [96](96_the_riemann_fermat_horizon.md) · [137](137_the_circle_atlas.md) · [153](153_ainulindale_timeline.md)
