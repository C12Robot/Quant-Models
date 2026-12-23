# Simulation Log: Volume-Confirmed Reversal

One row per simulation. Plan: [`HYPOTHESIS.md`.]  All rows are TRAIN period (2019–2022); TEST is revealed once, for the final candidate. Base settings unless noted: USA · TOP3000 · Delay 1 · Industry · Decay 4 · Truncation 0.08.

|#|Date|Change from base|Expression / setting|Sharpe|Fitness|Turnover|Returns|Drawdown|Margin|Self-corr|Status|Note|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0|2026-12-23|Control: plain reversal|`rank(-ts_sum(returns, 5))`|1.22|0.80|39.08%|16.83%|11.40%|8.61 bp|–|Needs Improvement|PnL dominated by 2020 (Sharpe 2.09); 2019 negative|
|1|2026-12-23|Base|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.61|1.07|34.38%|15.25%|7.29%|8.87 bp|–|Needs Improvement (failing check: TBD)|Beats control: Sharpe +0.39, drawdown 11.4%→7.3%; strongest in 2021–22; long/short count skewed (~1,260 vs ~1,870)|
|2|2026-12-23|Price field: returns → close/vwap|`rank(-ts_mean(close/vwap - 1, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.39|0.74|34.12%|9.59%|6.04%|5.62 bp|–|Needs Improvement|Worse than base: margin 8.9→5.6 bp, fitness 1.07→0.74; better 2019 (1.66), weak 2022 (0.83). Keep `returns`.|
|3|2026-12-23|Volume baseline: adv20 → 60-day mean|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / ts_mean(volume, 60))`|1.90|1.41|32.17%|17.63%|7.47%|10.96 bp|–|Average (no longer Needs Improvement)|Best so far: Sharpe +0.29, fitness 1.07→1.41, margin 8.9→11.0 bp vs base. `adv60` unavailable on BRAIN; used `ts_mean(volume, 60)`. 2019 still weak (0.23). Candidate for combinations.|
|4|2026-12-23|Neutralization: Market|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.42|1.06|33.32%|18.65%|10.73%|11.20 bp|–|Needs Improvement|Higher returns and margin, but Sharpe 1.61→1.42 and drawdown 7.3%→10.7%: industry moves add risk. Better 2019 (0.75). Industry stays.|
|5|2026-12-23|Neutralization: Subindustry|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.65|1.03|35.26%|13.75%|5.93%|7.80 bp|–|Needs Improvement|Alpha ID A1r2j1JY (the earlier accidental Subindustry run). Slightly higher Sharpe and lowest drawdown, but lower returns, margin and fitness than Industry. Industry stays as base.|
|6|2026-12-23|Decay: 4 → 0|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.65|0.92|51.92%|16.15%|8.19%|6.22 bp|–|Needs Improvement|As predicted: turnover 34%→52%, margin 8.9→6.2 bp, fitness 1.07→0.92. Raw signal slightly fresher (Sharpe +0.04) but costs more to trade. Decay 4 better.|
|7|2026-12-23|Decay: 4 → 10|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / adv20)`|1.28|0.87|24.23%|11.25%|7.78%|9.29 bp|–|Needs Improvement|Turnover 34%→24% and margin up, but Sharpe 1.61→1.28: the signal fades within days, so heavy smoothing trades stale positions. 2019 negative. Decay 4 better.|
|8|2026-12-23|Operator: rank → zscore on volume term|`rank(-ts_sum(returns, 5)) * zscore(ts_mean(volume, 5) / adv20)`|0.34|0.09|35.92%|2.66%|20.02%|1.48 bp|–|Needs Improvement|Collapses: 2020 Sharpe −1.76, drawdown 20%. zscore is negative for below-average volume, which flips reversal into momentum on quiet stocks, and extreme spikes dominate the weights. Keep `rank`.|
|9|2026-12-23|Lookback: 5 → 3|`rank(-ts_sum(returns, 3)) * rank(ts_mean(volume, 3) / adv20)`|1.72|1.05|44.23%|16.49%|6.74%|7.45 bp|–|Average|Higher Sharpe (1.61→1.72), better 2019 (0.54) and lower drawdown, but turnover 34%→44% leaves fitness flat (1.07→1.05). Fresher signal, paid for in trading. Possible combination candidate.|
|10|2026-12-23|Lookback: 5 → 10|`rank(-ts_sum(returns, 10)) * rank(ts_mean(volume, 10) / adv20)`|0.89|0.51|24.84%|8.03%|8.86%|6.46 bp|–|Needs Improvement|As predicted: turnover falls (34%→25%) but Sharpe collapses (1.61→0.89); 2019 negative. Consistent with decay 10: the edge lives at 3–5 days. Lookback 5 or 3.|
|11|2026-12-23|Operator: rank → ts_rank(·, 20) on reversal term|`ts_rank(-ts_sum(returns, 5), 20) * rank(ts_mean(volume, 5) / adv20)`|1.65|0.92|37.69%|11.63%|5.82%|6.17 bp|–|Needs Improvement|Similar Sharpe and lower drawdown, but returns and margin fall (8.9→6.2 bp), so fitness 1.07→0.92. Strong 2022 (2.44), weak 2019. Cross-sectional rank stays.|
|C1|2026-12-23|Combination: 60-day baseline + lookback 3 (Industry)|`rank(-ts_sum(returns, 3)) * rank(ts_mean(volume, 3) / ts_mean(volume, 60))`|2.00|1.34|41.89%|18.76%|6.28%|8.96 bp|–|Average|Highest Sharpe (tied) and best 2019 of the combinations (0.43), but turnover 42% pulls fitness below sim 3|
|C2|2026-12-23|Combination: 60-day baseline + Subindustry|`rank(-ts_sum(returns, 5)) * rank(ts_mean(volume, 5) / ts_mean(volume, 60))`|1.98|1.37|32.99%|15.86%|6.16%|9.61 bp|–|Average|Close to sim 3; slightly lower drawdown, slightly lower returns and fitness|
|C3|2026-12-23|Combination: 60-day baseline + lookback 3 + Subindustry|`rank(-ts_sum(returns, 3)) * rank(ts_mean(volume, 3) / ts_mean(volume, 60))`|2.00|1.24|42.63%|16.32%|5.19%|7.66 bp|–|Average|Lowest drawdown overall, but lowest fitness of the combinations: turnover plus lower returns|

## Yearly breakdown (TRAIN)

|#|2019 Sharpe|2020 Sharpe|2021 Sharpe|2022 Sharpe|
|---|---|---|---|---|
|0|−0.16|2.09|0.79|1.59|
|1|0.29|1.52|1.95|2.13|
|2|1.66|1.42|2.36|0.83|
|3|0.23|1.90|2.33|2.50|
|4|0.75|1.36|1.52|1.87|
|5|0.20|1.54|2.27|2.01|
|6|0.32|1.72|1.86|2.16|
|7|−0.07|1.10|1.95|1.57|
|8|−0.67|−1.76|0.78|1.77|
|9|0.54|1.80|2.10|2.05|
|10|−0.44|0.72|1.63|1.04|
|11|0.17|1.44|1.99|2.44|
|C1|0.43|2.04|2.52|2.45|
|C2|0.22|2.06|2.61|2.37|
|C3|0.21|2.12|2.71|2.31|

## Planned angles: summary

|Angle|Best variation|vs base (Sharpe / fitness)|Into combinations?|
|---|---|---|---|
|Price field|`returns` (base)|close/vwap worse (1.39 / 0.74)|No|
|Volume baseline|60-day mean (sim 3)|**1.90 / 1.41**|**Yes**|
|Neutralization|Industry (base)|Subindustry close (1.65 / 1.03), lowest drawdown|Yes|
|Decay|4 (base)|0 and 10 both worse|No|
|Volume operator|`rank` (base)|zscore collapses (0.34 / 0.09)|No|
|Lookback|3 (sim 9)|1.72 / 1.05, higher turnover|Yes|
|Reversal operator|`rank` (base)|ts_rank worse (1.65 / 0.92)|No|

## Combinations: summary

|#|Sharpe|Fitness|Turnover|Returns|Drawdown|Margin|
|---|---|---|---|---|---|---|
|3 (60-day baseline only)|1.90|**1.41**|**32.17%**|17.63%|7.47%|**10.96 bp**|
|C1|**2.00**|1.34|41.89%|**18.76%**|6.28%|8.96 bp|
|C2|1.98|1.37|32.99%|15.86%|6.16%|9.61 bp|
|C3|**2.00**|1.24|42.63%|16.32%|**5.19%**|7.66 bp|

No combination beats sim 3 on fitness. Adding lookback 3 raises Sharpe but costs turnover; adding Subindustry lowers drawdown but costs returns.

## Final candidate: TEST reveal (viewed once)

|Period|Sharpe|Fitness|Turnover|Returns|Drawdown|Margin|
|---|---|---|---|---|---|---|
|TRAIN (2019–22)|1.90|1.41|32.17%|17.63%|7.47%|10.96 bp|
|TEST (2023)|1.29|0.63|31.84%|7.71%|6.85%|4.84 bp|
|Full IS (2019–23)|1.79|1.25|32.11%|15.62%|7.47%|9.73 bp|

BRAIN checks: 8/8 pass. Submitted 2026-12-23. See [`RESULT.md`].