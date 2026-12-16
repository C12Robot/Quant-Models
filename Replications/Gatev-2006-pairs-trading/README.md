# Pairs Trading: Gatev, Goetzmann & Rouwenhorst (2006)

Replication of the distance-method pairs trading strategy, plus a pre-registered extension testing whether and why the edge has decayed.

**Paper:** Gatev, Goetzmann & Rouwenhorst (2006). _Pairs Trading: Performance of a Relative Value Arbitrage Rule._ Review of Financial Studies. [SSRN 141615](https://ssrn.com/abstract=141615)

## Structure

|Folder|What it is|Status|
|---|---|---|
|[`replication/`](https://claude.ai/chat/replication/)|The paper's method only, on 50 US large caps, 2000–2026|Done: monthly aggregation and transaction costs|
|[`extension/`](https://claude.ai/chat/extension/)|Work beyond the paper: VIX regime filter, Engle-Granger with multiple-testing correction, convergence tests, era-split decay analysis|Pre-registration stage|

[`notes.md`](https://claude.ai/chat/notes.md) has condensed notes on the paper.

## Headline so far

Before costs the replication earns +1.48% annualised (t = 1.82, not significant) vs the paper's ~11%. The edge is effectively zero at 50 bp per round trip and significantly negative at the paper's 162 bp estimate (−2.43%, t = −3.05). See [`replication/README.md`](https://claude.ai/chat/replication/README.md) for the method, the limitations and the candidate explanations for the gap.

## Rule for the extension

The hypothesis, economic rationale and counter-hypothesis are written in [`extension/HYPOTHESIS.md`](https://claude.ai/chat/extension/HYPOTHESIS.md) and committed before any extension code runs.