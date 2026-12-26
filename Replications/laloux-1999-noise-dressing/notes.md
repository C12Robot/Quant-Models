# Laloux et al. (1999) — Noise Dressing of Financial Correlation Matrices

**Authors:** Laurent Laloux, Pierre Cizeau, Jean-Philippe Bouchaud, Marc Potters (Science & Finance)  
**Published:** Physical Review Letters 83, 1467 (1999). Read as the arXiv preprint cond-mat/9810255 (20 Oct 1998)  
**Data:** $N = 406$ S&P 500 stocks, daily price changes 1991-96, $T = 1309$ days  
**Background:** [[Eigenvectors and Eigenvalues]], [[PCA]], [[Portfolio Theory (MIT 18.S096 L14)]]

---

## What This Paper Is About

A correlation matrix measured from past prices is part real structure and part measurement noise. The paper asks how much is noise, and answers by comparing the matrix's eigenvalues with those of a purely random matrix. For the S&P 500, 94% of the eigenvalues fit the random prediction. The uncomfortable part is which ones: the smallest eigenvalues, the ones Markowitz uses to build "least risky" portfolios, are dominated by noise.

---

## The Problem

Estimating how assets move together is central to risk management, because large losses come from correlated moves. Example: long stocks and short bonds is risky because the two move in opposite directions in a crisis, so both legs lose at once.

With $N$ assets there are $N(N-1)/2$ correlations to estimate from $N$ time series of length $T$.

- **If $T$ is not very large compared to $N$:** the estimates are noisy, and the matrix is to a large extent random.
- **It isn't a rare case:** here $T$ is more than 3 times $N$, and most of the spectrum still looks like noise.

**Why the smallest eigenvalues matter most**

- They are the most sensitive to noise.
- Their eigenvectors give the least risky portfolios in Markowitz theory. A unit-length portfolio along eigenvector $v_k$ has variance $\lambda_k$, and the optimal weights use $C^{-1}$, which turns $\lambda$ into $1/\lambda$.
- So the optimizer leans hardest on the least reliable part of the matrix.

---

## Setup

### The empirical correlation matrix (eq. 1)

$$  
C_{ij} = \frac{1}{T}\sum_{t=1}^{T} \delta x_i(t)\,\delta x_j(t)  
\qquad\Longleftrightarrow\qquad  
C = \frac{1}{T} M M^T  
$$

- $\delta x_i(t)$: price change of asset $i$ on day $t$, with the mean removed and rescaled to unit volatility
- $M$: the $N \times T$ matrix with $M_{it} = \delta x_i(t)$
- "Empirical" means measured from data. The true correlation matrix is never observed.

Even if the true matrix were the identity (no correlations at all), a finite sample would still produce non-trivial eigenvalues and eigenvectors.

### The null hypothesis

Assume the assets are uncorrelated: the entries $M_{it}$ are independent, identically distributed random variables. This is not a claim about real stocks. It is a benchmark, like the "no effect" assumption in a t-test: work out what pure noise would produce, then look for deviations from it.

---

## What Pure Noise Looks Like

### Density of eigenvalues (eq. 2)

$$  
\rho_C(\lambda) = \frac{1}{N}\frac{dn(\lambda)}{d\lambda}  
$$

$n(\lambda)$ is the number of eigenvalues of $C$ less than $\lambda$, so $\rho_C$ is a normalized histogram of the eigenvalues.

### Marčenko-Pastur law (eq. 3)

For a random $M$, as $N, T \to \infty$ with $Q = T/N \ge 1$ fixed:

$$  
\rho_C(\lambda) = \frac{Q}{2\pi\sigma^2}\,\frac{\sqrt{(\lambda_{\max}-\lambda)(\lambda-\lambda_{\min})}}{\lambda},  
\qquad  
\lambda_{\min}^{\max} = \sigma^2\left(1 + \frac{1}{Q} \pm 2\sqrt{\frac{1}{Q}}\right)  
$$

$\sigma^2$ is the variance of the entries of $M$, equal to $1$ after standardizing. The paper cites this result and does not prove it (outline in the appendix).

- **Eigenvalue inside $[\lambda_{\min}, \lambda_{\max}]$:** can't be told apart from noise
- **Eigenvalue outside:** may carry real information

|Condition|Why it's needed|
|---|---|
|i.i.d. entries|no true correlations, and every asset can be treated the same|
|$N, T \to \infty$|random averages become exact|
|$Q$ fixed|the result depends on $N$ and $T$ only through $Q$|
|$Q \ge 1$|if $T < N$, then $N - T$ eigenvalues are exactly $0$|

