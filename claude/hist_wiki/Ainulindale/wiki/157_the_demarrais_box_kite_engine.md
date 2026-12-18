# 157 · The de Marrais box-kite engine

**2026-12-17.** Engine: `ValaQuenta/engines/sedenion_algebra/demarrais_boxkite/` · API page: `ValaQuenta/wiki/demarrais_boxkite.md` · [gallery](https://michaelrendier.github.io/ValaQuenta/gallery/demarrais_boxkite/index.html)

## Why it was built

The author, 2026-12-17: *"i want an engine built that maps this space so i can explore it all"*; *"it is way above addition and subtraction... i'm not even sure where the input and output goes... but i need the maths engine so i don't have to continually redo this ungodly bit of mathematics. there is no 'answer' i am looking for"*.

So the engine has no target result. It is built from de Marrais's definitions only, its pictures are projections the user sets, and it shows the data. The author's Scalar Boxkite and the G₂-moved kite are not in it.

## How it is built

From one rule, the Cayley–Dickson doubling, applied four times. Everything else is searched or computed from that table: the zero-dividing planes, the seven box-kites, their sails, struts and squares, every closed zero-product chain, the twists between box-kites, the 168 relabellings. His published tables are stored apart and read only by the tests.

## Where the input and output go

Two elements in gives their product both ways round. One element in gives what multiplying by it does to every direction. A part's name in gives what it contains and what contains it.

## What did not hold

- The 2000 paper's lemma that all non-zero assessor products in a box-kite lie in {1, s, 8, 8+s}: 48 per box-kite, those across edges, lie on the sail's third assessor instead. His 2004 paper uses exactly those products.
- The 2007 remark that the sedenions display alternativity: true on basis units, false on general elements.

Both are kept as tests.

## Not built

32 dimensions and above (the doubling runs; the structure does not). The Twisted Sisters diagram. Two named lanyards are not labelled separately.

## Sources

R. P. C. de Marrais, arXiv math/0011260, math/0207003, math/0403113, math/0603281, math/0703745, 0704.0026, 0704.0112, 0804.3416. Of these, math/0703745 is the one cited by the author as published in a journal (*Complex Systems* 17, 2007).
