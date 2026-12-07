# %% [markdown]
# # Lab 19, part a: A Trade Study under Uncertainty
#
# Book chapter 30. The code below is generated from the book (`labs/lab19/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab19_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt

# ---- Part A: weighted-sum trade study (illustrative scores, 1-10, higher is better) ----
criteria = ["capacity headroom", "cost per home", "time to deploy", "availability", "energy per bit", "upgrade options"]
weights = np.array([0.25, 0.25, 0.15, 0.15, 0.10, 0.10])
alts = {
    "HFC with DAA (upgrade)":  [7, 8, 8, 7, 6, 7],
    "FTTH, XGS-PON (overbuild)": [9, 4, 4, 8, 9, 9],
    "5G FWA":                  [5, 9, 9, 5, 4, 5],
    "LEO satellite":           [3, 7, 9, 5, 2, 4],
}
S = np.array(list(alts.values()), dtype=float)
names = list(alts)
base = S @ weights
for n, s in zip(names, base):
    print(f"{n:28s} {s:5.2f}")

# ---- Part B: one-at-a-time weight sensitivity (renormalize the others) ----
def scores(w):
    w = np.asarray(w, float); return S @ (w / w.sum())
print("\nWeight at which the leader changes, varying one criterion:")
for i, c in enumerate(criteria):
    leader0 = np.argmax(base)
    for wi in np.linspace(0.0, 0.6, 121):
        w = weights.copy(); others = np.delete(np.arange(len(w)), i)
        w[others] = weights[others] / weights[others].sum() * (1 - wi); w[i] = wi
        lead = np.argmax(S @ w)
        if lead != leader0 and wi > weights[i]:
            print(f"  {c:18s}: above {wi:.3f}, {names[lead]} leads"); break
    else:
        print(f"  {c:18s}: leader unchanged up to 0.60 (from {weights[i]:.2f})")

# ---- Part C: Monte Carlo over weight and score uncertainty ----
rng = np.random.default_rng(19)
N = 20000
wins = np.zeros(len(names))
for _ in range(N):
    w = rng.dirichlet(weights * 40)               # weights vary around the stated values
    s = S + rng.normal(0, 1.0, S.shape)           # each score uncertain by about +/-1
    wins[np.argmax(s @ w)] += 1
print("\nProbability each alternative ranks first:")
for n, p in zip(names, wins / N):
    print(f"  {n:28s} {p:5.1%}")
plt.barh(names, wins / N); plt.xlabel("probability of ranking first")
plt.title("Trade study under uncertainty"); plt.tight_layout(); plt.savefig("lab19_trade.png", dpi=150)

# ---- Part D: availability of a service chain ----
def series(*a): return float(np.prod(a))
def parallel(*a): return 1 - float(np.prod([1 - x for x in a]))
hours = 8766
fiber, node, amps, power_ac, battery, cpe = 0.99980, 0.99995, 0.99998 ** 3, 0.99900, 0.99500, 0.99990
power = parallel(power_ac, battery)                     # utility power OR battery standby
chain = series(fiber, node, amps, power, cpe)
print(f"\npower (parallel) {power:.6f}; end-to-end {chain:.6f}; downtime {(1-chain)*hours*60:.0f} min/yr")
beta = 0.10       # beta factor: 10% of utility outages also disable the battery (flood, fire, theft)
u_ac, u_bat = 1 - power_ac, 1 - battery
power_cm = 1 - ((1 - beta) * u_ac * u_bat + beta * u_ac)
chain_cm = series(fiber, node, amps, power_cm, cpe)
print(f"with beta = 10%: power {power_cm:.6f}; end-to-end {chain_cm:.6f}; downtime {(1-chain_cm)*hours*60:.0f} min/yr")
