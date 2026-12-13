# 02 — Module Registry Contract

| | |
|---|---|
| Source | `ValaQuenta/engine/registry.py` (classes `Equation`, `EquationModule`, `ModuleRegistry`; `CONFIDENCE`; `weakest_tier`) |
| Registration site | `ValaQuenta/__main__.py::_register_all()` |
| Tests | `ValaQuenta/tests/test_registry.py`, `tests/test_docstrings.py` |
| Last verified | 2026-11-13, against `registry.py` and the live registry (41 modules, 357 equations) |

## 1. Rule

The engine and the viewer reach a module only through the registry. A module
never imports the viewer; the viewer never imports a module's internals. The
mathematics lives in `maths.py` (plain functions, no I/O, no GUI imports); the
contract lives in `tools.py` (an `EquationModule` subclass).

## 2. The `Equation` descriptor

Constructed as `Equation(name, display, latex, radian_form, confidence,
code_verified, params, compute=None, display_options=None, process=None)`.

| Field | Meaning |
|---|---|
| `name` | short identifier, unique within the module |
| `display` | human-readable title |
| `latex` | string for the viewer (the maths pages themselves are written in Unicode) |
| `radian_form` | the equation in radian-primary units |
| `confidence` | the **weakest tier named** in the authored label (see §4) |
| `confidence_note` | the label exactly as authored |
| `code_verified` | `True` if executable code backs it |
| `params` | parameter names |
| `compute` | callable taking the parameters, or `None` |
| `display_options` | viewer modes it supports |
| `process` | a plain-English, outside-observer line: "Given X, computes Y by Z". It feeds the proof-on-the-fly in the curses console. A missing `process` renders as a visible TODO (`[process= not set]`) |

`Equation.declaration()` returns all of this as a dict for the derivation
browser.

## 3. The `EquationModule` base class

Abstract members a module must define:

| Member | Kind | Content |
|---|---|---|
| `name` | property | short id, e.g. `'inversion'` |
| `display_name` | property | human-readable |
| `version` | property | e.g. `'0.111'` |
| `description` | property | one paragraph |
| `confidence_floor` | property | the lowest tier of any claim in the module |
| `formulary()` | method | the list of `Equation` objects |
| `run(equation_name, params)` | method | returns a dict with at least `result`, `equation`, `params` |
| `viewer_data(equation_name, params, display_mode)` | method | data shaped for a display mode ([11](11_viewer.md)) |

Provided with defaults: `process_description` (first sentence of
`description`), `manifest()` (loads `modules/<name>/manifest.json`, or builds a
live scaffold), `on_register(registry)` (hook, no-op), `shell_commands()`
(dict of console commands, empty by default), `summary()`.

## 4. Confidence tiers

| Mark | Tier | Meaning |
|---|---|---|
| ✓ | ESTABLISHED | verified by code and/or established mathematics |
| ◈ | THEORETICAL | a defined test or derivation path exists |
| ◇ | CONJECTURE | a named direction; no formal derivation |
| ? | OPEN | an active open problem |

A label may name several tiers (`ESTABLISHED+THEORETICAL`: established parts
plus a theoretical operator identity). `weakest_tier(label)` reduces it to the
**weakest** tier named, strongest-first order ESTABLISHED, THEORETICAL,
CONJECTURE, OPEN, so an equation is never carried stronger than its weakest
part. A label that names no tier is returned unchanged.

**Listing 1 — reducing a label to one tier** (`engine/registry.py`,
`weakest_tier`; extracted: docstring removed, runs cold)

```python
CONFIDENCE = {'ESTABLISHED': '✓', 'THEORETICAL': '◈', 'CONJECTURE': '◇', 'OPEN': '?'}
_TIER_ORDER = ('ESTABLISHED', 'THEORETICAL', 'CONJECTURE', 'OPEN')

def weakest_tier(label):
    if label in CONFIDENCE:
        return label
    named = [t for t in _TIER_ORDER if t in label]
    return named[-1] if named else label

print(weakest_tier('ESTABLISHED+THEORETICAL'))
print(weakest_tier('COMPUTATIONAL'))
```

```
THEORETICAL
COMPUTATIONAL
```

The second line is a live inconsistency: `clay_millennium` registers one
equation with the label `COMPUTATIONAL`, which names none of the four tiers,
so it passes through unchanged and appears in the registry as a fifth tier.
Tier counts over all 357 equations (2026-11-13): ESTABLISHED 217,
THEORETICAL 112, OPEN 21, CONJECTURE 6, `COMPUTATIONAL` 1.

## 5. The registry

`ModuleRegistry`: `register(module)` (rejects a duplicate name with
`ValueError`; indexes every equation as `module.equation`), `get_module(name)`,
`get_equation('module.equation')`, `list_modules()` (registration order),
`list_equations(module=None)`, `run('module.equation', params)` (raises
`KeyError` for an unknown module, `ValueError` for a name without a dot) and
`summary()`.

```
>>> registry.run('inversion.inversion_map', {'r': 2.0, 'theta_rad': 0.0})
(0.5, 1.5707963267948966)
```

## 6. Adding an engine: the Full Engine Protocol

