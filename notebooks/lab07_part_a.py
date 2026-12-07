# %% [markdown]
# # Lab 7, part a: An OFDM Link with Pilot-Based Channel Estimation
#
# Book chapter 9. The code below is generated from the book (`labs/lab07/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab07_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(4)

N, cp, nsym = 64, 16, 200            # subcarriers, cyclic prefix (samples), OFDM symbols
pilot_spacing = 4                    # every 4th subcarrier is a pilot
pilots = np.arange(0, N, pilot_spacing)
if pilots[-1] != N - 1:
    pilots = np.r_[pilots, N - 1]    # put a pilot on the last subcarrier so interpolation covers the band
data_sc = np.setdiff1d(np.arange(N), pilots)
qpsk = np.array([1+1j, -1+1j, -1-1j, 1-1j]) / np.sqrt(2)
pilot_val = (1 + 1j) / np.sqrt(2)    # known to the receiver

X = np.zeros((nsym, N), complex)
X[:, data_sc] = qpsk[rng.integers(0, 4, (nsym, data_sc.size))]
X[:, pilots] = pilot_val

time = np.fft.ifft(X, axis=1) * np.sqrt(N)          # transmitter: IFFT per symbol
tx = np.hstack([time[:, -cp:], time]).ravel()        # prepend the cyclic prefix

def channel(x, delay, gain=0.6, snr_db=25):
    h = np.zeros(delay + 1, complex); h[0] = 1; h[delay] = gain * np.exp(1j * 0.7)
    y = np.convolve(x, h)[:x.size]
    n = (rng.normal(size=y.size) + 1j * rng.normal(size=y.size)) * np.sqrt(10 ** (-snr_db / 10) / 2)
    return y + n, h

def receive(rx):
    Y = np.fft.fft(rx.reshape(nsym, N + cp)[:, cp:], axis=1) / np.sqrt(N)
    H_p = Y[:, pilots] / pilot_val                   # channel at the pilots
    H_est = np.empty_like(Y)
    for s in range(nsym):                            # linear interpolation across frequency
        H_est[s] = (np.interp(np.arange(N), pilots, H_p[s].real)
                    + 1j * np.interp(np.arange(N), pilots, H_p[s].imag))
    return Y / H_est, H_est                          # one-tap equalizer

for delay in (2, 6, 12, 24):
    rx, h = channel(tx, delay)
    eq, H_est = receive(rx)
    err = eq[:, data_sc] - X[:, data_sc]
    mer = -10 * np.log10(np.mean(np.abs(err) ** 2))
    H_true = np.fft.fft(h, N)
    est_err = -10 * np.log10(np.mean(np.abs(H_est.mean(0) - H_true) ** 2) / np.mean(np.abs(H_true) ** 2))
    print(f"echo {delay:2d} samples: MER {mer:5.1f} dB, channel-estimate accuracy {est_err:5.1f} dB")

overhead = pilots.size / N
print(f"pilot overhead = {overhead:.1%}; cyclic-prefix overhead = {cp / (N + cp):.1%}")
plt.plot(np.abs(np.fft.fft(h, N)), label="true |H|"); plt.plot(np.abs(H_est[0]), '--', label="estimated |H|")
plt.xlabel("subcarrier"); plt.legend(); plt.show()
