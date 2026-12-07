# %% [markdown]
# # Lab 11, part a: Reading Impaired Constellations
#
# Book chapter 13. The code below is generated from the book (`labs/lab11/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab11_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(7)

lv = np.arange(-7, 8, 2); ideal = (lv[:, None] + 1j * lv[None, :]).ravel()
ideal /= np.sqrt(np.mean(np.abs(ideal) ** 2))
n = 6000; tx = ideal[rng.integers(0, 64, n)]

def awgn(x, mer_db):
    s = np.sqrt(10 ** (-mer_db / 10) / 2)
    return x + s * (rng.normal(size=x.size) + 1j * rng.normal(size=x.size))

impairments = {
    "A": lambda x: awgn(x, 24),
    "B": lambda x: awgn(x * np.exp(1j * rng.normal(0, 0.035, x.size)), 40),
    "C": lambda x: awgn(np.where(np.abs(x) > 1.0, x * (1.0 + 0.4 * (np.abs(x) - 1.0)) / np.abs(x), x), 38),
    "D": lambda x: awgn(x.real + 1j * (x.imag + 0.15 * x.real), 38),
    "E": lambda x: awgn(x + 0.06 * np.exp(1j * 2 * np.pi * 0.0137 * np.arange(x.size)), 40),
    "F": lambda x: awgn(x, 33),
}

def mer(rx, tx):
    return 10 * np.log10(np.mean(np.abs(tx) ** 2) / np.mean(np.abs(rx - tx) ** 2))

fig, axs = plt.subplots(2, 3, figsize=(9, 6))
for ax, (name, f) in zip(axs.ravel(), impairments.items()):
    rx = f(tx)
    ax.plot(rx.real, rx.imag, '.', ms=1); ax.set_aspect('equal')
    ax.set_title(f"Signal {name}: MER {mer(rx, tx):.1f} dB")
plt.tight_layout(); plt.show()
