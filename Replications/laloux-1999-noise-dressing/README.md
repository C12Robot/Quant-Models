# Laloux et al. (1999) — Noise Dressing of Financial Correlation Matrices

Independently implemented from the original methodology; results compared against the paper's published findings.

**Paper:** Laloux, L., Cizeau, P., Bouchaud, J.-P. and Potters, M. (1999). _Noise Dressing of Financial Correlation Matrices._ Physical Review Letters, 83, 1467. [arXiv:cond-mat/9810255](https://arxiv.org/abs/cond-mat/9810255)

**Status:** The method works and the market mode reproduces. The paper's 94% noise figure does **not** reproduce on 2021-2025 data.

---

## The paper's claim

A correlation matrix estimated from past returns is mostly measurement noise. Random matrix theory (the Marchenko-Pastur law) gives the exact range of eigenvalues that pure noise would produce. For 406 S&P 500 stocks in 1991-96, 94% of the eigenvalues fit that range and their eigenvectors look random. Only about 6% carry information, led by one very large eigenvalue: the market itself.

## What I built

- **Data:** current S&P 500 constituents, daily adjusted closes from yfinance, January 2021 to December 2025. Stocks without complete history are dropped, leaving **N = 483 stocks, T = 1254 days, Q = T/N = 2.60** (paper: 406, 1309, 3.22).
- **Test 1, eigenvalues:** the spectrum of the correlation matrix against the Marchenko-Pastur curve, in the paper's three steps: everything is noise, market removed, and best-fit noise variance.
- **Test 2, eigenvectors:** whether the eigenvector weights follow the Porter-Thomas (standard normal) distribution expected from noise.
- **My additions, not in the paper:**
    - a shuffled-returns control
    - a randomness check on every eigenvector, using the average fourth power of its weights
    - a rerun with the market removed, to see what structure is left

## Results

### Test 1: eigenvalues

| Noise variance          | Noise range    | Above | Below | Inside |
| ----------------------- | -------------- | ----- | ----- | ------ |
| 1 (everything is noise) | 0.144 to 2.626 | 17    | 125   | 70.6%  |
| 0.69 (market removed)   | 0.099 to 1.815 | 25    | 83    | 77.6%  |
| 0.38 (best fit)         | 0.055 to 0.998 | 71    | 29    | 79.3%  |

|This replication|Paper|
|---|---|---|
|Market's share of total variance|**30.9%**|15%|
|Largest eigenvalue / upper noise edge|57|25|
|Best-fit noise variance|0.38|0.74|
|Eigenvalues inside the noise range|**79%**|**94%**|
|Variance above the edge|72%|26%|


No single noise curve describes this data. The best fit matches the peak, is too high from about 0.1 to 0.7, and misses the tail above 1. It also isn't self-consistent: a noise variance of 0.38 leaves 62% of the variance for real structure, but the eigenvalues above the edge hold 72%. In the paper the two figures agree at 26%.

### Control: shuffled returns

Shuffling each stock's days separately keeps its return distribution and removes the links between stocks.

|Shuffled|Real|
|---|---|---|
|Eigenvalues inside the noise range|**100%** (variance 1)|79% (best fit)|
|Eigenvectors consistent with random|**97%**|44%|

The method recognises noise when the data is noise, so the mismatch in Test 1 comes from the real data and not from the code.

### Test 2: eigenvectors
- **Market eigenvector: reproduces.** Nearly equal weights on all 483 stocks (mean 0.97, standard deviation 0.24, where 1 means equal weight).
- **Eigenvectors inside the noise range: only partly.** For random weights the average fourth power is 3. Of the 383 eigenvectors inside the best-fit range, 51% are within 0.45 of 3 (about two standard errors), against 97% in the shuffled control.

So an eigenvalue inside the noise range does not guarantee a random eigenvector here.

### What is left after removing the market

With the market removed and each stock rescaled to unit variance, 25 eigenvalues are still above the noise edge (2.63). The two largest split into recognisable sectors, although the code uses no sector labels:

|Eigenvalue|One end|Other end|
|---|---|---|
|43.7|utilities (DUK, SO, AEP, XEL)|semiconductors (NVDA, MU, AMAT, LRCX)|
|30.4|mostly software (MSFT, ADBE, NOW, INTU)|banks, insurers, oil services (BAC, RF, PRU, HAL)|

The share of eigenvectors that look random rises only from 44% to 54%.

## What reproduces and what doesn't

|Paper's finding|Here|
|---|---|
|The largest eigenvalue is the market, far above the noise edge|Reproduces, about twice as strong|
|A few large eigenvalues carry real structure|Reproduces: the market, then sectors|
|94% of eigenvalues fit one noise curve|Does not reproduce (79%, poor fit)|
|Eigenvectors inside the range look random|Only partly (51%)|

**Possible reasons, not tested separately:** stocks moved together more in 2021-2025, sector structure is strong, and the noise formula assumes equal variance, which fails once the market and sectors take different shares of each stock. The patterns inside the noise range could therefore be real structure or a side effect of unequal variance. This replication does not settle which.

## Divergence from the paper

- **Sample:** 2021-2025 instead of 1991-96.
- **Universe:** today's S&P 500 constituents with complete history, so survivors only. The effect should be smaller than in a return study, because the subject is correlation and not performance, but it isn't measured.
- **Duplicate share classes removed:** GOOG, FOX and NWS are dropped because GOOGL, FOXA and NWSA are the same companies (correlations 0.995, 0.987 and 0.973). Keeping both creates near-zero eigenvalues that say nothing about the market. The paper doesn't discuss this.
- **Fitting method:** the paper doesn't say how it fits the noise variance. I minimise the squared distance between the curve and the histogram (bin width 0.05, range 0 to 4), which gives most weight to the peak.
- **Typo in the paper:** it prints the market-removed variance as 1 − λ_max/N. The numbers only work with the largest eigenvalue, 1 − λ₁/N, which is what I use.

## Known limitations

- One shuffle with one random seed. No formal significance test.
- The eigenvector check can show that weights are not random, but it can't prove that they are.
- No out-of-sample check, so nothing here shows the structure is stable or useful.
- Not replicated: the paper's other markets (such as Paris) and its volatility correlation matrices.

## Planned extension

The paper argues that Markowitz portfolios built on historical correlations are unreliable, because their weights lean on the noisiest eigenvalues, but it doesn't test this. The next step is to build minimum-variance portfolios on 2021-2023 data, from the raw and the cleaned matrix, and compare predicted with realised risk in 2024-2025.

## Repository contents

```
├── README.md
├── DEVLOG.md
├── notes.md
├── src/
│   └── noise_dressing.py
└── results/
    ├── fig1_spectrum.png
    └── fig2_eigenvectors.png
```

## How to run

```bash
pip install pandas numpy matplotlib
python src/noise_dressing.py
```

The script reads daily prices from `data/prices.csv`, which is not committed. It is the same file that the `jegadeesh-titman-1993-momentum` replication downloads from Yahoo Finance on its first run, so run that script once and copy its `data/prices.csv` here. Results can shift slightly if Yahoo revises its adjusted prices.