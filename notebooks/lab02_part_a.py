# %% [markdown]
# # Lab 2, part a: Line Coding and Baseline Wander
#
# Book chapter 3. The code below is generated from the book (`labs/lab02/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab02_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(1)

def ac_couple(x, alpha=0.99):
    """First-order high-pass filter: a simple model of a coupling capacitor or transformer."""
    y = np.zeros_like(x); px = py = 0.0
    for i, v in enumerate(x):
        py = alpha * (py + v - px); px = v; y[i] = py
    return y

def nrz(bits, sps=8):
    return np.repeat(2 * bits - 1, sps).astype(float)

def manchester(bits, sps=8):
    half = sps // 2
    return np.concatenate([np.r_[np.full(half, 1 - 2 * b), np.full(half, 2 * b - 1)] for b in bits]).astype(float)

def scramble(bits, taps=(7, 6)):          # x^7 + x^6 + 1 additive scrambler (illustrative)
    state = 0x7F; out = []
    for b in bits:
        fb = ((state >> (taps[0] - 1)) ^ (state >> (taps[1] - 1))) & 1
        state = ((state << 1) | fb) & 0x7F
        out.append(b ^ fb)
    return np.array(out)

bits = np.r_[rng.integers(0, 2, 40), np.ones(60, int), rng.integers(0, 2, 40)]
cases = {"NRZ": nrz(bits), "Manchester": manchester(bits), "Scrambled NRZ": nrz(scramble(bits))}
fig, axs = plt.subplots(3, 1, figsize=(8, 6), sharex=True)
for ax, (name, x) in zip(axs, cases.items()):
    y = ac_couple(x)
    ax.plot(y, lw=0.8); ax.axhline(0, color='k', lw=0.5, ls='--')
    worst = np.min(np.abs(y[np.abs(x) > 0]))
    ax.set_title(f"{name}: smallest distance from the threshold = {worst:.2f}")
plt.tight_layout(); plt.show()
