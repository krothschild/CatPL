# %% [markdown]
# # Lab 16, part a: Coexistence Budgets and PON Transition Paths
#
# Book chapter 25. The code below is generated from the book (`labs/lab16/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab16_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt

def budget(source_dbmv, couplings_db, victim_dbmv, required_snr_db, bw_ratio_db=0.0):
    """Return (interference level, SNR, margin) in dB.
    source_dbmv: interferer level at its own port, per victim channel bandwidth
    couplings_db: list of (name, loss_dB) along the path from source to victim
    victim_dbmv: wanted signal level at the victim, same bandwidth
    bw_ratio_db: optional correction if the source level is quoted in another bandwidth"""
    interference = source_dbmv - bw_ratio_db - sum(loss for _, loss in couplings_db)
    snr = victim_dbmv - interference
    return interference, snr, snr - required_snr_db

cases = {
    "MoCA into own modem (same band)": (43.5, [("splitter isolation", 25)], 0.0, 33),
    "MoCA into neighbor, no POE filter": (43.5, [("drop+tap isolation", 35)], 0.0, 33),
    "MoCA into neighbor, 50 dB POE filter": (43.5, [("drop+tap isolation", 35), ("POE filter", 50)], 0.0, 33),
    "LTE handset near loose connector": (23 + 48.75, [("coupling loss", 80)], 0.0, 33, 2.2),
    "LTE handset, good connectors": (23 + 48.75, [("coupling loss", 110)], 0.0, 33, 2.2),
}
print(f"{'case':40s} {'I (dBmV)':>9s} {'SNR':>7s} {'margin':>7s}")
for name, args in cases.items():
    i, snr, m = budget(*args)
    print(f"{name:40s} {i:9.1f} {snr:7.1f} {m:7.1f}")

# Sweep: how much coupling loss (shielding plus distance) protects a 256-QAM channel?
cl = np.arange(60, 121)
snr = 0.0 - (23 + 48.75 - 2.2 - cl)
plt.plot(cl, snr)
plt.axhline(33, ls="--", color="gray")
plt.xlabel("coupling loss from handset to coax (dB)")
plt.ylabel("SNR on the cable channel (dB)")
plt.title("LTE ingress: required coupling loss")
plt.savefig("lab16_ingress.png", dpi=150)
print("Coupling loss needed for 33 dB:", 23 + 48.75 - 2.2 + 33, "dB")
