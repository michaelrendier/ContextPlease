# Primer 2026-12-17: the de Marrais box-kite engine

## State
- Engine `ValaQuenta/engines/sedenion_algebra/demarrais_boxkite/` v1.0, tests `Testing/test_demarrais_boxkite.py`, notebook 35.
- Gallery live: https://michaelrendier.github.io/ValaQuenta/gallery/demarrais_boxkite/index.html (the author proofread and approved every page).
- Wiki `ValaQuenta/wiki/demarrais_boxkite.md`, toolbox 54, Ainulindale wiki 157, context block CTX_DEMARRAIS_BOXKITE.
- Reading notes: `claude/scratchpad/2026-12-16_demarrais_reading/NOTES.md`. Read those, not the eight papers again.

## The author's rules for this engine
De Marrais only (no Scalar Boxkite, no G2 motion, no BlackJack). No end goal and no question about what he expects to see: build from the definitions, show the data.
Every picture is a chosen projection and says so. Controls that act only in one mode are labelled. He has experiments to run with it.

## Kept findings
- math/0011260's 8-ball lemma fails on edge products (48 per box-kite).
- math/0703745's "sedenions display alternativity": basis units only.

## Not built
32-D and above (stub); Twisted Sisters diagram; waltz-band and bicycle-chain lanyards not labelled by name.

## Also found
- The 2026-12-15 ValaQuenta deploy had failed: `pyproject.toml` did not list `uns` and `phase_operator`. Fixed 2026-12-17. New engines must be added to that list (the Full Engine Protocol text does not say so).
- `~/.clauderc_ValaQuenta` has a pre-existing shell syntax error in the @RCVQ_LAGRANGIAN_SM region (`bash -n`), not fixed.
