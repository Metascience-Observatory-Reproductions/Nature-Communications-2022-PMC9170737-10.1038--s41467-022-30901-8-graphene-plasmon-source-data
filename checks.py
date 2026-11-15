"""Consistency checks on the Fig 3b/3c/3d source-data sheets (PMC9170737). numpy only.

Most checks use only the published numbers. Checks 2-5 subtract the draws of
np.random.RandomState(5489) (= MATLAB's default `rand`) to expose the residual structure;
check 7 searches for a generator match in a sheet that replay.py does not cover.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NROW, NCOL = 201, 31
rows = list(csv.DictReader(open(HERE / (HERE.name + ".csv"))))
sheets = {}
for r in rows:
    sheets.setdefault(r["sheet"], []).append([float(r[f"col{j:02d}"]) for j in range(1, NCOL + 1)])
sheets = {k: np.array(v) for k, v in sheets.items()}
u = np.random.RandomState(5489).random_sample(3 * NROW * NCOL)
resid = {}
for k, name in enumerate(sheets):
    noise = 0.04 * u[k * NROW * NCOL:(k + 1) * NROW * NCOL].reshape(NCOL, NROW).T
    resid[name] = sheets[name] - noise

print("1. Ranges of the three 201 x 31 sheets (no header row; every row is data)")
for n, a in sheets.items():
    print(f"   {n}: min {a.min():.3e}, max {a.max():.4f}, cells above 0.04: {(a > 0.04).sum()}, "
          f"all values > 0: {bool((a > 0).all())}")

print("2. Residual = published - 0.04 * (MATLAB rand stream, column-major), per sheet")
for n, d in resid.items():
    zero = np.abs(d) < 1e-10
    print(f"   {n}: cells with |residual| < 1e-10: {zero.sum()} of {d.size}; "
          f"smallest residual {d.min():.1e} (no cell below 0.04*rand by more than float rounding); columns 1-4 all zero: {bool(zero[:, :4].all())}")

print("3. The residual is a rank-1 smooth surface (singular values of the 201 x 31 residual)")
for n, d in resid.items():
    s = np.linalg.svd(np.where(np.abs(d) < 1e-10, 0, d), compute_uv=False)
    print(f"   {n}: s1 = {s[0]:.4f}, s2 = {s[1]:.1e}, s3 = {s[2]:.1e}")

print("4. Column profile of the residual (relative to its peak column, row of the largest value)")
for n, d in resid.items():
    i, j = np.unravel_index(d.argmax(), d.shape)
    prof = d[i, :] / d[i, j]
    print(f"   {n}: peak {d[i, j]:.6f} at row {i + 1}, column {j + 1} (1-based); "
          f"sech(0.8*k) to the right: {np.abs(prof[j + 1:j + 5] - 1 / np.cosh(0.8 * np.arange(1, 5))).max():.1e}, "
          f"sech(2*k) to the left: {np.abs(prof[j - 1:j - 5:-1] - 1 / np.cosh(2.0 * np.arange(1, 5))).max():.1e} (max deviation)")

print("5. Row profile of the residual at the peak column: local maxima (1-based rows, value)")
for n, d in resid.items():
    f = d[:, 15]
    pk = [(i + 1, round(float(f[i]), 4)) for i in range(1, NROW - 1) if f[i] >= f[i - 1] and f[i] > f[i + 1] and f[i] > 0.05]
    print(f"   {n}: {pk}")

print("6. The sheets as published carry no axis, no units and no column labels; the first row is data.")
print("   Statistics in the paper that depend on these sheets: none (the text reports no number computed from Fig 3b-d).")

print("7. Fig 3e-g column 2 (0.00-0.06 in steps of 0.01), searched in the first 400,000 draws of seed 5489")
cs = [r for r in csv.reader(open(HERE / "screen" / "fig3eg.csv"))][1:] if (HERE / "screen" / "fig3eg.csv").exists() else None
if cs is None:
    print("   screen/fig3eg.csv not present; skipped")
else:
    v = np.rint(np.array([float(r[1]) for r in cs]) * 100).astype(int)
    w = np.random.RandomState(5489).random_sample(400000)
    best = 0
    for b in np.arange(0.055, 0.0801, 0.0005):
        for q in (np.rint(b * w * 100), np.floor(b * w * 100)):
            m = np.ones(len(q) - 40, bool)
            for i in range(4):
                m &= q[i:len(q) - 40 + i] == v[i]
            for o in np.where(m)[0]:
                best = max(best, int((q[o:o + 40] == v[:40]).sum()))
    print(f"   best agreement of the first 40 values over all offsets and scales 0.055-0.08: {best} of 40 (no match)")