An engine is not finished when its code runs. The artifacts below are required
at build time, because code alone is undiscoverable
from a cold context. Rows 7 and 8 (added 2026-12-02 on Cody's instruction) are the
images and the interactive visuals: they are made WITH the engine, not at the next
Clean House.

| # | Artifact | Where |
|---|---|---|
| 1 | Engine | `engines/<category>/<name>/{__init__,maths,tools}.py` (the 2026-11-30 restructure; the old `modules/<name>/` names still import through an alias shim); registered in `__main__.py::_register_all()` |
| 2 | Notebook | `notebooks/…/NN_<name>.ipynb`; exercises the formulary and shows open items |
| 2b | Proof locale | `engine/proof_locale/<name>.json`: operators, ordering and per-equation overrides for the proof-on-the-fly |
| 2c | Manifest | `engines/<category>/<name>/manifest.json`: provenance, environment constants, UI registration. `python3 -m ValaQuenta --manifests` validates all of them |
| 3 | Ainulindale wiki page | `Ainulindale/wiki/NN_<name>.md`: origin, what changed, boundaries |
| 4 | ValaQuenta wiki page | `ValaQuenta/wiki/<name>.md`: file, class, claim, mechanism, confidence table |
| 5 | `.clauderc_ValaQuenta` entry | `export CTX_<NAME>=…` and the name appended to `VALAQUENTA_ENGINE_INDEX` |
| 6 | Toolbox page | `ValaQuenta/wiki/toolbox/NN_<name>.md`, generated from the registry; required for every new tool |
| 7 | Documentation images | code flow chart `ValaQuenta/docs/flowcharts/<name>_flow.{png,svg}` (`tools/flowchart.py`, derived from the source by `ast`, nothing hand-drawn); gallery thumbnails `gallery/thumbs/<name>.jpg`, `gallery/thumbs/<name>_flow.png` and `gallery/thumbs/pages/*` (`gallery/build_thumbs.py`) |
| 8 | Interactive gallery | `ValaQuenta/gallery/<dir>/{index.html, canvas2d_*.html, <x>.js, <x>.css, <x>_data.js, build_data.py, build_pages.py, serve_gallery.sh, favicon.png}`; every page recomputes its numbers in the browser and `V.check()`s them against `<x>_data.js` baked from the Python engine by `build_data.py` (`gallery/vq_lib/vq.js`; the page shows `self-check passed`) |

Build order for rows 7-8 (each step is idempotent; run from the repo root, in the `.venv`):

1. `python3 gallery/<dir>/build_data.py`, then `python3 gallery/<dir>/build_pages.py`
2. `python3 gallery/standardize.py` (brings the pages to `vq_lib/vq.css`; skips pages carrying `<!--vq-std-->`)
3. `python3 tools/flowchart.py` (the engine's flow chart), then `python3 gallery/build_thumbs.py` (needs headless Firefox and ImageMagick `convert`; the images are committed)
4. Add the engine to `ENGINES` and `PURPOSE` in `gallery/build_index.py`, then `python3 gallery/build_index.py`
5. Add `cp -r gallery/<dir> docs/_build/html/gallery/` to `.github/workflows/docs.yml` (the Pages deploy copies each gallery by name; a new one is not picked up automatically)
6. In `ContextPlease/claude/galleries/build_index.py` add the directory to `_VQPORT` (a new directory raises `KeyError` until it has a port), then run it and `build_site.py` for the central michaelrendier.github.io index
7. `python3 tools/doc_facts.py` and `python3 docs/gen_api.py`, `python3 docs/gen_listings.py` so no number in a README or wiki index is typed by hand

**The About panel** (every interactive page carries one; read off `gallery/circle_atlas/build_pages.py::about_card` and the finished pages of `add_scale_sign`, `box_kite`, `circle_atlas`): a card headed *About this visual* with five labelled paragraphs: **What you are looking at**; **How to read it**; **What it shows**; **What it does not show**; **Numbers to check** (the page's own computed numbers and residuals). The page also states its code and data sources and its literature, and holds the self-check element (`id="selfcheck"`). Recorded gaps, 2026-12-02 (checked on the pages, both strings): `hrb` has no About card on any of its 32 canvas2d pages; `two_trees` (15 pages) and `nightmare_group` (6 pages) carry a three-item card headed *About this page* (What it shows / What it does not show / Check) instead of the five-field *About this visual* form. The first is an absence, the second a format inconsistency; Cody rules on both.

Acceptance: the gallery opens from `serve_gallery.sh`, every page reports `self-check passed`, the flow chart names only functions that exist in the code, and a failing self-check is kept and diagnosed, never removed (Prime Directive #2).

Standing rules from `registry.py`:

- Pure Python in `maths.py`; ratios as `fractions.Fraction`; floats only at the output boundary.
- Every equation carries a confidence tier, a radian-primary form and `process=`.
- A new engine starts at version 1.0 and is incremented each time it is touched; older engines keep their numbers until next touched (nothing is renumbered retroactively).
- All ValaQuenta code and mathematics are GPL-3.0-only. Material under an incompatible licence is never vendored.
- ValaQuenta's own wiki is strictly API reference; narrative and origin belong to this wiki.

## 7. Viewer data shapes

See [11](11_viewer.md) §2.

## 8. Related pages

[01 Overview](01_overview.md) · [11 Viewer](11_viewer.md) · [03 Inversion](03_inversion_engine.md) (a worked module)
