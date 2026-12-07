# %% [markdown]
# # Lab 4, part a: Bit Error Rate versus SNR
#
# Book chapter 5. The code below is generated from the book (`labs/lab04/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab04_part_a.txt`.

# %%
# This part reuses the code of lab03/part_a.py; run it first.
exec(open('../labs/lab03/part_a.py', encoding='utf-8').read())

# %%
from math import erfc, sqrt, log2

def ber_theory(M, ebn0_db):
    k = log2(M); es = 10 ** (ebn0_db / 10) * k
    q = 0.5 * erfc(sqrt(3 * es / (M - 1)) / sqrt(2))
    return 4 * (1 - 1 / sqrt(M)) * q / k          # Gray-coded approximation

def ber_sim(M, ebn0_db, nbits=400000, rng=np.random.default_rng(2)):
    pts = qam_map(M); k = int(log2(M))
    nbits -= nbits % k
    bits = rng.integers(0, 2, nbits)
    tx, sym = modulate(bits, pts)
    esn0 = 10 ** (ebn0_db / 10) * k
    rx = tx + (rng.normal(size=tx.size) + 1j * rng.normal(size=tx.size)) * np.sqrt(1 / (2 * esn0))
    dec = demodulate(rx, pts)
    rbits = ((dec[:, None] >> np.arange(k)[::-1]) & 1).ravel()
    return np.mean(rbits != bits)

ebn0 = np.arange(0, 21, 2)
for M in (4, 16, 64):
    sim = [ber_sim(M, e) for e in ebn0]
    plt.semilogy(ebn0, sim, 'o', label=f"{M}-QAM simulated")
    plt.semilogy(ebn0, [ber_theory(M, e) for e in ebn0], '-', label=f"{M}-QAM theory")
plt.ylim(1e-6, 1); plt.xlabel("Eb/N0 (dB)"); plt.ylabel("BER"); plt.legend(); plt.grid(True); plt.show()
