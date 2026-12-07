# %% [markdown]
# # Lab 3, part a: Building and Decoding Constellations
#
# Book chapter 5. The code below is generated from the book (`labs/lab03/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab03_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt

def gray(n):
    return n ^ (n >> 1)

def qam_map(M):
    """Return an array of M complex points, indexed by bit value, Gray coded per axis."""
    m = int(np.sqrt(M)); k = int(np.log2(m))
    levels = np.arange(-(m - 1), m, 2)          # e.g. -3,-1,1,3 for 16-QAM
    pts = np.zeros(M, complex)
    for i in range(m):
        for q in range(m):
            idx = (gray(i) << k) | gray(q)       # upper bits pick I, lower bits pick Q
            pts[idx] = levels[i] + 1j * levels[q]
    return pts / np.sqrt(np.mean(np.abs(pts) ** 2))   # unit average power

def modulate(bits, pts):
    k = int(np.log2(len(pts)))
    sym = bits.reshape(-1, k) @ (1 << np.arange(k)[::-1])
    return pts[sym], sym

def demodulate(rx, pts):
    return np.argmin(np.abs(rx[:, None] - pts[None, :]), axis=1)

rng = np.random.default_rng(1)
M, snr_db, n = 16, 18, 20000
pts = qam_map(M)
bits = rng.integers(0, 2, n * int(np.log2(M)))
tx, sym = modulate(bits, pts)
noise = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.sqrt(10 ** (-snr_db / 10) / 2)
rx = tx + noise
ser = np.mean(demodulate(rx, pts) != sym)
print(f"{M}-QAM at {snr_db} dB: symbol error rate = {ser:.4f}")

plt.figure(figsize=(4, 4))
plt.plot(rx.real[:3000], rx.imag[:3000], '.', ms=1, alpha=0.5)
plt.plot(pts.real, pts.imag, 'r+', ms=10)
for i, p in enumerate(pts):
    plt.text(p.real, p.imag + 0.08, format(i, f"0{int(np.log2(M))}b"), ha='center', fontsize=7)
plt.gca().set_aspect('equal'); plt.title(f"{M}-QAM, SNR {snr_db} dB"); plt.show()
