# CS2 practice configs

[![Tests](https://github.com/jorgeboabaid/cs2-practice-configs/actions/workflows/test.yml/badge.svg)](https://github.com/jorgeboabaid/cs2-practice-configs/actions/workflows/test.yml)

Three config files for Counter-Strike 2: one for practising grenades, one for watching demos and one that puts the game back to normal.

Most practice configs leave their keys active after you finish. Then you press P in a real match and nothing good happens. Here, `play.cfg` clears every key the other two use and sets their settings back to normal match values.

| File | Console command | Use it for |
|---|---|---|
| `prac.cfg` | `exec prac` | Practice on a local server |
| `demo.cfg` | `exec demo` | Watching a demo |
| `play.cfg` | `exec play` | Before a real match |

## Install

Copy the three files to:

```
Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo\cfg
```

Do not put `+exec prac` in the launch options.

`play.cfg` does not know your own keys. If you use P, L, MOUSE5 or any other key from the list for something else, add your line at the end of the file.

`python3 check.py` reads the files and fails if `prac.cfg` or `demo.cfg` changes something that `play.cfg` leaves out. It checks that each line is there, not that the value is the one you had. It does not open the game.

## Main practice keys

| Key | Action |
|---|---|
| MOUSE5 | Throw the last grenade again |
| P | Fly |
| L | Clear grenades and fire |
| O | Add a still bot |
| F5 | Put the bot where you aim |
| Number pad 0 | Full grenade kit |
| Number pad 8 | Show position and angle |

The arrow keys in `demo.cfg` are the least certain part. Valve does not document the options of `demo_goto`, and there is a fallback in the file.

I built these with AI coding assistants.
