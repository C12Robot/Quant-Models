# Pairs Trading: Gatev, Goetzmann & Rouwenhorst (2006)

Replication of the distance-method pairs trading strategy, plus a pre-registered extension testing whether and why the edge has decayed.

**Paper:** Gatev, Goetzmann & Rouwenhorst (2006). _Pairs Trading: Performance of a Relative Value Arbitrage Rule._ Review of Financial Studies. [SSRN 141615](https://ssrn.com/abstract=141615)

## Structure

| Folder         | What it is                                                                                                                            | Status                                   |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- |
| `replication/` | The paper's method only, on 50 US large caps, 2000–2026                                                                               | Core done; methodology fixes in progress |
| `extension/`   | Work beyond the paper: VIX regime filter, Engle-Granger with multiple-testing correction, convergence tests, era-split decay analysis | Pre-registration stage                   |

`notes.md` has condensed notes on the paper.

## Headline so far

The base replication earns +1.43% annualised vs the paper's ~11%, on a survivor-only universe with no transaction costs. See `replication/README.md` for the method, the limitations and the candidate explanations for the gap.

## Rule for the extension

The hypothesis, economic rationale and counter-hypothesis are written in `extension/Hypothesis.md`  