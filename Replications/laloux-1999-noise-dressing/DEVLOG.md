
> The 2026-11-24 and 2026-12-25 entries were reconstructed on 2026-12-26 from the working sessions. The 2026-12-26 entry was written the same day.

---

## 2026-11-24 — Choosing the paper

- Wanted a paper that works with free data and tests a phenomenon, not a trading strategy, after survivorship bias limited both Gatev and J&T.
- First picks were DeMiguel, Garlappi & Uppal (2009) and Breeden & Litzenberger (1978). Couldn't get the full text of either. New rule: check that the paper is free before choosing it.
- Chose Laloux et al. (1999): free on arXiv, and it runs on the price file I already have.
- Stopped early on page 1, because the paper assumes eigenvalues and Markowitz theory. Started with eigenvectors and eigenvalues.

## 2026-12-25 — Background maths

- PCA, then the MIT 18.S096 portfolio theory lecture. Notes kept locally, not in this repo.
- The links that matter for this paper: the first principal component of stock returns is the market, and Markowitz weights use the inverse of the matrix, so the smallest eigenvalues get the most weight.

## 2026-12-26 — Paper, code and results

### Paper

- Finished reading; notes in `notes.md`.
- Found a typo: the paper prints the market-removed variance as 1 − λ_max/N. It has to be 1 − λ₁/N, otherwise the answer is 0.99 and not 0.85.
- The paper doesn't build any portfolios. Its Markowitz point is an argument, so testing it would be my own extension.

### Decisions

- **Window: January 2021 to December 2025.** About the paper's length (1254 days against 1309), already in the J&T price file, and it avoids the March 2020 crash.
- **Q is calculated from the data (2.60), not forced to the paper's 3.22.** The formula works for any Q of 1 or more, and matching it would mean throwing stocks away.
- **Stocks with missing days are dropped, not the days.** Dropping days would let one recent listing remove years of data for everyone. Pairwise correlations or filling with zeros would break the noise formula or fake the correlations. 17 of 503 tickers dropped.
- **GOOG, FOX and NWS dropped.** The smallest eigenvalue was 0.003, far below anything noise can produce. The cause was three companies listed twice: GOOG/GOOGL (0.995), FOX/FOXA (0.987) and NWS/NWSA (0.973). They were the only pairs above 0.95. Highly correlated but different companies stay in, because that is real structure.
- **Fit chosen before seeing the result, and not adjusted afterwards** when it didn't match the paper.

### Bugs hit

1. **Slice ended in 2024.** T came out as 1004. Caught by comparing it with the expected number of trading days in five years.
2. **`*` instead of `@` for the correlation matrix.** pandas matched labels and filled the matrix with NaN, and numpy only reported "Eigenvalues did not converge".
3. **Matrix product in the wrong order.** Gave a 1254 × 1254 matrix of days. The eigenvalues still added up to N, so the sum check passed. Only the shape check caught it.
4. **Noise edges didn't change between steps.** The paper's test values were still in use in place of my Q and variance.
5. **Brackets:** `(1 - lam1) / N` in place of `1 - lam1 / N` gave a negative variance.
6. **`np.sqrt` instead of squaring the errors.** Every error became NaN, and `argmin` returned the first candidate, 0.20, which looked like a real answer.
7. **Market sign flipped by hand.** An eigenvector's sign is arbitrary, so `-u_market` could be wrong on another machine. Now uses `np.sign` of the mean.
8. **Market not actually removed** in the first version of the last test. Caught because the largest eigenvalue was still 149.21.

### Results

- **Market:** largest eigenvalue 149.2, which is 30.9% of the variance (paper: 15%), with near-equal weights on every stock.
- **Noise fit:** best variance 0.38, 79% of eigenvalues inside (paper: 0.74 and 94%). Not self-consistent: 72% of the variance is above the edge, but the fit leaves room for 62%.
- **Shuffled control:** 100% of eigenvalues inside, 97% of eigenvectors look random. So the code is right and the mismatch is in the data.
- **Eigenvectors:** 44% look random overall, 51% of those inside the noise range.
- **Market removed:** random share rises to 54%. 25 eigenvalues still above the edge. The two largest (43.7 and 30.4) are utilities against chips, and mostly software against banks, insurers and oil services.
- My guess before looking at the groups was "AI stocks". Partly right: one end was semiconductors, but it includes car and industrial chip makers. I hadn't thought about the opposite end.

### Open items

- [x] Test 1: eigenvalue spectrum
- [x] Test 2: eigenvectors
- [x] Shuffled control
- [x] Market-removed rerun
- [x] README
- [ ] Commit and push, add the row to the root README
- [ ] Extension: Markowitz test, predicted against realised risk (build on 2021-2023, test on 2024-2025). Fix the split date and the noise edge before running it.
- Not planned: the paper's other markets and its volatility matrices. The second needs intraday data.

## Known limitations (carried to README)

- Survivors only: today's S&P 500 with complete history.
- One shuffle, no formal significance test.
- Can't tell whether the patterns inside the noise range are real or come from unequal variance.
- No out-of-sample check.

## Learned

- `@` is matrix multiplication and `*` is cell by cell.
- One check isn't enough. The sum passed on a wrong matrix, and `argmin` gave a normal-looking number from NaN.
- A control where the answer is known (shuffled data) is what separates "my code is wrong" from "the data is different".
- "Not random" isn't the same as "useful".