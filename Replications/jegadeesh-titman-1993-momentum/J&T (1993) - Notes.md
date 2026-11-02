# Jegadeesh & Titman (1993) — Returns to Buying Winners and Selling Losers

**Authors:** Narasimhan Jegadeesh (UCLA), Sheridan Titman (UCLA) **Year:** 1993, Journal of Finance, Vol. 48, No. 1, pp. 65–91 **Data:** NYSE/AMEX, 1965–1989 (back-tested 1927–1964 separately) **Link:** JSTOR 2328882

> My replication, results, and any divergence from the paper live in this folder's README. Background reading also done on Jegadeesh & Titman (2011) "Momentum" — a literature review, NOT this paper. Kept separate below; do not cite 2011 findings as 1993 results.

---

## What it's about

Prior literature on price-based trading strategies split into two camps, both finding **contrarian** (reversal) profits: very short-term (1 week–1 month: Jegadeesh 1990, Lehmann 1990) and very long-term (3–5 years: De Bondt & Thaler 1985). Both were read as evidence of overreaction. But Lo & MacKinlay (1990) argued the short-term result might instead reflect delayed reaction to common factors (lead-lag), not genuine overreaction — and short-horizon strategies are transaction-intensive, so returns may partly reflect illiquidity/bid-ask noise rather than a real effect.

