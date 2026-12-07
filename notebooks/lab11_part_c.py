# %% [markdown]
# # Lab 11, part c: Reading Impaired Constellations
#
# Book chapter 13. The code below is generated from the book (`labs/lab11/part_c.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab11_part_c.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt

# --- A legacy "1 GHz" low-pass section, modeled as a 9th-order Chebyshev (0.5 dB ripple) ---
fp = 1.002e9                        # passband edge (end of the ripple band), Hz
order, ripple_db = 9, 0.5
eps = np.sqrt(10 ** (ripple_db / 10) - 1)
mu = np.arcsinh(1 / eps) / order
k = np.arange(1, order + 1)
theta = np.pi * (2 * k - 1) / (2 * order)
poles = 2 * np.pi * fp * (-np.sinh(mu) * np.sin(theta) + 1j * np.cosh(mu) * np.cos(theta))
gain0 = np.prod(-poles).real        # odd order: unity gain at DC

def H(f):
    s = 2j * np.pi * f
    return gain0 / np.prod([s - p for p in poles], axis=0)

# --- A 192 MHz OFDM channel (50 kHz spacing) placed across the cutoff ---
df = 50e3
f = np.arange(912e6, 1104e6, df)    # 3,840 subcarriers, 912-1104 MHz
Hf = H(f)
mag_db = 20 * np.log10(np.abs(Hf))
phi = np.unwrap(np.angle(Hf))
tau = -np.gradient(phi, f) / (2 * np.pi)

for fx in (912e6, 960e6, 990e6, 1002e6, 1020e6, 1050e6, 1100e6):
    i = np.argmin(abs(f - fx))
    print(f"{fx/1e6:6.0f} MHz: {mag_db[i]:6.1f} dB, group delay {tau[i]*1e9:5.2f} ns")
i_pk = np.argmax(tau)
print(f"peak group delay {tau[i_pk]*1e9:.2f} ns at {f[i_pk]/1e6:.0f} MHz; "
      f"variation across channel {(tau.max()-tau.min())*1e9:.2f} ns")
print(f"subcarriers more than 10 dB down: {np.mean(mag_db < -10):.1%} of the channel")

fig, ax = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
ax[0].plot(f / 1e6, mag_db); ax[0].set_ylabel("|H| (dB)"); ax[0].set_title("A 1 GHz diplex filter inside a 192 MHz OFDM channel")
ax[1].plot(f / 1e6, phi); ax[1].set_ylabel("unwrapped phase (rad)")
ax[2].plot(f / 1e6, tau * 1e9); ax[2].set_ylabel("group delay (ns)"); ax[2].set_xlabel("frequency (MHz)")
fig.tight_layout(); fig.savefig("lab11c_diplexer.png", dpi=150)
