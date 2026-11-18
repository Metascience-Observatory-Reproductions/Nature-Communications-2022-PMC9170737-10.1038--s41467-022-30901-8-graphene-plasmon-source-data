# Reproducing data in "Nonlinear co-generation of graphene plasmons for optoelectronic logic operations" with a random number generator

**Summary**

- All 18,693 cells of the Source Data sheets "Fig 3b", "Fig 3c" and "Fig 3d" (three 201 × 31 grids, no header row) are reproduced to within 1e-15 (the workbook stores 15 significant digits): 6,231 cells per sheet, 18,693 of 18,693 in total.
- The recipe is one seeded MATLAB program: each sheet is `0.04*rand(201,31)` from MATLAB's default stream (Mersenne Twister, seed 5489), drawn in order for the three sheets, plus a smooth sech-shaped peak surface with round parameters (1 peak in "Fig 3b", 2 in "Fig 3c", 3 in "Fig 3d").
- The paper presents these grids as measured data: "Figure 3b–g shows the time-dependent DFG…" (Results) and "The ΔI DFG maps…" (Fig. 3 legend). It does not say that anything in them is simulated or random.
- Away from the peaks the sheets are the uniform draws unchanged: 5,575, 4,542 and 3,628 cells of the three sheets equal `0.04*rand` to within 1e-10, and the first four columns of every sheet are pure draws. Subtracting the draws leaves a rank-1 surface that matches the sech formula to 1e-15.
- The screen's own replay kit counts only 4,633 of 13,710 values here, because it fits each column as a plain scaled uniform block and stops at stream position 16,000. The program below accounts for every cell, including those with a peak added.

## Paper