Meanwhile, practitioners (Levy 1967's trading rule, relative-strength mutual fund managers) used **relative strength** — buying past winners — over 3–12 month horizons, a horizon the academic contrarian literature never tested. Levy's own rule was later shown by Jensen & Bennington (1970) to suffer selection bias out-of-sample.

**This paper's target:** test relative-strength (momentum) strategies at 3–12 month horizons directly, and decompose _why_ any profit exists — systematic risk, factor timing, or firm-specific mispricing.

**Headline finding:** all 16 (later 32, with a skip-week variant) J-month/K-month strategies earn positive returns; most are statistically significant. Representative strategy (6-month formation/6-month holding) earns a **compounded excess return of 12.01%/year** (1965–89). Not explained by systematic risk or lead-lag effects — consistent with delayed reaction to firm-specific information. But the story isn't simple underreaction: about half of the first year's gain **reverses** over the following two years.

---

## I. Strategy construction (Section I)

- At the start of month t, rank all stocks in ascending order by return over the past **J** months (J ∈ {3, 6, 9, 12})
- Form 10 equal-weighted decile portfolios; bottom decile = **losers**, top decile = **winners**
- Buy winners, sell losers (zero-cost portfolio), hold for **K** months (K ∈ {3, 6, 9, 12})
- **16 J×K combinations**, run twice — once with formation and holding periods contiguous, once with a **1-week skip** in between (removes bid-ask bounce, price pressure, and short-term lagged reaction noise) → **32 strategies total**
- **Overlapping portfolios:** in month t, the strategy holds K staggered sub-portfolios (formed in months t, t−1, ..., t−K+1), closing out the one formed in month t−K. Only 1/K of total portfolio weight is revised each month; the rest carries over. Produces one return observation per month (not one per K months) and keeps capital continuously deployed.
- Both buy-and-hold and monthly-rebalanced-to-equal-weight return series were computed; buy-and-hold was slightly higher. Rebalanced returns are used throughout the paper.

---

## II. Returns of relative strength portfolios (Section II / Table I)

All 32 zero-cost portfolio returns are **positive**; all statistically significant except the 3-month/3-month (no-skip) strategy. With 32 simultaneous tests, the Bonferroni inequality bounds the probability of a t-stat as large as 4.28 (the J=12/K=3, skip-week strategy) occurring by chance at **< 0.0006**.

**Best strategy:** J=12, K=3 — **1.31%/month** (no skip), **1.49%/month** (1-week skip). Strategies with a 1-week skip consistently outperform their no-skip counterparts across the grid — confirms bid-ask/short-reversal noise depresses contiguous-period returns. **Representative strategy used for the rest of the paper:** J=6, K=6, no skip.

---

## III. Sources of relative strength profits (Section III)

Two return-generating models used to decompose _why_ profits exist.

### A. Simple one-factor model

```
r_it = μ_i + b_i·f_t + e_it
```

μᵢ = unconditional expected return of stock i, f_t = unexpected return on a factor-mimicking portfolio (E[f_t]=0), e_it = firm-specific residual, b_i = factor sensitivity.

The related **WRSS** (weighted relative-strength strategy: weight each stock by its past return minus the equally-weighted index return; correlation 0.95 with the main J/K strategy) earns **4.5% per dollar long, semiannually** (t = 2.99), and its expected profit decomposes into three terms:

```
E[(r_it − r̄_t)(r_i,t-1 − r̄_t-1)] = σ²(μ) + σ²(b)·Cov(f_t, f_t-1) + Cov̄(e_it, e_i,t-1)
```

1. **σ²(μ)** — cross-sectional dispersion in mean returns across stocks. If some stocks just have permanently higher average returns, momentum profits partly reflect that alone — **efficient-market-consistent**.
2. **σ²(b)·Cov(f_t, f_t-1)** — factor-timing. Only positive if factor returns are themselves positively serially correlated (momentum tilts toward high-beta stocks after strong factor periods) — **efficient-market-consistent** if this dominates.
3. **Cov̄(e_it, e_i,t-1)** — average serial covariance of firm-specific residuals. If this dominates, it implies **market inefficiency** — genuine firm-specific underreaction.

### B. Size and beta of extreme decile portfolios (Table II)

Tests whether momentum profits come from term 1 by checking whether traders are just picking high-risk stocks. Findings: betas of both extreme portfolios (winners, losers) exceed the full-sample average beta; losers' beta > winners' beta, giving the zero-cost portfolio a **negative beta**. Both extreme deciles hold below-average-market-cap stocks, losers smaller than winners. → **rules out term 1** (profits are not from cross-sectional dispersion in expected returns).

### C. Serial covariance of 6-month returns (Table II cont.)

For an equally-weighted portfolio of many stocks, `Cov(r̄_t, r̄_t-1) = b̄²·Cov(f_t, f_t-1)`. If term 2 (factor-timing) explained the profits, this covariance should be **positive**. Measured value: **−0.0028** — wrong sign. → **rules out term 2**. Average serial covariance of individual-stock market-model residuals: **+0.0012** — positive, consistent with term 3 (firm-specific effect) being the actual source.

### D. Lead-lag effects (Section III.D)

Alternative model allowing delayed reaction to the _same_ factor:

```
r_it = μ_i + b1_i·f_t + b2_i·f_t-1 + e_it
```

b2ᵢ > 0 → stock reacts to the factor with a lag (Lo & MacKinlay's story); b2ᵢ < 0 → stock overreacts and corrects next period.

Conditional profit under this model: `E[...] = σ²(μ) + δ·f(t-1)²`, where δ depends on the cross-sectional relationship between b1ᵢ and b2ᵢ. If lead-lag drove profits, δ > 0 and momentum profit should scale with the **squared magnitude** of the prior period's market move (regardless of direction).

Regression tested: `r_pt,6 = α + θ·r²_mt,-6 + u_it`, where r_mt,-6 is the **demeaned** 6-month value-weighted index return (demeaning isolates the "surprise" component the model requires — a raw index return carries positive drift that would contaminate the squared term, and the model's f_t is defined as zero-mean).

**Result:** θ = **−2.29** (t = −1.74), full sample 1965–89; negative in both sub-periods too (θ = −2.55, t = −1.83 first half; θ = −1.83, t = −2.52 second half — signs/magnitudes as reported). A lead-lag explanation predicts θ > 0; the negative estimate **rules out lead-lag**.

**Conclusion of Section III:** profits stem from underreaction to firm-specific information, not lead-lag or factor-timing.

---

## IV. Size and beta subsamples (Section IV / Table III)

6/6 strategy re-run within 3 size buckets (small/medium/large) and 3 beta buckets (low/medium/high) — tests whether profits are confined to a specific risk/size corner of the market. **Panel A:** abnormal returns are similar across subsamples; the largest-firm subsample earns somewhat lower abnormal return than the other two; returns increase with beta. → cross-sectional risk differences are **not** the driver; consistent with Section III's firm-specific conclusion, and profits are **not confined to any subsample**.

**Panel B (risk-adjusted, market-model regression `r_pt − r_ft = α_p + β_p(r_mt − r_ft) + e_it`):** results consistent with the negative zero-cost beta found earlier; risk-adjusted returns slightly higher than raw returns. Winners have significant positive abnormal return vs the value-weighted benchmark; losers' abnormal return is insignificant vs that benchmark but becomes significant vs an equally-weighted benchmark — zero-cost abnormal return of **1.15%/month** (t = 3.84) using the equally-weighted benchmark, slightly higher than with value-weighted.

**Transaction costs:** turnover ≈ **84.8% semiannually**. After a conservative 0.5% one-way transaction cost, risk-adjusted return is **9.29%/year** — still significant, and significant within each size subsample.

---

## V. Seasonality (Section V / Table IV–V)

Strategy **loses ~7% on average every January**, positive in every other month (non-January average: **1.66%/month**). Positive in 67% of all months, 71% ex-January. Negative January effect is stronger in small firms (consistent with earlier size-effect literature) — opposite of most other anomalies (size, book-to-market, long/short reversal), which are _stronger_ in January; momentum is the exception. Outside January: notably weak in August, strong in April (96% of Aprils positive, avg +3.33% — hypothesized link to pre-April-15 pension fund contributions), and strong in November/December (hypothesized tax-loss/window-dressing selling of losers by portfolio managers).

---

## VI. Event-time performance (Section VI / Table VII) — the reversal finding

Tracks the 6/6 zero-cost portfolio's average return in each of the 36 months following formation. Positive in every month of year 1 except month 1; **negative in every month of year 2 and the first half of year 3**; ~zero after. Cumulative return peaks at **9.5% at month 12**, declines to **~4% by month 36** — over half the first-year gain reverses.

This is the paper's key finding distinguishing genuine (temporary) mispricing from a risk-based story: if the profits reflected real differential risk, later returns should stay flat or positive, not turn negative.

---

## VII. Back-test 1927–1964 (Section VII / Table VIII)

**1927–1940:** market was highly volatile with strong mean reversion (Fama & French 1988). Returns pattern is similar in shape but far more negative: month-1 return ≈ −5%, months 2–10 insignificant, later months substantially negative, cumulative excess return **−40.81% by month 36**. Two causes: (1) loser-decile stocks were often near-bankruptcy with very high betas in this volatile era (zero-cost portfolio beta ≈ −0.5, higher still after market declines); (2) negative market autocorrelation in this period means the strategy — which tilts toward high/low beta after market moves — gets hurt badly by sharp reversals (e.g. the equally-weighted index fell 40% over 6 months then rose 43% in July 1932; the 6/6 portfolio lost 40% that single month; lost another 68% the following month on a further 66% index rise).

**1941–1964:** pattern closely matches 1965–89 (positive year 1, negative after), though the reversal is faster/more complete — back near zero by month 24 rather than 36.

---

## VIII. Earnings announcement returns (Section VIII / Table IX)

3-day return (days −2 to 0) around quarterly earnings announcements, winners minus losers, tracked over the 36 months post-formation. First ~6 months: winners beat losers by **>0.7%** around announcements (significant) — this accounts for roughly **25%** of the zero-cost portfolio's 6-month total return. Months ~8–20: reverses — losers beat winners by ~0.7% around announcements, mirroring the Section VI reversal. Consistent with Bernard & Thomas's (1989) post-earnings-announcement-drift literature.

---

## IX. Conclusion (Section IX)

6/6 strategy: **12.01%/year compounded excess return**, 1965–89. Not explained by systematic risk; not explained by lead-lag. Consistent with delayed reaction to firm-specific information — but the full pattern (positive year 1, negative years 2–3) is too complex for a pure underreaction _or_ pure overreaction story alone. Two candidate interpretations, not distinguished by this paper's evidence:

1. Momentum-strategy trading itself (buying winners, selling losers) temporarily pushes prices away from fundamentals — DeLong, Shleifer, Summers & Waldman's (1990) "positive feedback trader" framing.
2. Investors underreact to firms' _short-term_ prospects (concrete info like earnings) but overreact to _long-term_ prospects (more ambiguous info) — different information types, different bias.

---

## Key terms

- **J-month/K-month strategy** — J = ranking/formation period length, K = holding period length (both in months)
- **Relative strength / momentum** — buy past winners, sell past losers (opposite of contrarian)
- **Zero-cost portfolio** — long winners, short losers; no net capital required
- **WRSS** — weighted relative-strength strategy; continuous-weight variant used for the analytical decomposition, correlation 0.95 with the main strategy
- **Contiguous vs skip-period** — whether the holding period starts immediately after formation ends, or after a gap (1 week in this paper; later replications use 1 month)
- **Bonferroni inequality** — bound on the probability that the largest of many simultaneous t-stats is due to chance
- **Lead-lag effect** — some stocks react to a common factor with a delay relative to others
- **Post-ranking beta** — beta estimated after decile formation, used to test risk-based explanations

---

## Appendix: background from Jegadeesh & Titman (2011) "Momentum" (literature review — NOT this paper's results)

Read first, before finding the correct 1993 paper — kept as context, not as replication source.

- **International evidence:** Rouwenhorst (1998) replicates in 12 European countries with similar profits; Griffin/Ji/Martin (2003) and Chui/Titman/Wei (2010) find momentum profitable in most large markets, notably weak/absent in Japan.
- **Risk-based tests:** Fama-French 3-factor-adjusted alphas remain significantly positive — momentum is not compensation for size/value risk.
- **Industry momentum (Moskowitz & Grinblatt 1999):** value-weighted industry portfolios ranked on past industry returns — high-momentum industries outperform low-momentum ones over the next 6 months. Randomizing individual stocks within winner/loser industries (holding past returns fixed) drove momentum profit to ~zero, suggesting **industry-level** momentum, not firm-specific effects, may explain much of the profit — a competing claim to J&T's own firm-specific conclusion.
- **Grundy & Martin (2001) refinement:** with contiguous ranking/holding, industry strategy earns 0.78% vs simulated industry ~0%. With a 1-month skip, _both_ real and simulated industry returns collapse to ~zero, while individual-stock momentum _rises_ to 0.79%. Conclusion: the skip-period convention isolates genuine firm-specific momentum by removing both microstructure noise (helps individual-stock momentum) and industry-level serial correlation (kills industry momentum, which depends on being contiguous).
- **Behavioral explanations for delayed reaction:** conservatism bias (Edwards 1968) — underweighting new information; disposition effect (Grinblatt & Han 2005) — holding losers, selling winners; anchoring (George & Hwang 2004 — 52-week-high effect); representativeness heuristic (Barberis, Shleifer, Vishny) — extrapolating recent growth into the future, causing eventual overshoot and reversal; self-attribution bias (Daniel, Hirshleifer, Subrahmanyam 1998) — informed traders attribute wins to skill, losses to luck, become overconfident, push prices past fundamentals; Hong & Stein (1999) — two investor types (news-based vs. technical/momentum-based) each using partial information, generating both underreaction and delayed overreaction without invoking bias.
- **Cross-sectional determinants of momentum strength:** stronger with fewer analysts covering the stock (Hong, Lim & Stein 1998 — slower public information diffusion); stronger in growth (low book-to-market) than value stocks (Daniel & Titman 1999 — growth stocks harder to value, more overconfidence); stronger with higher information uncertainty / forecast dispersion (Zhang 2006); stronger with higher turnover (Lee & Swaminathan 2000 — attention/feedback-trading exposure); confined to low-credit-rating firms per Avramov et al. (2009), but J&T's own results plus Fama-French (2008) show momentum is broadly present across small, medium, and large stocks — not a narrow anomaly.
- **State-dependence:** Chordia & Shivakumar (2002) — momentum profitable only in economic expansions (macro variables), though Griffin/Ji/Martin (2003) find macro variables don't predict momentum internationally; instead the lagged 3-year market return does — momentum earns +0.93%/month after a rising market, insignificant −0.37%/month after a falling one (Cooper, Gutierrez & Hameed 2004) — a behavioral (sentiment-linked) rather than risk-based state variable, later implicated in the 2009 momentum crash (three years of 2008-driven losses preceded it).
- **Long-horizon reversal (1965–98):** cumulative momentum profit peaks at 12.17% at month 12, declines to −0.44% by month 60 — full reversal over 5 years, stronger in the 1965–81 subperiod (consistent with positive-feedback-trader models) than 1982–98 (profit stabilizes around +6-7% rather than reversing further).
- **SUE (standardized unexpected earnings):** `(actual − expected quarterly earnings) / SD of quarterly earnings` — a parallel, fundamentals-based momentum measure (as opposed to price-based). Same z-score logic as Sharpe ratio (observed minus benchmark, scaled by volatility) applied to a different quantity — normalizing an earnings surprise rather than a portfolio return.