"""Regenerate the 'Fig 3b', 'Fig 3c' and 'Fig 3d' sheets of the Source Data workbook of PMC9170737
(Nature Communications 2022; https://doi.org/10.1038/s41467-022-30901-8) with NumPy only.

Each sheet is a 201 x 31 grid (no header row):

    grid = 0.04 * rand(201, 31)  +  sum_k A_k * sech(w_k * (row - r_k)) * sech(rate * (col - 15))

* rand is MATLAB's default stream (Mersenne Twister, seed 5489). Its doubles equal
  np.random.RandomState(5489).random_sample(); MATLAB fills a matrix column by column, so the
  three sheets use consecutive blocks of 6231 draws (positions 0-6230, 6231-12461, 12462-18692).
* rate = 2 for columns left of the peak column (index 15) and 0.8 for columns to its right.
* the row peaks (amplitude A, width w, centre r, all 0-based) are listed in PEAKS below.

Run:  python replay.py   (needs only numpy; exits non-zero if any cell fails)
The workbook stores 15 significant digits, so cells are compared to 1e-15 (absolute; the cells
are 1e-6 to 0.3): a cell passes if |published - generated| <= 1e-15. The recipe is the same in
`replay.m`; the last bits of the sum can differ between libraries, so some cells are not identical.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV_IN = HERE / (HERE.name + ".csv")

NROW, NCOL = 201, 31
SCALE = 0.04                    # MATLAB: 0.04 * rand(201, 31)
PEAK_COL, RATE_LEFT, RATE_RIGHT = 15, 2.0, 0.8
# sheet -> list of (amplitude, width, row centre); row centres are 0-based (Excel row = index + 1)
PEAKS = {
    "Fig 3b": [(0.184, 1.0, 11.0)],
    "Fig 3c": [(0.205, 1.0, 27.5), (0.24, 0.86, 103.0)],
    "Fig 3d": [(0.225, 1.0, 36.0), (0.23, 0.86, 106.5), (0.31, 0.86, 161.5)],
}

# --- the generating recipe ---------------------------------------------------------------
BLOCK = NROW * NCOL
u = np.random.RandomState(5489).random_sample(BLOCK * len(PEAKS))   # MATLAB: rng('default')
rows_i = np.arange(NROW)[:, None]
cols_i = np.arange(NCOL)[None, :]
col_profile = 1.0 / np.cosh(np.where(cols_i < PEAK_COL, RATE_LEFT, RATE_RIGHT) * (cols_i - PEAK_COL))


def generate(sheet_index, sheet):
    noise = SCALE * u[sheet_index * BLOCK:(sheet_index + 1) * BLOCK].reshape(NCOL, NROW).T
    signal = sum(A / np.cosh(w * (rows_i - r0)) for A, w, r0 in PEAKS[sheet]) * col_profile
    return noise + signal, noise


TOL = 1e-15


# --- compare with the published source data ----------------------------------------------
published = {}
for r in csv.DictReader(open(CSV_IN)):
    published.setdefault(r["sheet"], []).append([float(r[f"col{j:02d}"]) for j in range(1, NCOL + 1)])

out = []
print(f"{'sheet':>7} | {'cells':>6} | {'identical':>9} | {'within 1e-15':>16} | max |diff|")
n_ok = n_all = 0
for k, sheet in enumerate(PEAKS):
    pub = np.array(published[sheet])
    assert pub.shape == (NROW, NCOL), (sheet, pub.shape)
    gen, _ = generate(k, sheet)
    ok = ident = 0
    mx = 0.0
    for i in range(NROW):
        for j in range(NCOL):
            p, g = float(pub[i, j]), float(gen[i, j])
            d = p - g
            good = abs(d) <= TOL
            ok += good
            ident += (d == 0)
            mx = max(mx, abs(d))
            out.append({"sheet": sheet, "row": i + 1, "col": j + 1, "published": repr(p),
                        "generated": repr(g), "diff": "0" if d == 0 else f"{d:.2e}"})
    n_ok += ok
    n_all += pub.size
    print(f"{sheet:>7} | {pub.size:>6} | {ident:>9} | {ok:>12} | {mx:.2e}")

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{n_ok} of {n_all} cells reproduced (|published - generated| <= 1e-15)")
sys.exit(0 if n_ok == n_all else 1)