### Shape of the noise curve

- **Lower edge:** $\lambda_{\min} = \sigma^2(1 - 1/\sqrt{Q})^2$ is strictly positive for $Q > 1$, so noise gives no eigenvalues between $0$ and $\lambda_{\min}$. The density has a sharp peak just above this edge.
- **Special case $Q = 1$:** $\lambda_{\min} = 0$ and the density diverges as $1/\sqrt{\lambda}$. This matches Wigner's semicircle law, since the eigenvalues of $C$ are squares of the (singular) values of $M$.
- **Upper edge:** the density is zero above $\lambda_{\max}$.
- **Finite $N$:** the edges blur, with a small probability of eigenvalues just outside them. That probability goes to zero as $N$ grows.

---

## Test 1: Eigenvalues of the S&P 500 (Fig. 1)

The noise variance is lowered in three steps, removing real structure each time. The band edges below are computed from eq. 3 with $Q = 3.22$.

|Step|Assumption|$\sigma^2$|$\lambda_{\min}$|$\lambda_{\max}$|
|---|---|---|---|---|
|1|Everything is noise|$1$|$0.20$|$2.42$|
|2|Everything except the market is noise (dotted line)|$0.85$|$0.17$|$2.06$|
|3|Best fit, $\sigma^2$ adjustable (solid line)|$0.74$|$0.15$|$1.79$|

**Step 1 fails.** The largest eigenvalue $\lambda_1$ is about 25 times $\lambda_{\max}$, so it can't be noise. Its eigenvector has roughly equal components on all $N$ stocks: it is the **market**.

**Step 2: remove the market.** The eigenvalues sum to $N$, so the market's share of the variance is $\lambda_1/N \approx 0.15$, leaving

$$  
\sigma^2 = 1 - \frac{\lambda_1}{N} = 0.85  
$$

Several eigenvalues are still above the new $\lambda_{\max}$. They may also carry information, so the truly random part must be smaller still.

**Step 3: fit $\sigma^2$.** The best fit is $\sigma^2 = 0.74$:

- **94%** of the eigenvalues fit the noise curve
- the top **6%** (about 24 of 406) lie clearly above the edge, and together carry **26%** of the total variance ($1 - 0.74$)

The fit would improve with a slightly smaller effective $Q$, which could reflect volatility correlations. Other markets, such as Paris, give very similar results. The authors say finite-$N$ effects need more careful study.

### Corrections worth remembering

- **Typo in the paper:** it prints $\sigma^2 = 1 - \lambda_{\max}/N$. It must be $\lambda_1/N$. With $\lambda_{\max} = 2.42$ the result would be $0.99$, not $0.85$.
- **25 times or 30 times?** The text says $\lambda_1$ is 25 times $\lambda_{\max}$, and the Fig. 1 caption says 30 times. Both fit $\lambda_1 \approx 61$: it is 25 times the edge at $\sigma^2 = 1$ ($2.42$) and 30 times the edge at $\sigma^2 = 0.85$ ($2.06$).

---

## Test 2: Eigenvectors (Fig. 2)

If the low eigenvalues are noise, their eigenvectors should look random too. Let $v_{\alpha,i}$ be the $i$-th component of the eigenvector for $\lambda_\alpha$, normalized so that

$$  
\sum_{i=1}^{N} v_{\alpha,i}^2 = N  
$$

Then the components $u = v_{\alpha,i}$ satisfy $\overline{u^2} = 1$ (the bar means average).

**Maximum entropy.** Entropy, $H = -\int P(u)\ln P(u)\,du$, measures how unstructured a distribution is. If an eigenvector carries no information, $u$ should follow the most random distribution allowed by the one known fact, $\overline{u^2} = 1$. That is the standard normal, called the **Porter-Thomas distribution** (eq. 4):

$$  
P(u) = \frac{1}{\sqrt{2\pi}}\exp\left(-\frac{u^2}{2}\right)  
$$

(Strictly, the name usually refers to the distribution of $u^2$.)

- **Eigenvectors inside the noise band:** the five shown fit eq. 4 very well, with no adjustable parameters. No information.
- **Eigenvectors above $\lambda_{\max}$:** they don't fit.
- **Market eigenvector (inset):** the components cluster around $u = 1$ instead of spreading around $0$, because every stock has roughly the same weight.

---

## Also Tested: Volatility Correlations

The authors repeat the analysis on correlations between the stocks' **volatilities**, measured from intraday data, instead of their price changes. These matter for option trading and hedging. The results are very similar to Figs. 1 and 2.