Yiwei Li, Ning An, Zheyi Lu, Yuchen Wang, Bing Chang, Teng Tan, Xuhan Guo, Xizhen Xu, Jun He, Handing Xia, Zhaohui Wu, Yikai Su, Yuan Liu, Yunjiang Rao, Giancarlo Soavi, Baicheng Yao. "Nonlinear co-generation of graphene plasmons for optoelectronic logic operations." *Nature Communications* 2022; 13: 3138.
DOI: [10.1038/s41467-022-30901-8](https://doi.org/10.1038/s41467-022-30901-8) · Europe PMC: [PMC9170737](https://europepmc.org/article/PMC/PMC9170737)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data workbook (`41467_2022_30901_MOESM5_ESM.xlsx`, listed as "Source Data" in the article's supplementary information) has one sheet per figure panel. The sheets "Fig 3b", "Fig 3c" and "Fig 3d" are each 201 rows × 31 columns of numbers between about 2e-6 and 0.31, with no header row and no axis, unit or label columns (the first data row is data, not a header). `Nature-Communications-2022-PMC9170737-10.1038--s41467-022-30901-8-graphene-plasmon-source-data.csv` transcribes them with columns `col01`–`col31`.

What the paper says they are. The results text introduces Fig. 3 as a measurement: "In Fig. 3 we show the ultrafast nature of our method by scanning the delay between the pump and probe combs while measuring the DFG enhanced signal (Δ I DFG ), in analogy with an auto-correlation measurement". The legend is headed "Time-correlation measurements of the plasmon generation via DFG." and says "b – d The Δ I DFG maps corresponding to different f sp , when the graphene’s Fermi level is 0.1, 0.2 and 0.3 eV. Colour bar: normalized intensity." Data availability: "The data that support the plots within this paper and other findings of this study are available from the corresponding author upon request. Source data are provided with this paper." The statements about simulation or calculation in the article concern Fig. 1b ("As an example, Fig. 1b simulates the side-view electric field distributions"), the RPA dispersion of Fig. 2a–c and the theory in the Methods ("The electrical field distribution inside the GDF was modelled using the finite element method."); none refers to Fig. 3.

## Finding

```matlab
rng('default');                          % Mersenne Twister, seed 5489
cols = 0:30;  rows = (0:200)';
colprof = 1 ./ cosh(((cols < 15)*2.0 + (cols >= 15)*0.8) .* (cols - 15));
% rows: [amplitude width centre], centres 0-based
peaks = {[0.184 1.0 11],                                   % Fig 3b
         [0.205 1.0 27.5; 0.24 0.86 103],                  % Fig 3c
         [0.225 1.0 36; 0.23 0.86 106.5; 0.31 0.86 161.5]};% Fig 3d
for k = 1:3
  grid = 0.04*rand(201,31);              % three consecutive calls, no reseeding
  for m = 1:size(peaks{k},1)
    p = peaks{k}(m,:);
    grid = grid + (p(1) ./ cosh(p(2)*(rows - p(3)))) * colprof;
  end                                    % grid is the sheet, row by row
end
```

- **Distribution.** The noise part is uniform on 0 to 0.04. Every sheet has 31 columns and the draws fill the grid column by column (MATLAB's order), so column *j* of a sheet is 201 consecutive draws.
- **Stream positions.** "Fig 3b" uses draws 1–6,231, "Fig 3c" draws 6,232–12,462 and "Fig 3d" draws 12,463–18,693 of one stream. One program drew them in this order from a fresh start.
- **The added surface.** After subtracting `0.04*rand`, the remainder is zero in the first four columns of every sheet and is a rank-1 surface everywhere else: a sum of sech peaks along the rows times one fixed profile along the columns (`sech(2·(col−15))` left of the peak column, `sech(0.8·(col−15))` right of it, 0-based). The amplitudes, widths and centres above are round numbers that reproduce the remainder to better than 1e-15. They were found by fitting this form to the remainder, so they are a description that reproduces the cells, not a recovered program.
- **The paper does not say the values were simulated.** Fig. 3b–d are described as measured maps.
- **Where the peaks are.** In "Fig 3b" the single peak is at row 12 (1-based); in "Fig 3c" one peak is centred between rows 28 and 29 and one at row 104; in "Fig 3d" the peaks are at row 37, between rows 107 and 108, and between rows 162 and 163. The sheets carry no axes, so what these rows correspond to in delay or frequency is not stated.

Run `python replay.py` (NumPy only; also writes `compare.csv`). It prints:

```
18693 of 18693 cells reproduced (|published - generated| <= 1e-15)
```

`octave --no-gui --quiet replay.m` gives `18693 of 18693 cells reproduced in MATLAB/Octave.`

## Published vs generated values

Selected cells (published and generated shown to the 15 significant digits stored in the workbook; `diff` is the unrounded difference). All 18,693 rows are in `compare.csv`.

<table>
<tr><th>sheet</th><th>row</th><th>column</th><th>published</th><th>generated</th><th>diff</th></tr>
<tr><td>Fig 3b</td><td>1</td><td>1</td><td>0.0325889474557272</td><td>0.0325889474557272</td><td>4.16e-17</td></tr>
<tr><td>Fig 3b</td><td>1</td><td>2</td><td>0.0151443753064107</td><td>0.0151443753064107</td><td>-4.68e-17</td></tr>
<tr><td>Fig 3b</td><td>12</td><td>16</td><td>0.21022444361986</td><td>0.21022444361986</td><td>2.78e-17</td></tr>
<tr><td>Fig 3b</td><td>201</td><td>31</td><td>0.0305826712751603</td><td>0.0305826712751603</td><td>0</td></tr>
<tr><td>Fig 3c</td><td>1</td><td>1</td><td>0.0209774875060721</td><td>0.0209774875060721</td><td>3.82e-17</td></tr>
<tr><td>Fig 3c</td><td>28</td><td>16</td><td>0.220789146032123</td><td>0.220789146032123</td><td>8.33e-17</td></tr>
<tr><td>Fig 3c</td><td>104</td><td>16</td><td>0.242492665854116</td><td>0.242492665854116</td><td>1.39e-16</td></tr>
<tr><td>Fig 3c</td><td>201</td><td>31</td><td>0.0281106869443596</td><td>0.0281106869443596</td><td>3.47e-17</td></tr>
<tr><td>Fig 3d</td><td>1</td><td>1</td><td>0.018827865434968</td><td>0.018827865434968</td><td>-4.51e-17</td></tr>
<tr><td>Fig 3d</td><td>37</td><td>16</td><td>0.235869651214746</td><td>0.235869651214746</td><td>4.16e-16</td></tr>
<tr><td>Fig 3d</td><td>162</td><td>16</td><td>0.296660261428796</td><td>0.296660261428796</td><td>4.44e-16</td></tr>
<tr><td>Fig 3d</td><td>201</td><td>31</td><td>0.0146255184522285</td><td>0.0146255184522285</td><td>2.78e-17</td></tr>
</table>

Columns 1 and 2 of row 1 are noise only; the other cells listed lie at or near a peak or at the grid's corner.

## Supporting observations (`python checks.py`)

1. All 18,693 values are positive (smallest 1.9e-6). Cells above 0.04, the largest value a draw can take, number 26, 65 and 103 in the three sheets.
2. Published minus `0.04*rand` is zero (|·| < 1e-10) in 5,575, 4,542 and 3,628 cells of the three sheets, and never below −5e-17.
3. That remainder is rank 1: the second singular value is about 1e-10 against 0.35, 0.63 and 0.90 for the first.
4. Its column profile equals `sech(0.8k)` to the right and `sech(2k)` to the left of the peak column, to 1.3e-15 or better.
5. Its row profile (at the peak column) has local maxima near rows 12 (0.184); 28–29 (0.18) and 104 (0.24); 37 (0.225), 107–108 (0.21) and 162–163 (0.28); peaks centred between two rows give equal values on both rows.
6. The paper reports no number computed from Fig 3b–d, so there are no summary statistics to recompute.
7. A search for the second column (2-decimal values 0.00–0.06) of the "Fig 3e-g" sheet in the first 400,000 draws of the same stream, at scales 0.055–0.08, found at best 20 of 40 matching values: no match.

## Not explained

- **Other sheets.** The sheets "Fig 1d", "Fig 1e", "Fig 2d", "Fig 2e", "Fig 2f", "Fig 3e-g", "Fig 4b" and "Fig 4c" were screened on the CPU with `rngdetect screen` (default passes, without `--deep`; 26 column sequences, no hits; outputs in `screen/out/`). The check in `checks.py` (item 7) is a narrower search of the same kind. The sheets "Fig 1f", "Fig 2g", "Fig 2h" and "Fig 2a"–"Fig 2c" were not screened by me beyond the original screen, which filed findings only for Fig 3b–d.
- **Relation of "Fig 3e-g" to the maps.** The traces of Fig. 3e–g (229 rows, 2-decimal values) were not tied to the maps of Fig. 3b–d, and their noise-like columns did not reproduce.
- **How the surface was made.** The sech peaks reproduce the remainder, but the cell values alone do not show what the authors computed, nor why the sheets contain it.
- **Row and column meaning.** The sheets have no axes, so the correspondence of rows and columns to delay and plasmon frequency is not known to me, and whether peak rows are at zero delay is not checked. The paper's statement that the peaks have "a time-width of ≈ 500 fs in sech 2 fitting" refers to the traces of Fig. 3e–g, and was not compared with the sech widths used here.
- No cell of the three sheets is left unreproduced.

## Open checks

- Whether the published Fig. 3b–d images are plotted from these sheets (the figure was not compared pixel by pixel).
- Whether the corresponding raw measurements exist and differ from these sheets.
- Whether an earlier version (preprint or thesis) contains the same grids; none was searched for or downloaded.

## Technical notes

- MATLAB's `rand` doubles equal `np.random.RandomState(5489).random_sample()`: each double uses two 32-bit Mersenne Twister outputs. `replay.py` takes 18,693 draws and reshapes each block of 6,231 as (31, 201), then transposes, which is MATLAB's column-major `rand(201,31)`.
- Octave loads the same state from `mt19937_seed5489_state.txt` (624 words from `RandomState(5489).get_state()`, then `1`).
- Tolerance: cells are compared with an absolute 1e-15. In the three sheets 322, 324 and 314 cells are bit-identical to `replay.py`'s output; the others differ by at most 6.4e-16, which is the last digit stored in the workbook plus floating-point rounding of the sum.
- The sheets have no header row; tools that treat row 1 as a header read the first row's numbers as column names.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0325889474557272' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(201)` | `rng('default')`, then `0 + 0.04 * rand(201, 1)` | 0–200 | 201 of 201 |
| F1B2 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0151443753064107' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(402)` | `rng('default')`, then `0 + 0.04 * rand(402, 1)` | 201–401 | 201 of 201 |
| F1B3 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0239409467502697' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(603)` | `rng('default')`, then `0 + 0.04 * rand(603, 1)` | 402–602 | 201 of 201 |
| F1B4 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0278666880222096' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(804)` | `rng('default')`, then `0 + 0.04 * rand(804, 1)` | 603–803 | 201 of 201 |
| F1B5 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00469971408607675' | `np.random.seed(5489)`, then `0 + 0.04000000000002922 * np.random.random_sample(1005)` | `rng('default')`, then `0 + 0.04000000000002922 * rand(1005, 1)` | 804–1004 | 200 of 201 |
| F1B6 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0241996256763557' | `np.random.seed(5489)`, then `6.802645701877158e-14 + 0.03999999999992942 * np.random.random_sample(1206)` | `rng('default')`, then `6.802645701877158e-14 + 0.03999999999992942 * rand(1206, 1)` | 1005–1205 | 196 of 201 |
| F1B7 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00169191191676893' | `np.random.seed(5489)`, then `2.07757162981142e-13 + 0.03999999999951442 * np.random.random_sample(1407)` | `rng('default')`, then `2.07757162981142e-13 + 0.03999999999951442 * rand(1407, 1)` | 1206–1406 | 192 of 201 |
| F1B8 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0386421099858633' | `np.random.seed(5489)`, then `-6.60322065553918e-11 + 0.04000000006978455 * np.random.random_sample(1608)` | `rng('default')`, then `-6.60322065553918e-11 + 0.04000000006978455 * rand(1608, 1)` | 1407–1607 | 186 of 201 |
| F1B9 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0362577306706216' | `np.random.seed(5489)`, then `9.24632252707891e-10 + 0.040000007524743746 * np.random.random_sample(1809)` | `rng('default')`, then `9.24632252707891e-10 + 0.040000007524743746 * rand(1809, 1)` | 1608–1808 | 0 of 201 |
| F1B10 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0337794959348654' | `np.random.seed(5489)`, then `-1.1328761158335698e-09 + 0.04000007122878671 * np.random.random_sample(2010)` | `rng('default')`, then `-1.1328761158335698e-09 + 0.04000007122878671 * rand(2010, 1)` | 1809–2009 | 0 of 201 |
| F1B11 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0166706281456017' | `np.random.seed(5489)`, then `4.6587811740328444e-08 + 0.039999976860114236 * np.random.random_sample(6231)` | `rng('default')`, then `4.6587811740328444e-08 + 0.039999976860114236 * rand(6231, 1)` | 6030–6230 | 0 of 201 |
| F1B12 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0313928970950694' | `np.random.seed(5489)`, then `1.1689504791217997e-08 + 0.0400000348950411 * np.random.random_sample(6030)` | `rng('default')`, then `1.1689504791217997e-08 + 0.0400000348950411 * rand(6030, 1)` | 5841–6029 | 0 of 189 |
| F1B13 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0139347364633644' | `np.random.seed(5489)`, then `-5.176159851433271e-09 + 0.04000006223822988 * np.random.random_sample(5829)` | `rng('default')`, then `-5.176159851433271e-09 + 0.04000006223822988 * rand(5829, 1)` | 5641–5828 | 1 of 188 |
| F1B14 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00651595656678574' | `np.random.seed(5489)`, then `1.4491502983715598e-08 + 0.03999999917193735 * np.random.random_sample(2211)` | `rng('default')`, then `1.4491502983715598e-08 + 0.03999999917193735 * rand(2211, 1)` | 2024–2210 | 0 of 187 |
| F1B15 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0218173711628903' | `np.random.seed(5489)`, then `6.890811424936638e-09 + 0.04000003103419228 * np.random.random_sample(5628)` | `rng('default')`, then `6.890811424936638e-09 + 0.04000003103419228 * rand(5628, 1)` | 5441–5627 | 0 of 187 |
| F1B16 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0315702395057302' | `np.random.seed(5489)`, then `-1.6579193712340512e-09 + 0.04000003807990467 * np.random.random_sample(5427)` | `rng('default')`, then `-1.6579193712340512e-09 + 0.04000003807990467 * rand(5427, 1)` | 5241–5426 | 1 of 186 |
| F1B17 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0251780235676369' | `np.random.seed(5489)`, then `3.052408209525126e-08 + 0.03999996662625211 * np.random.random_sample(2412)` | `rng('default')`, then `3.052408209525126e-08 + 0.03999996662625211 * rand(2412, 1)` | 2227–2411 | 2 of 185 |
| F1B18 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00115609180396892' | `np.random.seed(5489)`, then `4.299530221435477e-08 + 0.03999997640329568 * np.random.random_sample(5025)` | `rng('default')`, then `4.299530221435477e-08 + 0.03999997640329568 * rand(5025, 1)` | 4840–5024 | 0 of 185 |
| F1B19 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0236829873078035' | `np.random.seed(5489)`, then `4.734137648218506e-08 + 0.039999936094455145 * np.random.random_sample(5226)` | `rng('default')`, then `4.734137648218506e-08 + 0.039999936094455145 * rand(5226, 1)` | 5041–5225 | 1 of 185 |
| F1B20 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0293723830799625' | `np.random.seed(5489)`, then `5.818807955956795e-08 + 0.03999993948432538 * np.random.random_sample(4824)` | `rng('default')`, then `5.818807955956795e-08 + 0.03999993948432538 * rand(4824, 1)` | 4640–4823 | 0 of 184 |
| F1B21 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0153147684030249' | `np.random.seed(5489)`, then `3.8061391673810396e-08 + 0.03999995300897495 * np.random.random_sample(2613)` | `rng('default')`, then `3.8061391673810396e-08 + 0.03999995300897495 * rand(2613, 1)` | 2430–2612 | 0 of 183 |
| F1B22 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0338642833379583' | `np.random.seed(5489)`, then `5.2147915395595046e-08 + 0.039999938790864845 * np.random.random_sample(4623)` | `rng('default')`, then `5.2147915395595046e-08 + 0.039999938790864845 * rand(4623, 1)` | 4440–4622 | 0 of 183 |
| F1B23 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0370043269563979' | `np.random.seed(5489)`, then `8.667797139760847e-10 + 0.04000003428903834 * np.random.random_sample(4422)` | `rng('default')`, then `8.667797139760847e-10 + 0.04000003428903834 * rand(4422, 1)` | 4240–4421 | 0 of 182 |
| F1B24 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.029939821467689' | `np.random.seed(5489)`, then `2.315518033910169e-08 + 0.03999998297474263 * np.random.random_sample(2814)` | `rng('default')`, then `2.315518033910169e-08 + 0.03999998297474263 * rand(2814, 1)` | 2633–2813 | 0 of 181 |
| F1B25 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0309599370370721' | `np.random.seed(5489)`, then `5.460744959689956e-08 + 0.03999995647762821 * np.random.random_sample(4020)` | `rng('default')`, then `5.460744959689956e-08 + 0.03999995647762821 * rand(4020, 1)` | 3839–4019 | 0 of 181 |
| F1B26 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00417034497268241' | `np.random.seed(5489)`, then `1.0062769218582845e-08 + 0.04000000901380101 * np.random.random_sample(4221)` | `rng('default')`, then `1.0062769218582845e-08 + 0.04000000901380101 * rand(4221, 1)` | 4040–4220 | 0 of 181 |
| F1B27 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0198274024439422' | `np.random.seed(5489)`, then `-2.2183524513857966e-08 + 0.04000011969460053 * np.random.random_sample(3015)` | `rng('default')`, then `-2.2183524513857966e-08 + 0.04000011969460053 * rand(3015, 1)` | 2835–3014 | 0 of 180 |
| F1B28 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0357451186954965' | `np.random.seed(5489)`, then `2.059347458047145e-07 + 0.039999883425634854 * np.random.random_sample(3216)` | `rng('default')`, then `2.059347458047145e-07 + 0.039999883425634854 * rand(3216, 1)` | 3036–3215 | 0 of 180 |
| F1B29 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0295396559928462' | `np.random.seed(5489)`, then `-3.7413478912173836e-10 + 0.04000020657432365 * np.random.random_sample(3417)` | `rng('default')`, then `-3.7413478912173836e-10 + 0.04000020657432365 * rand(3417, 1)` | 3237–3416 | 0 of 180 |
| F1B30 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0130494314966655' | `np.random.seed(5489)`, then `1.220815276092857e-07 + 0.039999871853118096 * np.random.random_sample(3618)` | `rng('default')`, then `1.220815276092857e-07 + 0.039999871853118096 * rand(3618, 1)` | 3438–3617 | 0 of 180 |
| F1B31 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0355164269797849' | `np.random.seed(5489)`, then `5.660580542146687e-08 + 0.039999941565553976 * np.random.random_sample(3819)` | `rng('default')`, then `5.660580542146687e-08 + 0.039999941565553976 * rand(3819, 1)` | 3639–3818 | 0 of 180 |
| F1B32 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0313928970950694' | `np.random.seed(5489)`, then `2.4509886336482323e-07 + 0.040000421024374906 * np.random.random_sample(5840)` | `rng('default')`, then `2.4509886336482323e-07 + 0.040000421024374906 * rand(5840, 1)` | 5829–5839 | 0 of 11 |
| F1B33 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0139347364633644' | `np.random.seed(5489)`, then `1.3618416807407996e-06 + 0.03999778552818888 * np.random.random_sample(5638)` | `rng('default')`, then `1.3618416807407996e-06 + 0.03999778552818888 * rand(5638, 1)` | 5628–5637 | 0 of 10 |
| F1B34 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.00651595656678574' | `np.random.seed(5489)`, then `3.9338389603779667e-07 + 0.03999975210783605 * np.random.random_sample(2019)` | `rng('default')`, then `3.9338389603779667e-07 + 0.03999975210783605 * rand(2019, 1)` | 2010–2018 | 0 of 9 |
| F1B35 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0315702395057302' | `np.random.seed(5489)`, then `-1.9148142422348302e-07 + 0.04000231726356013 * np.random.random_sample(5235)` | `rng('default')`, then `-1.9148142422348302e-07 + 0.04000231726356013 * rand(5235, 1)` | 5226–5234 | 0 of 9 |
| F1B36 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3b], column '0.0218173711628903' | `np.random.seed(5489)`, then `-1.3714319772178962e-07 + 0.040001053111506396 * np.random.random_sample(5436)` | `rng('default')`, then `-1.3714319772178962e-07 + 0.040001053111506396 * rand(5436, 1)` | 5427–5435 | 0 of 9 |
| F2B1 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0209774875060721' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(6432)` | `rng('default')`, then `0 + 0.04 * rand(6432, 1)` | 6231–6431 | 201 of 201 |
| F2B2 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0113921981905179' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(6633)` | `rng('default')`, then `0 + 0.04 * rand(6633, 1)` | 6432–6632 | 201 of 201 |
| F2B3 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0361876494321652' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(6834)` | `rng('default')`, then `0 + 0.04 * rand(6834, 1)` | 6633–6833 | 201 of 201 |
| F2B4 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0263081562020053' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(7035)` | `rng('default')`, then `0 + 0.04 * rand(7035, 1)` | 6834–7034 | 201 of 201 |
| F2B5 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0388897709251459' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(7236)` | `rng('default')`, then `0 + 0.04 * rand(7236, 1)` | 7035–7235 | 198 of 201 |
| F2B6 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0229145830514471' | `np.random.seed(5489)`, then `0 + 0.040000000000000056 * np.random.random_sample(7437)` | `rng('default')`, then `0 + 0.040000000000000056 * rand(7437, 1)` | 7236–7436 | 188 of 201 |
| F2B7 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0334289416969378' | `np.random.seed(5489)`, then `0 + 0.03999999999999995 * np.random.random_sample(7638)` | `rng('default')`, then `0 + 0.03999999999999995 * rand(7638, 1)` | 7437–7637 | 180 of 201 |
| F2B8 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00949366677974286' | `np.random.seed(5489)`, then `0 + 0.03999999999999998 * np.random.random_sample(7839)` | `rng('default')`, then `0 + 0.03999999999999998 * rand(7839, 1)` | 7638–7838 | 170 of 200 |
| F2B9 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0388414194163749' | `np.random.seed(5489)`, then `5.962500403133841e-09 + 0.04000001328546317 * np.random.random_sample(8040)` | `rng('default')`, then `5.962500403133841e-09 + 0.04000001328546317 * rand(8040, 1)` | 7839–8039 | 1 of 201 |
| F2B10 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0116911725118036' | `np.random.seed(5489)`, then `4.351817497333377e-08 + 0.04000009935785447 * np.random.random_sample(8241)` | `rng('default')`, then `4.351817497333377e-08 + 0.04000009935785447 * rand(8241, 1)` | 8040–8240 | 0 of 201 |
| F2B11 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0115261727719889' | `np.random.seed(5489)`, then `6.439387147463838e-08 + 0.040000057401876635 * np.random.random_sample(12462)` | `rng('default')`, then `6.439387147463838e-08 + 0.040000057401876635 * rand(12462, 1)` | 12261–12461 | 0 of 201 |
| F2B12 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0310218904056637' | `np.random.seed(5489)`, then `3.0371517564797834e-08 + 0.04000002290632089 * np.random.random_sample(12261)` | `rng('default')`, then `3.0371517564797834e-08 + 0.04000002290632089 * rand(12261, 1)` | 12165–12260 | 0 of 96 |
| F2B13 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.000987256089792068' | `np.random.seed(5489)`, then `2.1783359074878383e-09 + 0.040000124029429034 * np.random.random_sample(8442)` | `rng('default')`, then `2.1783359074878383e-09 + 0.040000124029429034 * rand(8442, 1)` | 8347–8441 | 0 of 95 |
| F2B14 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00190273906242679' | `np.random.seed(5489)`, then `1.4853533344266756e-08 + 0.04000005128681765 * np.random.random_sample(12060)` | `rng('default')`, then `1.4853533344266756e-08 + 0.04000005128681765 * rand(12060, 1)` | 11965–12059 | 0 of 95 |
| F2B15 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0264413503931902' | `np.random.seed(5489)`, then `8.706443229561378e-08 + 0.03999988954804707 * np.random.random_sample(11859)` | `rng('default')`, then `8.706443229561378e-08 + 0.03999988954804707 * rand(11859, 1)` | 11765–11858 | 0 of 94 |
| F2B16 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0143426250283647' | `np.random.seed(5489)`, then `-2.2110022587090716e-08 + 0.0400001112218512 * np.random.random_sample(11658)` | `rng('default')`, then `-2.2110022587090716e-08 + 0.0400001112218512 * rand(11658, 1)` | 11565–11657 | 0 of 93 |
| F2B17 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0273244738429735' | `np.random.seed(5489)`, then `3.914902043170021e-08 + 0.039999991253986705 * np.random.random_sample(8643)` | `rng('default')`, then `3.914902043170021e-08 + 0.039999991253986705 * rand(8643, 1)` | 8551–8642 | 0 of 92 |
| F2B18 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0301242759489882' | `np.random.seed(5489)`, then `-2.6791522254182576e-08 + 0.040000110671464334 * np.random.random_sample(11457)` | `rng('default')`, then `-2.6791522254182576e-08 + 0.040000110671464334 * rand(11457, 1)` | 11365–11456 | 0 of 92 |
| F2B19 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00594409793724903' | `np.random.seed(5489)`, then `-5.8432795470297894e-08 + 0.040000269550900185 * np.random.random_sample(11055)` | `rng('default')`, then `-5.8432795470297894e-08 + 0.040000269550900185 * rand(11055, 1)` | 10964–11054 | 0 of 91 |
| F2B20 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00276963852262215' | `np.random.seed(5489)`, then `8.024125764186096e-08 + 0.03999991471149657 * np.random.random_sample(11256)` | `rng('default')`, then `8.024125764186096e-08 + 0.03999991471149657 * rand(11256, 1)` | 11165–11255 | 0 of 91 |
| F2B21 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.000975426065230701' | `np.random.seed(5489)`, then `1.0219702353125859e-07 + 0.03999987700481337 * np.random.random_sample(8844)` | `rng('default')`, then `1.0219702353125859e-07 + 0.03999987700481337 * rand(8844, 1)` | 8754–8843 | 0 of 90 |
| F2B22 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00118022314380568' | `np.random.seed(5489)`, then `1.479692161368562e-07 + 0.039999850761556176 * np.random.random_sample(10854)` | `rng('default')`, then `1.479692161368562e-07 + 0.039999850761556176 * rand(10854, 1)` | 10764–10853 | 0 of 90 |
| F2B23 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00778593677061206' | `np.random.seed(5489)`, then `1.3260591659458587e-08 + 0.04000010093507432 * np.random.random_sample(10653)` | `rng('default')`, then `1.3260591659458587e-08 + 0.04000010093507432 * rand(10653, 1)` | 10564–10652 | 0 of 89 |
| F2B24 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.006207682432164' | `np.random.seed(5489)`, then `6.426055094641003e-08 + 0.039999998921704624 * np.random.random_sample(9045)` | `rng('default')`, then `6.426055094641003e-08 + 0.039999998921704624 * rand(9045, 1)` | 8957–9044 | 0 of 88 |
| F2B25 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0114044620826404' | `np.random.seed(5489)`, then `1.4067398778142004e-07 + 0.039999857965965946 * np.random.random_sample(10452)` | `rng('default')`, then `1.4067398778142004e-07 + 0.039999857965965946 * rand(10452, 1)` | 10364–10451 | 1 of 88 |
| F2B26 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00447602643087291' | `np.random.seed(5489)`, then `1.953488640987766e-07 + 0.039999859581579734 * np.random.random_sample(10050)` | `rng('default')`, then `1.953488640987766e-07 + 0.039999859581579734 * rand(10050, 1)` | 9963–10049 | 0 of 87 |
| F2B27 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00612273401277918' | `np.random.seed(5489)`, then `1.7500010707216518e-07 + 0.039999796550167444 * np.random.random_sample(10251)` | `rng('default')`, then `1.7500010707216518e-07 + 0.039999796550167444 * rand(10251, 1)` | 10164–10250 | 0 of 87 |
| F2B28 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.028241133193404' | `np.random.seed(5489)`, then `2.533926311727719e-07 + 0.0399996572256662 * np.random.random_sample(9246)` | `rng('default')`, then `2.533926311727719e-07 + 0.0399996572256662 * rand(9246, 1)` | 9160–9245 | 0 of 86 |
| F2B29 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0194127823145119' | `np.random.seed(5489)`, then `9.8121144249258e-07 + 0.03999874738272105 * np.random.random_sample(9447)` | `rng('default')`, then `9.8121144249258e-07 + 0.03999874738272105 * rand(9447, 1)` | 9361–9446 | 0 of 86 |
| F2B30 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0376424072825853' | `np.random.seed(5489)`, then `3.099336892894988e-07 + 0.039999856912270315 * np.random.random_sample(9648)` | `rng('default')`, then `3.099336892894988e-07 + 0.039999856912270315 * rand(9648, 1)` | 9562–9647 | 0 of 86 |
| F2B31 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0177646414086814' | `np.random.seed(5489)`, then `7.987554562563504e-08 + 0.040000092253308465 * np.random.random_sample(9849)` | `rng('default')`, then `7.987554562563504e-08 + 0.040000092253308465 * rand(9849, 1)` | 9763–9848 | 0 of 86 |
| F2B32 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0310218904056637' | `np.random.seed(5489)`, then `7.535943192041317e-08 + 0.040000065760137996 * np.random.random_sample(12162)` | `rng('default')`, then `7.535943192041317e-08 + 0.040000065760137996 * rand(12162, 1)` | 12089–12161 | 0 of 73 |
| F2B33 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.000987256089792068' | `np.random.seed(5489)`, then `2.5571492004786145e-07 + 0.03999976394480958 * np.random.random_sample(8342)` | `rng('default')`, then `2.5571492004786145e-07 + 0.03999976394480958 * rand(8342, 1)` | 8271–8341 | 0 of 71 |
| F2B34 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00190273906242679' | `np.random.seed(5489)`, then `1.4328652211265114e-07 + 0.03999990078999769 * np.random.random_sample(11960)` | `rng('default')`, then `1.4328652211265114e-07 + 0.03999990078999769 * rand(11960, 1)` | 11889–11959 | 0 of 71 |
| F2B35 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0264413503931902' | `np.random.seed(5489)`, then `1.2456693576287647e-07 + 0.03999992880343083 * np.random.random_sample(11758)` | `rng('default')`, then `1.2456693576287647e-07 + 0.03999992880343083 * rand(11758, 1)` | 11689–11757 | 0 of 69 |
| F2B36 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0143426250283647' | `np.random.seed(5489)`, then `4.742114789388352e-08 + 0.04000018998408961 * np.random.random_sample(11556)` | `rng('default')`, then `4.742114789388352e-08 + 0.04000018998408961 * rand(11556, 1)` | 11488–11555 | 0 of 68 |
| F2B37 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0273244738429735' | `np.random.seed(5489)`, then `-4.330846177166836e-08 + 0.040000331145355346 * np.random.random_sample(8540)` | `rng('default')`, then `-4.330846177166836e-08 + 0.040000331145355346 * rand(8540, 1)` | 8474–8539 | 0 of 66 |
| F2B38 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.0301242759489882' | `np.random.seed(5489)`, then `1.7528703770072762e-07 + 0.039999888212332184 * np.random.random_sample(11354)` | `rng('default')`, then `1.7528703770072762e-07 + 0.039999888212332184 * rand(11354, 1)` | 11288–11353 | 0 of 66 |
| F2B39 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00276963852262215' | `np.random.seed(5489)`, then `1.0506206650495731e-07 + 0.040000008612342944 * np.random.random_sample(11152)` | `rng('default')`, then `1.0506206650495731e-07 + 0.040000008612342944 * rand(11152, 1)` | 11088–11151 | 0 of 64 |
| F2B40 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3c], column '0.00594409793724903' | `np.random.seed(5489)`, then `1.4278026379613284e-07 + 0.040000032284626424 * np.random.random_sample(10951)` | `rng('default')`, then `1.4278026379613284e-07 + 0.040000032284626424 * rand(10951, 1)` | 10888–10950 | 0 of 63 |
| F3B1 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.018827865434968' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(12663)` | `rng('default')`, then `0 + 0.04 * rand(12663, 1)` | 12462–12662 | 201 of 201 |
| F3B2 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00585282536829054' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(12864)` | `rng('default')`, then `0 + 0.04 * rand(12864, 1)` | 12663–12863 | 201 of 201 |
| F3B3 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.000649672948579512' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(13065)` | `rng('default')`, then `0 + 0.04 * rand(13065, 1)` | 12864–13064 | 201 of 201 |
| F3B4 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0312514858104822' | `np.random.seed(5489)`, then `0 + 0.04 * np.random.random_sample(13266)` | `rng('default')`, then `0 + 0.04 * rand(13266, 1)` | 13065–13265 | 201 of 201 |
| F3B5 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.021736380178441' | `np.random.seed(5489)`, then `0 + 0.04000000000000005 * np.random.random_sample(13467)` | `rng('default')`, then `0 + 0.04000000000000005 * rand(13467, 1)` | 13266–13466 | 196 of 201 |
| F3B6 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0353118251947517' | `np.random.seed(5489)`, then `0 + 0.04000000000000004 * np.random.random_sample(13668)` | `rng('default')`, then `0 + 0.04000000000000004 * rand(13668, 1)` | 13467–13667 | 182 of 201 |
| F3B7 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0234493269319474' | `np.random.seed(5489)`, then `0 + 0.039999999999999994 * np.random.random_sample(13869)` | `rng('default')`, then `0 + 0.039999999999999994 * rand(13869, 1)` | 13668–13868 | 168 of 201 |
| F3B8 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0352863801139601' | `np.random.seed(5489)`, then `0 + 0.040000000000000015 * np.random.random_sample(14070)` | `rng('default')`, then `0 + 0.040000000000000015 * rand(14070, 1)` | 13869–14069 | 156 of 201 |
| F3B9 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0252227333602365' | `np.random.seed(5489)`, then `3.166475602556229e-08 + 0.03999998152963247 * np.random.random_sample(14271)` | `rng('default')`, then `3.166475602556229e-08 + 0.03999998152963247 * rand(14271, 1)` | 14070–14270 | 1 of 201 |
| F3B10 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0289467412160841' | `np.random.seed(5489)`, then `7.398689619297905e-08 + 0.040000189519324346 * np.random.random_sample(14472)` | `rng('default')`, then `7.398689619297905e-08 + 0.040000189519324346 * rand(14472, 1)` | 14271–14471 | 0 of 201 |
| F3B11 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0390922014570879' | `np.random.seed(5489)`, then `1.949961251843102e-07 + 0.039999829863537596 * np.random.random_sample(14576)` | `rng('default')`, then `1.949961251843102e-07 + 0.039999829863537596 * rand(14576, 1)` | 14511–14575 | 0 of 65 |
| F3B12 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0230931980299446' | `np.random.seed(5489)`, then `1.966327934956047e-07 + 0.03999986764307371 * np.random.random_sample(14775)` | `rng('default')`, then `1.966327934956047e-07 + 0.03999986764307371 * rand(14775, 1)` | 14714–14774 | 0 of 61 |
| F3B13 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0371498111200729' | `np.random.seed(5489)`, then `-7.681464294501117e-09 + 0.04000036791865198 * np.random.random_sample(14974)` | `rng('default')`, then `-7.681464294501117e-09 + 0.04000036791865198 * rand(14974, 1)` | 14917–14973 | 1 of 57 |
| F3B14 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00885717777020821' | `np.random.seed(5489)`, then `4.4311486157785906e-07 + 0.03999953825701524 * np.random.random_sample(15173)` | `rng('default')`, then `4.4311486157785906e-07 + 0.03999953825701524 * rand(15173, 1)` | 15120–15172 | 0 of 53 |
| F3B15 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.02920446586376' | `np.random.seed(5489)`, then `5.058300040668151e-07 + 0.03999977594355786 * np.random.random_sample(15372)` | `rng('default')`, then `5.058300040668151e-07 + 0.03999977594355786 * rand(15372, 1)` | 15322–15371 | 0 of 50 |
| F3B16 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00742764475267739' | `np.random.seed(5489)`, then `6.573953286251322e-07 + 0.040001773487459806 * np.random.random_sample(15573)` | `rng('default')`, then `6.573953286251322e-07 + 0.040001773487459806 * rand(15573, 1)` | 15523–15572 | 0 of 50 |
| F3B17 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0199629626118804' | `np.random.seed(5489)`, then `7.548406064233903e-07 + 0.04000062859317531 * np.random.random_sample(15774)` | `rng('default')`, then `7.548406064233903e-07 + 0.04000062859317531 * rand(15774, 1)` | 15724–15773 | 0 of 50 |
| F3B18 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0100077160526978' | `np.random.seed(5489)`, then `2.7217118631767123e-07 + 0.040000622619089335 * np.random.random_sample(15975)` | `rng('default')`, then `2.7217118631767123e-07 + 0.040000622619089335 * rand(15975, 1)` | 15925–15974 | 0 of 50 |
| F3B19 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0390922014570879' | `np.random.seed(5489)`, then `1.9380553454087512e-07 + 0.03999995327600388 * np.random.random_sample(14631)` | `rng('default')`, then `1.9380553454087512e-07 + 0.03999995327600388 * rand(14631, 1)` | 14582–14630 | 0 of 49 |
| F3B20 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0230931980299446' | `np.random.seed(5489)`, then `1.5381024311145186e-07 + 0.04000018542373195 * np.random.random_sample(14830)` | `rng('default')`, then `1.5381024311145186e-07 + 0.04000018542373195 * rand(14830, 1)` | 14784–14829 | 0 of 45 |
| F3B21 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0371498111200729' | `np.random.seed(5489)`, then `2.3733086430832717e-07 + 0.040000015119123294 * np.random.random_sample(15028)` | `rng('default')`, then `2.3733086430832717e-07 + 0.040000015119123294 * rand(15028, 1)` | 14988–15027 | 0 of 40 |
| F3B22 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0390922014570879' | `np.random.seed(5489)`, then `6.682436510738188e-08 + 0.04000014887192672 * np.random.random_sample(14673)` | `rng('default')`, then `6.682436510738188e-08 + 0.04000014887192672 * rand(14673, 1)` | 14637–14672 | 0 of 36 |
| F3B23 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00885717777020821' | `np.random.seed(5489)`, then `6.112515964877552e-07 + 0.039999534690243733 * np.random.random_sample(15227)` | `rng('default')`, then `6.112515964877552e-07 + 0.039999534690243733 * rand(15227, 1)` | 15191–15226 | 0 of 36 |
| F3B24 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0390922014570879' | `np.random.seed(5489)`, then `1.6280883266203694e-07 + 0.039999851294494425 * np.random.random_sample(14506)` | `rng('default')`, then `1.6280883266203694e-07 + 0.039999851294494425 * rand(14506, 1)` | 14472–14505 | 0 of 34 |
| F3B25 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0230931980299446' | `np.random.seed(5489)`, then `8.285725573362046e-08 + 0.04000020659076909 * np.random.random_sample(14874)` | `rng('default')`, then `8.285725573362046e-08 + 0.04000020659076909 * rand(14874, 1)` | 14840–14873 | 0 of 34 |
| F3B26 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.02920446586376' | `np.random.seed(5489)`, then `1.0603206386586295e-06 + 0.03999931372820619 * np.random.random_sample(15427)` | `rng('default')`, then `1.0603206386586295e-06 + 0.03999931372820619 * rand(15427, 1)` | 15394–15426 | 0 of 33 |
| F3B27 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00742764475267739' | `np.random.seed(5489)`, then `2.9600557382818138e-06 + 0.03999983996943708 * np.random.random_sample(15628)` | `rng('default')`, then `2.9600557382818138e-06 + 0.03999983996943708 * rand(15628, 1)` | 15595–15627 | 0 of 33 |
| F3B28 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0199629626118804' | `np.random.seed(5489)`, then `3.870226007656602e-06 + 0.039995747390289264 * np.random.random_sample(15829)` | `rng('default')`, then `3.870226007656602e-06 + 0.039995747390289264 * rand(15829, 1)` | 15796–15828 | 0 of 33 |
| F3B29 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0230931980299446' | `np.random.seed(5489)`, then `1.912265678270797e-07 + 0.03999978919458745 * np.random.random_sample(14705)` | `rng('default')`, then `1.912265678270797e-07 + 0.03999978919458745 * rand(14705, 1)` | 14673–14704 | 0 of 32 |
| F3B30 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0371498111200729' | `np.random.seed(5489)`, then `3.923778675724021e-07 + 0.03999948677919457 * np.random.random_sample(15075)` | `rng('default')`, then `3.923778675724021e-07 + 0.03999948677919457 * rand(15075, 1)` | 15044–15074 | 0 of 31 |
| F3B31 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0371498111200729' | `np.random.seed(5489)`, then `-1.0987311993906901e-07 + 0.04000040256034549 * np.random.random_sample(14904)` | `rng('default')`, then `-1.0987311993906901e-07 + 0.04000040256034549 * rand(14904, 1)` | 14874–14903 | 0 of 30 |
| F3B32 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00885717777020821' | `np.random.seed(5489)`, then `4.163835717087283e-07 + 0.03999953734454297 * np.random.random_sample(15276)` | `rng('default')`, then `4.163835717087283e-07 + 0.03999953734454297 * rand(15276, 1)` | 15247–15275 | 0 of 29 |
| F3B33 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00885717777020821' | `np.random.seed(5489)`, then `-1.0191225891312272e-07 + 0.040000557820490834 * np.random.random_sample(15103)` | `rng('default')`, then `-1.0191225891312272e-07 + 0.040000557820490834 * rand(15103, 1)` | 15075–15102 | 0 of 28 |
| F3B34 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.02920446586376' | `np.random.seed(5489)`, then `1.1342436974023928e-07 + 0.04000077310630629 * np.random.random_sample(15477)` | `rng('default')`, then `1.1342436974023928e-07 + 0.04000077310630629 * rand(15477, 1)` | 15449–15476 | 0 of 28 |
| F3B35 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00742764475267739' | `np.random.seed(5489)`, then `-2.3467553107898997e-06 + 0.04000873063112642 * np.random.random_sample(15678)` | `rng('default')`, then `-2.3467553107898997e-06 + 0.04000873063112642 * rand(15678, 1)` | 15650–15677 | 0 of 28 |
| F3B36 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0199629626118804' | `np.random.seed(5489)`, then `2.2740000225479617e-06 + 0.039998369303753174 * np.random.random_sample(15879)` | `rng('default')`, then `2.2740000225479617e-06 + 0.039998369303753174 * rand(15879, 1)` | 15851–15878 | 0 of 28 |
| F3B37 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.02920446586376' | `np.random.seed(5489)`, then `6.659238548506474e-07 + 0.039999309837443806 * np.random.random_sample(15303)` | `rng('default')`, then `6.659238548506474e-07 + 0.039999309837443806 * rand(15303, 1)` | 15276–15302 | 0 of 27 |
| F3B38 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.00742764475267739' | `np.random.seed(5489)`, then `1.956304780607876e-06 + 0.039998262743685585 * np.random.random_sample(15504)` | `rng('default')`, then `1.956304780607876e-06 + 0.039998262743685585 * rand(15504, 1)` | 15477–15503 | 0 of 27 |
| F3B39 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0199629626118804' | `np.random.seed(5489)`, then `-3.585500876410186e-07 + 0.040002297549776945 * np.random.random_sample(15705)` | `rng('default')`, then `-3.585500876410186e-07 + 0.040002297549776945 * rand(15705, 1)` | 15678–15704 | 0 of 27 |
| F3B40 | 41467_2022_30901_MOESM5_ESM.xlsx [Fig 3d], column '0.0100077160526978' | `np.random.seed(5489)`, then `8.544844230518045e-07 + 0.03999930446673676 * np.random.random_sample(15906)` | `rng('default')`, then `8.544844230518045e-07 + 0.03999930446673676 * rand(15906, 1)` | 15879–15905 | 0 of 27 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Nature-Communications-2022-PMC9170737-10.1038--s41467-022-30901-8-graphene-plasmon-source-data.csv` | the three sheets transcribed (603 rows × 31 columns) |
| `replay.py` | NumPy replay; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | MATLAB/Octave replay |
| `checks.py` | the supporting observations above |
| `compare.csv` | published, generated and diff for every cell, long format |
| `transcribe.py` | optional helper that rebuilds the CSV from the workbook in `sources/` |
| `screen/` | the CSV inputs and JSON outputs of `rngdetect screen` on the other sheets |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "We acknowledge support from the National Science Foundation of China (61975025, 51991340, U2130106), the Key project of Zhejiang Laboratory (2020KFY00562) and the National Key Research and Development Program (2021YFB2800602, 2021YFA1200503). This work was also supported by the European Union’s Horizon 2020 research and innovation program under Grant Agreement GrapheneCore3 881603. G.S. acknowledges the German Research Foundation DFG (CRC 1375 NOA project B5) and the Daimler und Benz foundation for financial support."
