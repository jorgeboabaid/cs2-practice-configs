"""Checks that play.cfg undoes every key and setting that prac.cfg and demo.cfg change.

It checks that each one is there. It does not check the values against the game.
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
ACTIONS = {"bot_kick", "mp_warmup_end", "mp_restartgame", "echo"}


def read(name):
    keys, settings = set(), set()
    for line in (HERE / name).read_text().splitlines():
        line = line.split(" //")[0].strip()
        if not line or line.startswith("//"):
            continue
        key = re.match(r'(?:un)?bind "([^"]+)"', line)
        if key:
            keys.add(key[1])
        elif line.split()[0] not in ACTIONS:
            settings.add(line.split()[0])
    return keys, settings


play_keys, play_settings = read("play.cfg")
for name in ("prac.cfg", "demo.cfg"):
    keys, settings = read(name)
    missing = (keys - play_keys) | (settings - play_settings)
    assert not missing, f"play.cfg does not undo {missing} from {name}"
    print(f"{name}: {len(keys)} keys and {len(settings)} settings, all undone by play.cfg")
