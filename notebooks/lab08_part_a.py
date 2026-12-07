# %% [markdown]
# # Lab 8, part a: Simulating ALOHA and Capture
#
# Book chapter 10. The code below is generated from the book (`labs/lab08/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab08_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(5)

def slotted(G, slots=200000):
    arrivals = rng.poisson(G, slots)             # attempts per slot
    return np.mean(arrivals == 1)                # a slot succeeds only with exactly one attempt

def pure(G, T=200000):
    n = rng.poisson(G * T)
    t = np.sort(rng.uniform(0, T, n))            # packet start times, each 1 unit long
    gap_before = np.diff(t, prepend=-np.inf)
    gap_after = np.diff(t, append=np.inf)
    ok = (gap_before >= 1) & (gap_after >= 1)    # no overlap on either side
    return ok.sum() / T

G = np.linspace(0.05, 3, 25)
plt.plot(G, [slotted(g) for g in G], 'o', label="slotted (sim)")
plt.plot(G, G * np.exp(-G), '-', label="slotted  G e^-G")
plt.plot(G, [pure(g) for g in G], 's', label="pure (sim)")
plt.plot(G, G * np.exp(-2 * G), '-', label="pure  G e^-2G")
plt.xlabel("offered load G"); plt.ylabel("throughput S"); plt.legend(); plt.grid(True); plt.show()
