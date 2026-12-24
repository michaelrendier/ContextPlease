# What a single deformation does to the scalar (2026-12-23)

Data: the paper's WordNet 3.0 sense map (117,659 synsets, 1,276 classes), SemCor (gold senses, 188,425 consecutive-word transitions), and the DSM-5 text tagged by the unsupervised tagger (99,711 transitions from unambiguous or confident tags). Pre-registration: PREREG.md (addendum). Scripts: wsd.py, eval_semcor.py, tag_text.py, deform_study.py. Numbers: deform_results.json, response_curves.json.

## The tagger and its measured accuracy (SemCor, gold lemma and part of speech)
Unsupervised personalised PageRank over the graph of the 19 relations, window +-4 sentences, ties broken at random (WordNet's sense order is SemCor's own frequency order and is not used). Ambiguous words: 42.9% (random: 22.2%); most confident 10%: 55.6%; 25%: 54.7%; 50%: 49.8%. Unambiguous words are 16.7% of tokens. DSM-5 (after the soft-hyphen fix): 18,774 sentences, 503,327 tokens, 248,695 content tokens with senses (40,912 unambiguous). The first run, before the fix, had 511,829 tokens because split words were counted as fragments.

## Definition
One deformation = one relation's compressed exponent changes by +1 or -1. It moves the log-code by delta_i = +-ln p_i (4.290 for hypernyms ... 5.118 for usage_domains).

## Closed form (D2)
w' = tanh(atanh(w) + 1/2 ln(1 + delta/L)), with L = L_A e^(2 atanh w). Equivalent: w' = w (+) w_delta, velocity addition with w_delta = delta / (2L + delta). Tested on all 2,551 neighbouring-class steps against the windspeed of the real exponent vector: largest difference 3.3e-16.

## Scalar 0 (D3)
L = L_A. A +1 deformation reads w = +0.0244 (hypernyms) to +0.0289 (usage_domains); a -1 deformation reads -0.0256 to -0.0307. Adjacent relations differ by as little as 7e-5.
No real synset sits near 0: the real windspeeds span -0.9049 ... -0.1186, so w = 0 (the anchor vector, 18 relations present) is a hypothetical base.

## All scalars (D4)
At the real bases the same step moves w by 0.078-0.093 (base -0.81), 0.056-0.066 (base -0.52), 0.038-0.045 (base -0.25), 0.0244-0.0289 (base 0), 0.0062-0.0073 (base +0.5). The 19 weights lie within a factor 1.19, so a step of any relation looks the same to the scalar to within 19%; adjacent relations are separated by 1e-4 or less at the real bases.

## Range (D1)
Between consecutive SemCor words the exponent change reaches the full measured range: hyponyms and instance_hyponyms +-9, part_meronyms +-6, similar_tos +-6, part_holonyms +-5, member_meronyms +-4, the rest +-2 or +-3. Neighbouring classes differ by one step in 2,551 cases (hyponyms 487 edges, part_meronyms 290, topic_domains 235, part_holonyms 230, hypernyms 194).

## Running text (D5, D6)
Consecutive tagged words differ by a median of 4 exponent units (5 in the DSM-5) and 2-3 relations (share by number of relations changed in SemCor: 0: 6.1%, 1: 20.7%, 2: 29.3%, 3: 21.0%, 4: 13.6%, 5+: 9.3%); they touch a median of 2 stations of the mock-up grouping. Median |delta w| per transition: SemCor 0.1700 against 0.1714 with the senses shuffled within each document (identical); DSM-5 0.1722 against 0.1809 shuffled (5% smaller). The prediction that consecutive words are not closer than shuffled ones holds for SemCor and is nearly true for the DSM-5.

## Limits
The DSM-5 figures depend on tags that are right about 43-56% of the time for ambiguous words; unambiguous and confident tags only were used. Counts of relations carry no information about what the relations point to.
