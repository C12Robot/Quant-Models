from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def mp_edges(Q, sigma2):
    lam_min = sigma2 * (1 + (1/Q) - 2*np.sqrt(1/Q))
    lam_max = sigma2 * (1 + (1/Q) + 2*np.sqrt(1/Q))
    return lam_min, lam_max

def mp_density(lam, Q, sigma2):
    lam_min, lam_max = mp_edges(Q, sigma2)
    return (Q / (2 * np.pi * sigma2)) * np.sqrt(np.clip((lam_max - lam) * (lam - lam_min), 0, None)) / lam


prices = pd.read_csv(DATA_DIR / "prices.csv", index_col=0, parse_dates=True)
prices = prices.loc["2021-01-01":"2025-12-31"]

returns = prices.pct_change(fill_method=None).iloc[1:]
returns = returns.dropna(axis=1)
returns = returns.drop(columns=["GOOG", "FOX", "NWS"])

T, N = returns.shape
Q = T / N
Z = (returns - returns.mean()) / returns.std(ddof=0)
C = (Z.T @ Z) / T
eigvals = np.linalg.eigvalsh(C)
lam1 = eigvals[-1]
print(T, N, Q)


width = 0.05
bins = np.arange(0, 4 + width, width)
centers = (bins[:-1] + bins[1:]) / 2
hist = np.histogram(eigvals, bins=bins)[0] / (N * width)

candidates = np.arange(0.20, 1.00, 0.01)
errors = []
for s in candidates:
    model = mp_density(centers, Q, s)
    errors.append(np.sum((model - hist)**2))
best = candidates[np.argmin(errors)]

for sigma2 in [1, 1 - lam1/N, best]:
    lam_min, lam_max = mp_edges(Q, sigma2)
    above = eigvals > lam_max
    below = eigvals < lam_min
    print(sigma2, lam_min, lam_max, lam1/lam_max, above.sum(), below.sum())
    print("share inside:", 1 - (above.sum() + below.sum()) / N)
    print("variance above edge:", eigvals[above].sum() / N, "vs 1 - sigma2:", 1 - sigma2)


plt.hist(eigvals, bins=bins, weights=np.full(N, 1 / (N * width)), alpha=0.5)
for sigma2, label in [(1 - lam1/N, "market removed"), (best, "best fit")]:
    lam_min, lam_max = mp_edges(Q, sigma2)
    grid = np.linspace(lam_min, lam_max, 500)
    plt.plot(grid, mp_density(grid, Q, sigma2), label=label)
plt.xlabel("eigenvalues")
plt.ylabel("density")
plt.legend()
plt.savefig(RESULTS_DIR / "fig1_spectrum.png", dpi=150, bbox_inches="tight")


rng = np.random.default_rng(0)
Z_shuf = rng.permuted(Z.to_numpy(), axis=0)
C_shuf = (Z_shuf.T @ Z_shuf) / T
eig_shuf = np.linalg.eigvalsh(C_shuf)

lam_min, lam_max = mp_edges(Q, 1)
print(eig_shuf.min(), eig_shuf.max(), "edges:", lam_min, lam_max)
print("share inside:", ((eig_shuf >= lam_min) & (eig_shuf <= lam_max)).mean())


values, vectors = np.linalg.eigh(C)
market = vectors[:, -1]
middle = vectors[:, N // 2]

u_market = market * np.sqrt(N)
u_market = u_market * np.sign(u_market.mean())
u_middle = middle * np.sqrt(N)

x = np.linspace(-4, 4, 400)
plt.figure()
plt.hist(u_middle, bins=40, density=True, alpha=0.5, label="middle eigenvector")
plt.hist(u_market, bins=40, density=True, alpha=0.5, label="market eigenvector")
plt.plot(x, (1 / np.sqrt(2*np.pi)) * np.exp(-x**2 / 2), label="Porter-Thomas")
plt.xlabel("u")
plt.ylabel("P(u)")
plt.legend()
plt.savefig(RESULTS_DIR / "fig2_eigenvectors.png", dpi=150, bbox_inches="tight")


U = vectors * np.sqrt(N)
fourth = (U**4).mean(axis=0)

values_shuf, vectors_shuf = np.linalg.eigh(C_shuf)
U_shuf = vectors_shuf * np.sqrt(N)
fourth_shuf = (U_shuf**4).mean(axis=0)

print("market:", fourth[-1], "middle:", fourth[N // 2])
print("real:", np.median(fourth), (np.abs(fourth - 3) < 0.45).mean())
print("shuffled:", np.median(fourth_shuf), (np.abs(fourth_shuf - 3) < 0.45).mean())

lam_min, lam_max = mp_edges(Q, best)
inside = (values >= lam_min) & (values <= lam_max)
print("inside range:", inside.sum(), np.median(fourth[inside]), (np.abs(fourth[inside] - 3) < 0.45).mean())


market_moves = Z.to_numpy() @ market
rest = Z - np.outer(market_moves, market)

Z_rest = (rest - rest.mean()) / rest.std(ddof=0)
C_rest = (Z_rest.T @ Z_rest) / T

values_rest, vectors_rest = np.linalg.eigh(C_rest)
fourth_rest = ((vectors_rest * np.sqrt(N))**4).mean(axis=0)

lam_min, lam_max = mp_edges(Q, 1)
print("random share:", (np.abs(fourth_rest - 3) < 0.45).mean())
print("above edge:", (values_rest > lam_max).sum(), "largest:", values_rest[-5:])

for k in [-1, -2]:
    weights = pd.Series(vectors_rest[:, k], index=returns.columns).sort_values()
    print(values_rest[k])
    print("one end:", list(weights.index[:12]))
    print("other end:", list(weights.index[-12:]))

plt.show()