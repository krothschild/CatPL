# %% [markdown]
# # Lab 15, part a: FMCW Range–Doppler Processing
#
# Book chapter 23. The code below is generated from the book (`labs/lab15/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab15_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(15)

c, fc = 3e8, 77e9; lam = c / fc
B, Tc = 1e9, 50e-6                  # chirp bandwidth and duration
S = B / Tc                          # slope (Hz/s)
fs, Ns, Nc = 20e6, 1000, 128        # ADC rate, samples per chirp, chirps per frame
t = np.arange(Ns) / fs
targets = [(20.0, 5.0, 1.0), (45.0, -12.0, 0.5), (45.5, 8.0, 0.3)]   # range (m), velocity (m/s), amplitude

beat = np.zeros((Nc, Ns), complex)
for k in range(Nc):
    for R, v, a in targets:
        Rk = R + v * k * Tc                       # range at chirp k
        fb = 2 * S * Rk / c                       # beat frequency
        phase = 4 * np.pi * Rk / lam              # carrier phase of the echo
        beat[k] += a * np.exp(1j * (2 * np.pi * fb * t + phase))
beat += 0.05 * (rng.normal(size=beat.shape) + 1j * rng.normal(size=beat.shape))

win = np.hanning(Ns)[None, :] * np.hanning(Nc)[:, None]
rd = np.fft.fftshift(np.fft.fft2(beat * win), axes=0)       # range FFT (axis 1), Doppler FFT (axis 0)
power = 20 * np.log10(np.abs(rd) + 1e-12)
rng_axis = np.arange(Ns) * fs / Ns * c / (2 * S)
vel_axis = (np.arange(Nc) - Nc // 2) / (Nc * Tc) * lam / 2

keep = rng_axis < 80
plt.imshow(power[:, keep], aspect="auto", origin="lower", cmap="viridis",
           extent=[0, rng_axis[keep][-1], vel_axis[0], vel_axis[-1]], vmin=power.max() - 50)
plt.xlabel("range (m)"); plt.ylabel("velocity (m/s)"); plt.colorbar(label="dB"); plt.show()

for _ in range(3):                                          # report the three strongest peaks
    i, j = np.unravel_index(np.argmax(np.abs(rd)), rd.shape)
    print(f"peak: range {rng_axis[j]:.2f} m, velocity {vel_axis[i]:.2f} m/s")
    rd[max(i-3,0):i+4, max(j-3,0):j+4] = 0
