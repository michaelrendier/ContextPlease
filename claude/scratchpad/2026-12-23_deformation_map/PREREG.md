# PREREG: the deformation map, brute force (2026-12-23). Written BEFORE any computation.

Cody's frame (2026-12-23): the scalar is not the mapping function; the map is context grouping -> deformation of the boxkite according to WordNet data -> readouts (the scalar is one). Read continuously (a curve over the parameter) and along a running text (a trajectory), not only as a snapshot. WordNet subtrees are the reference neighbourhoods; he expects them to overlap a lot.

## Objects
Context = a WordNet sense's exponent vector (19 compressed counts; the paper's map, 1,276 classes, 117,659 synsets). Strings = pencils r = 1..15 (7 stations each). Product structure = bracketing (132) x firing order (5,040). Grouping = assignment of the 19 relations to 7 stations (my mock-up placement is ASSIGNED; alternatives below). Readout = H(t) along the path t in [0,1] and derived invariants.

## Stages and predictions (what each returns if the hypothesis is FALSE)
S1 Response dimension. For every pencil r, every bracketing, a sample of firing orders (400 per bracketing; exhaustive only where S1 shows structure), the numerical rank D of the gradient of H over random phase vectors, with a perturbation control (a table whose one unit sign is flipped). PREDICTION from the record: D = 1 for pencils 1-8 for all bracketings and orders; D between 4 and 7 for pencils 10-15. FALSE if pencils 10-15 also give D = 1, then the continuous read adds nothing anywhere.
S2 Curve information. For D = 1 pencils H(t) = -cos(S t): the curve carries exactly one number. For D > 1 pencils: how many independent numbers the sampled curve carries (singular values of the curve matrix over random contexts). FALSE if that number equals 1 for every pencil.
S3 Context to deformation, fibres. For each of the 1,276 classes and each grouping/permutation tried, the deformation state (7 station sums, the phases, the curve). Count distinct states at 1e-6 and collisions. A deformation state is a function of the counts, so it CANNOT separate two senses with equal counts (the 13%+ rows that share an address): reported as a bound, not a finding.
S4 Neighbourhoods. Reference sets from WordNet hypernym subtrees (descendants of game.n.01, and a spread of other subtrees: animal, tool, vehicle, person, plant, food, building, ...). For each: the 19-D signature (mean exponent vector, enrichment per relation against matched background), the overlap matrix between subtrees, and how well the deformation readout alone predicts membership, against (i) the full class vector (upper bound for any count-based readout) and (ii) random subtrees of the same size and part-of-speech mix (control, 1,000 draws). Soft overlap is expected; no hard separation is predicted. FALSE if the readout predicts membership no better than the matched random sets.
S5 Running text. SemCor (sense-tagged Brown, in NonRepository/nltk_data/corpora/semcor.zip): each sentence becomes a sequence of classes -> a trajectory of the deformation state. Does a windowed state distinguish documents of different Brown genres better than the same trajectory with the senses shuffled within the genre? FALSE if it does not.

## Inputs, marked
CITED: WordNet 3.0 via NLTK and the paper's map (exponent vectors); the product, the one-phase law and the station rates as in the scalar_boxkite engine (paper section 9, record section 2). COMPUTED: every rank, curve, signature and score. ASSIGNED (not fitted): the mock-up grouping; the family wind rule; sample sizes (400 orders per bracketing; 1,000 control draws; t sampled at 64 points); seeds recorded in the scripts. Groupings learned from data (S3 variant) are selected by a stated criterion on one half of the synsets and scored on the other half; reported as chosen, not derived.

## Not claimed
No claim that a deformation readout identifies a sense or a neighbourhood. Equal counts give equal deformation: identity of the relation targets is outside this construction.

---
# ADDENDUM 2026-12-23 (later), written before the deformation measurements: what a single deformation does to the scalar

Cody's request: tag the longest text (done: the DSM-5, since the three larger .txt files are lexicon tables, not text); then with SemCor and the documented sense hashings find the RANGE of deformations, test each deformation individually against the scalar, see what each does at scalar 0, and over all possible scalars.

DEFINITION (ASSIGNED): one elementary deformation = a change of one relation's compressed exponent by +1 or -1 (the context moves by one step of the class graph); a general change between two senses is a set of such steps. A deformation touches the log-code by delta_i = +-ln p_i (CITED weights, p_i = 73 ... 167).
D1 Range. Per relation the observed exponent changes between (a) neighbouring classes, (b) consecutive tagged words in SemCor (gold senses) and in the tagged DSM-5. Reported as min, max, counts; the theoretical range is +-exp_max (measured WordNet maxima).
D2 Identity test. Predicted windspeed after a step, from the closed form w' = tanh(atanh(w) + 1/2 ln(1 + delta/L)), against the windspeed computed from the real exponent vector of the neighbouring class. FALSE (a bug) if any difference exceeds 1e-9.
D3 Scalar 0. The windspeed that describes each deformation applied at w = 0 (L = L_A): w_i = delta_i / (2 L_A + delta_i). Computed, not fitted.
D4 All scalars. The response curve of each deformation over w in (-1, 1), and how well the relations can be told apart from the response alone (smallest gap between relations at each base). PREDICTION: the 19 weights lie within a factor 1.2, so the scalar tells how many steps happened, hardly which relation. FALSE if the smallest gap between relations at the real data's bases is large compared with the data's own spread.
D5 Real text. Whether consecutive words differ by few deformations: the distribution of the number of relations that change per transition, and the median |delta w|, in SemCor and in the tagged DSM-5, against the same measurement with the order of the senses shuffled within each document (control). PREDICTION: consecutive words are NOT closer than shuffled ones (counts are generic). FALSE if they are clearly closer.
D6 Stations. How many stations a transition touches under the mock-up grouping, against how many relations changed.
NOT CLAIMED: nothing here is about meaning; tagging accuracy limits what the DSM-5 numbers mean (SemCor-measured: 42.9% on ambiguous words; only the confident tags are used for the DSM-5 transitions).
