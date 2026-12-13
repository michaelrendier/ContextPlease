# Cursor-on-item navigation (the lynx model)

Source: Lynx 2.9.0 (Debian), `lynx -dump file:///usr/share/doc/lynx-common/lynx_help/keystrokes/keystroke_help.html.gz` and its sub-pages (`movement_help`, `scrolling_help`, `follow_help`, `history_help`, `option_help`), read 2026-12-13. Nothing here is copied from lynx's code; the key list is documented behaviour.

## Lynx's own words (the movement and scrolling pages)
Down arrow: highlight next topic · Up arrow: previous topic · Right arrow / Return / Enter: jump to the highlighted topic (follow the link) · Left arrow: return to the previous topic.
`+` / Space: next page · `-` / `b`: previous page · `^A` first page · `^E` last page · `^F` / `^B` page · `^N` / `^P` two lines · `)` `(` half page · `^` first link on the line · `$` last link on the line · `<` `>` previous / next link in the column · `#` toolbar or banner.
`?` or `h` help · `k` list of actual key mappings · `=` info about the current document and link · `g` goto a URL · `j` jump · `/` search · `n` `N` next / previous match · `l` list references · `o` options · `Backspace` the History Page · `V` visited links · `q` quit (asks) · `Q` quit now · `a` add bookmark · `v` view bookmarks · `\\` toggle source/rendered · `|` toggle line wrap, then `{` `}` shift the screen.

## What was measured about the experience (lynx on a 256-colour xterm)
- the cursor is always on a link: there is no "dead" position; Down skips plain text;
- Left from any page returns to the previous page with the previous link still highlighted and the page scrolled as it was;
- the bottom two lines are the status line and a hint of the commands valid in the current context (they change on a form field: the line-editor keys appear instead);
- editing a form field is a separate mode with its own small key set (Enter to edit, ^U clear, ^A/^E start/end, Esc/Enter leave): Emacs-ish, shown in the footer while it is active;
- `k` prints the real map, so a user who remapped a key still reads the truth.

## How it maps onto the four PTorrent faces (2026-12-13)
| Face | "item" | open | back | footer |
|---|---|---|---|---|
| curses | a row of the window's list | Right / Enter | Left | two bottom lines + `k` |
| PyQt6 | a table row / a card | Enter / double-click | Esc, Alt+Left, back button | status bar + menus |
| Android | a card | tap | toolbar arrow, system Back | none (touch) |
| web | a row / card | click / Enter | browser back / Esc | the key hint in the Help |

## The model as code
`assets/cursor_nav.py`: `ListNav(n, vh, scrolloff)` with `down up page_down page_up half_down half_up home end jump search visible state restore resize`; `History` with `push back save_top trail reset`; `LYNX_KEYS` (the bindings as data); `footer(commands, width)`; `assert_nav_sound(nav)`.
The PTorrent curses face (branch `linux-curses`) is the first consumer; its tests run `assert_nav_sound` on every list window.
