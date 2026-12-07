# %% [markdown]
# # Lab 9, part a: MIMO Capacity
#
# Book chapter 11. The code below is generated from the book (`labs/lab09/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab09_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(6)

def capacity(nt, nr, snr_db, trials=2000):
    snr = 10 ** (snr_db / 10); c = []
    for _ in range(trials):
        H = (rng.normal(size=(nr, nt)) + 1j * rng.normal(size=(nr, nt))) / np.sqrt(2)
        c.append(np.log2(np.linalg.det(np.eye(nr) + snr / nt * H @ H.conj().T)).real)
    return np.mean(c)

snr = np.arange(0, 31, 5)
for n in (1, 2, 4, 8):
    plt.plot(snr, [capacity(n, n, s, 500) for s in snr], 'o-', label=f"{n}x{n}")
plt.plot(snr, np.log2(1 + 10 ** (snr / 10)), 'k--', label="SISO AWGN (Shannon)")
plt.xlabel("SNR (dB)"); plt.ylabel("capacity (bit/s/Hz)"); plt.legend(); plt.grid(True); plt.show()
