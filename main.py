"""Entry for make.fun competition u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c
(Deadpan Forecasts for Cities That Do Not Exist).

Writes exactly one weather forecast line (at most 160 characters, per
RULES.txt) for an invented city, in a dry deadpan broadcast voice, to
<output_dir>/entry.txt. Deterministic: no network, no randomness.
"""

import os

# Construction: a straight-faced evening forecast for Varnpool, a city that
# does not exist — absurd weather (a drizzle of lost socks) delivered with
# real broadcast furniture (a percentage, a concrete detail), and the twist
# lands last: your umbrella is in the car you sold.
# REVISION (v2): v1's "expect light drizzle" read like a generic forecast
# sentence; v2 paces it as a spoken broadcast ("overnight, a light drizzle
# of lost socks, gusting to one umbrella") and sharpens the final detail
# ("the car you sold last spring") so the deadpan twist lands harder.
LINE = "Good evening, Varnpool: overnight, a light drizzle of lost socks, gusting to one umbrella, and a 90% chance the umbrella is in the car you sold last spring."

MAX_CHARS = 160


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
