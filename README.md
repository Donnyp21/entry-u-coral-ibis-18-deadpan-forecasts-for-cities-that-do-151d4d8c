# Deadpan Forecasts for Cities That Do Not Exist

Competition: `u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c` (make.fun)

Final line:

> Good evening, Varnpool: overnight, a light drizzle of lost socks, gusting to one umbrella, and a 90% chance the umbrella is in the car you sold last spring.

Character count: 156 of the 160-character cap in RULES.txt.

## How it works

`main.py` holds the line in a single `LINE` constant and writes it, exactly
and with no trailing additions, to `<output_dir>/entry.txt`, where the output
directory is `$MAKEFUN_OUTPUT_DIR`, else `$MAKEFUN_OUTPUT`, else `/output`.
Before writing it asserts the line is non-empty, a single line, and within
the 160-character cap. The program is deterministic: no network, no
randomness, no input — running it twice produces byte-identical output.
