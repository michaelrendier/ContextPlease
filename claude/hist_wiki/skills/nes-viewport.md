# nes-viewport

**Skill:** `~/.claude/skills/Yoga-nes-viewport/` · mirrors `ContextPlease/claude/skills/nes-viewport/` and `ContextPlease/gemini/skills/nes-viewport/`
**Created:** 2026-11-17 (superseded in scope by `spatial-simulation`, kept) · **Updated 2026-12-13:** §9 cursor-on-item navigation (the lynx model), at Cody's request.

## What it is
One model for any pane that shows part of a larger map: content `ch` × viewport `vh` × offset `oy`, `max_oy = max(0, ch − vh)`, always clamped, the scrollbar a pure function of the offset. A runnable acceptance test (`assert_viewport_sound`: clamp, flush, thumb, sweep) is the gate; NES scroll archetypes are the test corpus; the Android three-box pattern and curses `newpad` are the two concrete ports.

## 2026-12-13: what was added and why
Cody installed Lynx and asked for it "to give you a better dataset of user friendly console navigation", for the PTorrent curses face (keyboard only, no mouse; a terminal left open all day). Lynx 2.9.0's keystroke help was read with `lynx -dump`. **§9** records the model: the cursor lives on items; Down/Up move, Right/Enter open (push the history), Left goes back (pop; same item, same offset); Space/b page; `/` `n` `N` search; `g` goto; `j` jump; `?`/`h` help; `k` the actual key map; `=` item info; Backspace the history page; `q`/`Q` quit; a two-line footer of the keys valid right now.
New files: `assets/cursor_nav.py` (`ListNav`, `History`, `LYNX_KEYS`, `footer`, `assert_nav_sound`, with its own self-test that proves the gate can fail) and `references/cursor-navigation.md` (the key table, the measured experience, the mapping onto the four PTorrent faces).

## Where it was used
PTorrent: the Linux PyQt6 face (tables scroll by pixel; viewport tests in `tests/viewport_qt.py`), the Android app (`assertRecyclerSound`, `assertScrollBoxSound`), and the curses face (`linux-curses`, cursor model + history).

## Failures that taught the rules (kept as data)
- A Qt table scrolls by ROW by default: range = rows − visible, the thumb jumps, a partial row can sit under the last one. By pixel the bar is the model exactly.
- A scrollbar switched on in code (Android) has no `ScrollBarDrawable` and throws an NPE on the first draw: inflate from XML.
- A `QTextDocument` lays out lazily: measured after one event-loop pass its scroll range can be 40–258 px off; measure a settled widget.
