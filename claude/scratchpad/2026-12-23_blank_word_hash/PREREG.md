# PREREG: every WordNet sense hashed into its blank word (2026-12-23)

Written before the run. Cody's request: use the WordNet dataset, hash each sense of every word into the blank word (spelling prime) so that every sense gets a significantly different final hash; then examine the words that hash near each other.

## Inputs, marked
- CITED (paper ScalarContextPropagation v4.0 section 5.2, 7.2, 7.4, read 2026-12-22/23): spelling_code (position picks the base among the first 20 primes, letter a=1..z=26 is the exponent, cycling at 20; non-letters dropped, case folded), CONTEXT_PRIMES 73..167, full_code = spelling_code x context_code, full_addr = next_prime(full_code), delta = full_addr - full_code, next_prime by the paper's Miller-Rabin (12 fixed bases).
- CITED data: VAPMIP/FourthAgePaper/ScalarContextPropagation/map/scalar_context_map.tsv.gz (WordNet 3.0 via NLTK, written by the paper's own scalar_context_map.py): one row per lemma in a synset, with vec19 (the compressed exponents). Not recomputed here.
- ASSIGNED: nothing. No threshold is tuned to a result; "near" is reported as the full distribution of relative gaps.

## What Cody expects, and what the computation returns if it is FALSE
E1 "every sense gets a different final hash". Returns FALSE if any two (lemma, synset) rows share a full_addr. Prior from the measurement of 2026-12-23: 206,941 rows, 180,124 distinct (lemma, class), so about 26,817 rows are expected to collide. The run reports the exact number and every collision category (same lemma and class; different lemma strings with the same letters, e.g. case or underscore; other). It is NOT adjusted.
E2 "the hash is exact and recoverable". Every row is decoded from (full_addr, delta) alone and compared with its input. Expected failures: lemmas over 20 letters (position wrap). Any other failure is an anomaly to chase.
E3 "words that hash near each other need to be examined". Reports the full distribution of relative gaps between adjacent distinct addresses, the closest pairs with their words, and whether the nearest pairs share a context class or a part of speech more than a CONTROL does. Control: the same rows with their context classes randomly permuted (spelling kept), recomputed identically. If the real nearest pairs share class/POS no more than the control, nearness is spelling arithmetic, not context.

## Not claimed
Nothing here says a near hash means a near meaning. The result is reported either way.