---

## Conclusion and Limits

- Markowitz optimization on a purely historical correlation matrix is **not adequate**: its lowest eigenvalues, which define the smallest-risk portfolios, are dominated by noise.
- The method separates information from noise, with possible uses in risk management and portfolio optimization.
- **What the paper does not do:** it does not build portfolios or compare predicted with realized risk. The Markowitz point is an argument from the spectrum, not a tested result.

---

## Key Formulas

|Concept|Formula|
|---|---|
|Empirical correlation matrix|$C = \frac{1}{T} M M^T$|
|Eigenvalue density|$\rho_C(\lambda) = \frac{1}{N}\frac{dn(\lambda)}{d\lambda}$|
|Marčenko-Pastur density|$\rho_C(\lambda) = \frac{Q}{2\pi\sigma^2}\frac{\sqrt{(\lambda_{\max}-\lambda)(\lambda-\lambda_{\min})}}{\lambda}$|
|Noise band edges|$\lambda_{\min}^{\max} = \sigma^2\left(1 + \frac{1}{Q} \pm 2\sqrt{\frac{1}{Q}}\right)$|
|Ratio of data to assets|$Q = T/N$|
|Noise variance without the market|$\sigma^2 = 1 - \lambda_1/N$|
|Porter-Thomas|$P(u) = \frac{1}{\sqrt{2\pi}}e^{-u^2/2}$|

## Key Terms

- **Empirical correlation matrix** — the one calculated from observed data; true correlations plus noise
- **Null hypothesis** — here, that all assets are uncorrelated and the matrix is pure noise
- **Random matrix theory** — describes the eigenvalues and eigenvectors of matrices with random entries
- **Marčenko-Pastur law** — the eigenvalue density of a correlation matrix built from pure noise
- **Noise band** — $[\lambda_{\min}, \lambda_{\max}]$, where pure-noise eigenvalues fall
- **Market mode** — the largest eigenvalue and its eigenvector, with roughly equal weight on every stock
- **Maximum entropy distribution** — the most random distribution consistent with the known facts
- **Porter-Thomas distribution** — the expected distribution of a random eigenvector's components

## Paper Summary

A correlation matrix estimated from a limited history is heavily contaminated by noise. Random matrix theory gives the exact eigenvalue range that pure noise would produce, and for 406 S&P 500 stocks 94% of the eigenvalues fit it once $\sigma^2$ is set to $0.74$. The eigenvectors inside that range also look random, which supports the same conclusion. Only about 6% of the eigenvalues, led by the market mode, appear to carry information. Since Markowitz portfolios depend most on the smallest and noisiest eigenvalues, historical correlation matrices should not be used blindly.

---

## Appendix: Marčenko-Pastur Derivation (Outline)

Not in the paper. This is the standard argument; a rigorous proof must also justify the limits in step 3.

**1. Encode the density in one function.**

$$  
G(z) = \frac{1}{N}\operatorname{Tr}(z - C)^{-1} = \int \frac{\rho_C(\lambda)}{z - \lambda}\,d\lambda,  
\qquad  
\rho_C(\lambda) = -\frac{1}{\pi}\operatorname{Im} G(\lambda + i0^+)  
$$

**2. Isolate one asset.** Let $m$ be the first row of $M$, and $\tilde{M}, \tilde{C}$ the matrices without it. The block-inverse formula gives

$$  
\left[(z - C)^{-1}\right]_{11} = \frac{1}{z - C_{11} - \frac{1}{T^2}\, m\,\tilde{M}^T (z - \tilde{C})^{-1}\tilde{M}\, m^T}  
$$

**3. Take $N, T \to \infty$.** Since $m$ is independent of $\tilde{M}$, the random terms settle to their averages: $C_{11} \to \sigma^2$, and the last term tends to $\frac{\sigma^2}{Q}(zG - 1)$. All assets are statistically identical, so the left side becomes $G$:

$$  
G = \frac{1}{z - \sigma^2 - \frac{\sigma^2}{Q}(zG - 1)}  
$$

**4. Solve the quadratic.**

$$  
\frac{\sigma^2 z}{Q}G^2 - \left(z - \sigma^2 + \frac{\sigma^2}{Q}\right)G + 1 = 0  
$$

Its discriminant factors as $(z - \lambda_{\max})(z - \lambda_{\min})$, with the edges given in eq. 3.

**5. Read off the density.** Between the edges the square root is imaginary, and step 1 gives eq. 3.