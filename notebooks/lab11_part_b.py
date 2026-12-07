# %% [markdown]
# # Lab 11, part b: Reading Impaired Constellations
#
# Book chapter 13. The code below is generated from the book (`labs/lab11/part_b.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab11_part_b.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt

# --- 1. Synthesize what a modem would report for one 4K-FFT OFDM channel (50 kHz spacing) ---
df = 50e3                     # subcarrier spacing, Hz
nfft = 4096                   # FFT size, so the sample rate is nfft*df = 204.8 MHz
f0 = 750e6                    # frequency of subcarrier 0, Hz (illustrative)
k = np.arange(nfft)
f = f0 + k * df
active = (k >= 148) & (k < 3948)          # 3,800 active subcarriers = 190 MHz
rng = np.random.default_rng(7)

a, delay = 0.10, 586e-9                   # echo: -20 dBc, 586 ns after the main path
H = 1 + a * np.exp(-2j * np.pi * f * delay)
H *= 10 ** (-(f - f0) / 190e6 * 3 / 20)   # 3 dB of downward tilt across the band
H *= np.exp(-2j * np.pi * f * 1.2e-6)     # 1.2 us of bulk delay (cable and filters)
H[~active] = 0

rxmer = 42 - 3 * (f - f0) / 190e6 + rng.normal(0, 0.4, nfft)   # dB, mild tilt
lte = (f > 770e6) & (f < 780e6)
rxmer[lte] -= 15                                               # 10 MHz LTE ingress
rxmer[~active] = np.nan

# --- 2. Echo detection: IFFT of the channel estimate gives the impulse response ---
h = np.fft.ifft(H)
mag = np.abs(h)
fs = nfft * df
t = np.arange(nfft) / fs
i0 = np.argmax(mag)
guard = 8
search = np.arange(i0 + guard, i0 + nfft // 2)
ie = search[np.argmax(mag[search % nfft])] % nfft
dt = (ie - i0) / fs
vf = 0.87                                 # velocity factor of RG-6 coax
d = vf * 299792458 * dt / 2               # one-way distance to the reflection
rel = 20 * np.log10(mag[ie] / mag[i0])
print(f"main path at {t[i0]*1e9:.0f} ns; echo {dt*1e9:.0f} ns later at {rel:.1f} dBc")
print(f"distance to reflection: {d:.1f} m ({d/0.3048:.0f} ft); resolution {vf*299792458/fs/2:.2f} m per sample")

# --- 3. Group delay from the unwrapped phase: tau = -(1/2pi) dphi/df ---
ka = k[active]
phi = np.unwrap(np.angle(H[active]))
tau = -np.gradient(phi, f[active]) / (2 * np.pi)
ripple = tau - np.median(tau)
print(f"median group delay {np.median(tau)*1e6:.3f} us; ripple {ripple.min()*1e9:.0f} to {ripple.max()*1e9:.0f} ns, period {1/delay/1e6:.2f} MHz")

# --- 4. Plots ---
fig, ax = plt.subplots(3, 1, figsize=(7, 8))
ax[0].plot(f[active] / 1e6, rxmer[active]); ax[0].set_ylabel("RxMER (dB)")
ax[0].set_title("RxMER per subcarrier (note the LTE ingress)")
ax[1].plot(t[:400] * 1e9, 20 * np.log10(mag[:400] / mag.max() + 1e-9)); ax[1].set_ylabel("|h| (dB)")
ax[1].set_xlabel("time (ns)"); ax[1].set_title("impulse response: main path and echo")
ax[2].plot(f[active] / 1e6, tau * 1e6); ax[2].set_ylabel("group delay (us)")
ax[2].set_xlabel("frequency (MHz)"); ax[2].set_title("group delay ripple from the echo")
fig.tight_layout(); fig.savefig("lab11c_channel.png", dpi=150)
