# De Marrais / Boxkite reading notes (2026-12-16). NO BUILD until Cody says go.
Read in order: 8 papers, his Scalar Boxkite, comparison pages. Status marked per source.

## P1  arXiv math/0011260, "42 Assessors" (2000) - READ IN FULL
Table: plain Cayley-Dickson (Tony Smith / Lohmus); index of product = XOR. Engine test: doubling rules reproduce his 16x16 table.
O-trips (1,2,3)(1,4,5)(1,7,6)(2,4,6)(2,5,7)(3,4,7)(3,6,5). 28 S-trips listed p.7. 15 points / 35 lines / 15 planes.
Zero rule: (A,B)(C,D)=0 <=> (A^C)-(D^B) = (A^D)-(C^B) = 0 ; lemma A^B = C^D.
Production rules: #1 third assessor (E,F) from the two XORs (Three-Ring Circuits); #2 skew-symmetric twisting (exactly one of the two swaps zero-divides);
  #3 every assessor is in exactly 2 of the 7 GoTo lists. #0 "Seinfeld production": whole system from one o + one S (not 8, not 8+o).
Exogamous Moieties: assessor = one o (1..7) + one S (9..15). Behind the 8-Ball: index 8 never appears.
GoTo table p.22: 7 O-trips x 4 trios (1 zigzag + 3 trefoils) = 28 trios, x 6-cycle = 168. Automorphemes listed. Osiris partition p.26.
6-cycles: zigzag dududu (all edges -), trefoil dduddu (2 '+', 1 '-'). Edge '+' = same internal sign, '-' = opposite.
STRUT TABLE p.30 (A,B,C | D,E,F ; struts AF BE CD ; ABC = triple-zigzag sail, DEF = zigzag vent):
  I   3,10  6,15  5,12 | 4,13  7,14  2,11      GoTo 7,6,4,5
  II  1,11  7,13  6,12 | 4,14  5,15  3,9       GoTo 3,2,6,7
  III 2,9   5,14  7,12 | 4,15  6,13  1,10      GoTo 5,4,2,3
  IV  1,13  2,14  3,15 | 7,11  6,10  5,9       GoTo 1,3,5,7
  V   2,15  4,9   6,11 | 3,14  1,12  7,10      GoTo 4,1,6,3
  VI  3,13  4,10  7,9  | 1,15  2,12  5,11      GoTo 6,1,2,5
  VII 1,14  4,11  5,10 | 2,13  3,12  6,9       GoTo 2,1,4,7
Parts per kite: 4 sails (1 zigzag 3 trefoil), 4 vents, 3 struts, 3 tray-racks (square frames; 4-cycle lanyards, two per rack).
Slash product (A+B)(A-B) has index 8+s. All nonzero assessor products lie in {1,s,8,8+s}. Strut-end products: index s (same sign) or 8 (different).
Lanyards: zigzag 6; trefoil 6; tray-rack 4; 10-cycle (pyramid on tray-rack); box-kite 12; waltz band 6 (perimeter, 2 modes);
  cat's cradle (+ edges only, all U or all D); 12-bead strand without clasp; one unnamed "Missing Link"; "butterfly" 4-cycles (UUDD or UUUD).
Seinfeld hyperplanes p.38-39, nine cases with counts: line/strut plane 24; line/mismatched-edge 24+24; strut plane/mismatch 12; strut/strut 6;
  triple of strut planes 1 (6-cycle); line/tangled triad 48; strut plane/triad 24; line/4-space 12; strut plane/4-space 6. 42 in all (7 kites), map 2 ways onto assessors.
Recombinant DNA p.39-43: twists on consecutive strut-pair dyads (strut-signature cycle-ordering) give struts of all 6 other kites; worked example kite III.
Table dependence p.44: flip signs of units 3,6,5 (or 10,15,12) and kite I gets all trios zigzag. Lanyard theory depends on the table: fix and record it.
Also: 2 mis-signed triplets against Moreno's mapping ((3,4,7),(3,6,5)); 8-Ball O-copies are "flowmorphs" of the octonions; PSL(2,7) = Klein x cyclic-7 x triangle dihedral.
Part IV = heuristic (catastrophe theory, Muses numbers): not engine mathematics. 'zip' toy dynamics p.12-14: zip(A,B;x)*zip(C,D;y).


## P2  math/0207003 "Flying Higher" (2002) - READ IN FULL
16D part: strut constant s; inner XOR of every vertex = 8+s; struts give index 8 pair or index s pair. NATO triplets per sail: ADE, FDB, FCE. ABC trip-sync; table-driven CD by quadrants I-IV with 'trident' sign rules; CD written (A,B)(C,D)=(AC+DB, DA-BC) for unit indices.
16D sedenion table with its 35 triplets on p.12 (engine cross-check). 24 DMZ pairings per kite (12 diagonals x 2 sails). 2^n formula 6(2^(n-1)-4).
32D+ (kite-chain middens, sand mandalas, emanation tables, 'mule trains'): outside the 16D engine.
## P3  math/0403113 "Box-Kites III" (2004) - READ IN FULL
Edge signs: '-' on ABC and DEF, '+' on the other 6. Kite I (A,B,C)=(3,6,5), (F,E,D)=(4,7,2). Sails ABC, ADE, FDB, FCE; vents the other four. 21 8-less S-trips appear once each in the ABC sails.
Octonion counterfeits (GoTo): sail -> 7D index set. Sail ABC sign-switched: 3-cycle, not a group.
Lariats: each sail gives 2 'Quizzical Quaternion' sets (2x4x7 = 56); strut pair + 8-ball {R,8,X,S} gives a 'Mock Octonion' table (21 in all); generic 8x8 table printed. R = real axis, X = 8 xor S, upper case = o+S '/', lower = o-S '\'.
Switching Yard: 16x16 table of {R,8,X,S, three struts x 4 diagonals} per s (7 isomorphic); 48 zero cells = the 12 edges.
'Trigram currents': edge signs of a sail as a 3-bit code; toggling all signs: zero-division state (---,-++,+-+,++-) <-> lariat state (+++,+--,-+-,--+). Tray-racks in lariat state give 2 of the 4 terms of the orthogonal strut.
Trip-Sync Property + full synchronization table by kite and sail (p.4): in ABC all 4 trips keep orientation; other sails reverse 2. Engine test against that table.
## P4  math/0603281 "Presto! Digitization I" (2006) - READ IN FULL
Three path types between strut opposites, (Z,z) zigzag end, (V,v) vent end, upper = U-index: V*Z = v*z = S; Z*v = V*z = G; Z*z = v*V = X (=G+S). ZD-free quaternion {0,G,S,X}.
Lowercase products along the outer blue hexagon positive counterclockwise (a*d=e); uppercase reversed; abc/ABC ccw, def/DEF cw.
Twist: if (U+L)(U*+L*)=0 then (U+L*)(U*-L)=0 too; lands in another kite, same Cawagas loop. Kite S' twisted to = L-index of the perpendicular's Vent Assessor.
Tray-Rack flow is 3+1 (L-bit ccw on 3 sides); 'Royal Hunt' diagrams; V* and H* twists act like a triplet on strut constants; PSL(2,7) 'Twisted Sisters' diagram (4 in centre).
Lanyards: Quincunx (5 assessors, 10-cycle), 'Bicycle Chain' (all 12 diagonals, 3/4 tray-rack scans joined by '-' edges).
Appendix: his signed-product routine M(L,R) (LotusScript) and emanation-table code = an INDEPENDENT oracle for engine sign tests.
The rest = semiotics (Greimas square) application.
## P5  math/0703745 "Placeholder Substructures I" (2007) - READ IN FULL  << cleanest construction spec
CDP rules: R0 trips persist; R1 i_L * i_G = +i_(G+L), L<G; R2 (a,b,c) cyclic+ -> (a, c+G, b+G). Octonions 1+3+3; 'bad trips' (1,7,6),(3,6,5). Trip_(N+1)=4*Trip_N+2^N-1.
T1 no dyad wholly < G. T2 G never in a ZD. T3 if (a+A)(b+B)=0 then (a+A)(b-B)!=0. T4 the two diagonals of one plane never DMZ. Strut opposites never DMZ.
T5 third assessor: W index = |U^v| = |u^V|, w = |u^v| = |U^V|. T6 twist products (16D holds).
T7 U = L ^ (G+S). Zigzag: all 3 edges '-' (opposite inner sign); Trefoil: the 2 edges at the zigzag-shared vertex are '+'.
Each sail = 4 quaternion copies: (a,b,c),(a,B,C),(A,b,C),(A,B,c). L-labels: zigzag trip (a,b,c) CPO on A,B,C, strut opposites F,E,D; trefoils (a,d,e),(f,d,b),(f,c,e). 'Slipcover' moves of S in the Fano diagram.
Three Viziers: VZ1 v.z=V.Z=S; VZ2 Z.v=V.z=G; VZ3 V.v=z.Z=X. Catamaran (= tray-rack) named for the orthogonal strut (AF <-> square BCED); opposite sides twist to the same kite, adjacent sides to different ones. Lanyards incl. 'Blues' (two 6-cycles on the '+' hexagon), 'Bow-Tie' (2 sails, 5 assessors, knot in zigzag).
NOTE: T7 writes U = L ^ (G+S) with G=8.
## P6  0704.0026 "Placeholder II" - READ IN FULL
16D restated: Fano with S in centre gives a kite; L-index trips; Three Viziers signed-true in 16D; emanation table S=1 printed (6x6, row/col order 2,4,6,7,5,3; 24 filled; long diagonals blank) = direct engine check.
Zigzag product example S=4: (i1+i13)(i2-i14)=0 emanating C. Theorem 8: ET filled cells multiple of 24. Appendix B: Type II kites (two struts reversed) exist only 32D+; all 16D kites are Type I. Rest = 32D+ fractals.
## P7  0704.0112 "Placeholder III" - READ IN FULL
Restates CDP 2 rules, Viziers, edge currents '-' on zigzag+vent (6), '+' on 6 others. Rest = 32D+ recipe theory / meta-fractals. Nothing new for 16D.
## P8  0804.3416 "Voyage by Catamaran" (2008) - READ IN FULL
Twist: L (or U) swap between assessors sharing an edge, sign flip: (A+a)(B-b)=0 => (A+b)(B+a)=0; lands in other kite. Opposite edges of a catamaran -> same kite, same edge-sign. Twist along edge AB -> kite S = L-index of D (strut opposite of the sail's third C). 16D: every L-index of a kite is the S of a reachable kite.
(assessor, (S,X)) 'mast and keel' twists give the other assessors => BROCADE: all 42 assessors on one kite. TABLE 1 sedenion brocade (7x7, cell = S + vertex letter) = direct engine check.
Each catamaran: L-product orientation ccw on 3 sides, reversed on the '-' side; orthogonal to AF, BE, CD the reversed edges are DE, FD, EF. Royal Hunt diagram.
Fano/PL/DX lemmas (Klein group of label exchanges); Types III/IV impossible. HBK spandrels, octonion 'eggs', cowbirding = 32D+. Semantic application = semiotic square / bricolage.
## PAPERS COMPLETE (8 of 8). Scope for his 16D engine: P1,P3,P5 carry the construction; P2,P4,P6,P8 give checks; 32D+ material outside.

## Project side - read 2026-12-16
Read: box_kite/maths.py, ValaQuenta/wiki/box_kite.md (parts), pencil_hyperstring.md, Boxkite-Catalog, marrais_boxkite_catalog, Relational-Atlas, Deformation-Record (body), wiki 41, Driving-the-Boxkite, scalar paper v4.1 ss2.5, 9.1-9.2, 9.6-9.8, clauderc blocks.
Not read in full: Scaled-Kite-English context page, emerger, bracketing_firing_order engine, notebooks, gallery pages.
DISAMBIGUATION
 De Marrais kite: 6 assessors (L,U) per s, U=L^(8+s); relation = two-factor xy=0; octahedron. ENGINE SUBJECT.
 Scalar Boxkite (his): pencil(s) = 3 axes + pivot (8,8^s) + 3 shadows; 7-factor ordered product read Re = H; wind (Gamma-Radial Windspeed, wordnet_boxkite); no assessor plane; static; never a zero divisor. NOT in engine.
 Scaled / Mind's Eye: De Marrais kite moved by G2 as a live state; consumer of the engine. 
 Words: 'strut' = label s (project) vs the 3 axes (de Marrais; engine must use this and call s 'strut constant'); lanyard (de Marrais closed ZD path) != pencil HyperString; box_kite (a,b) = plane e_a,e_(b+8), de Marrais (L,U) = (a,b+8).
 Where they meet: pencil(s+8) = chart s six assessors + (s,8); pencil(s) axes = kite s strut lower pairs.
 Kernel e_b: RETRACTED as defect 2026-10-13 (quaternion-line bracket); Cody's call. Handover 2026-12-16 calls it unfixed without saying this.
 G2 flows / 2688 group / exp(theta e8): project measurement (battery), not in de Marrais's papers.
