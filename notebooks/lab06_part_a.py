# %% [markdown]
# # Lab 6, part a: Timing and Carrier-Offset Recovery
#
# Book chapter 7. The code below is generated from the book (`labs/lab06/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab06_part_a.txt`.

# %%
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng(6)

# ---- Part A: CFO estimation from a repeated preamble ----
fs = 20e6; D = 64                       # sample rate and repetition distance
block = (rng.choice([-1, 1], D) + 1j * rng.choice([-1, 1], D)) / np.sqrt(2)
preamble = np.r_[block, block]
cfo_true = 37e3                         # Hz
n = np.arange(preamble.size)
rx = preamble * np.exp(2j * np.pi * cfo_true * n / fs)
rx += 0.05 * (rng.normal(size=rx.size) + 1j * rng.normal(size=rx.size))
phase = np.angle(np.sum(np.conj(rx[:D]) * rx[D:]))
cfo_est = phase / (2 * np.pi * D / fs)
print(f"true CFO {cfo_true/1e3:.1f} kHz, estimate {cfo_est/1e3:.2f} kHz, "
      f"unambiguous range ±{fs/(2*D)/1e3:.1f} kHz")

# ---- Part B: Gardner timing recovery on BPSK with raised-cosine pulses ----
sps = 8; nsym = 600; a = 0.35
t = np.arange(-6 * sps, 6 * sps + 1) / sps
h = np.sinc(t) * np.cos(np.pi * a * t) / (1 - (2 * a * t) ** 2 + 1e-9)
syms = rng.choice([-1.0, 1.0], nsym)
up = np.zeros(nsym * sps); up[::sps] = syms
x = np.convolve(up, h, mode="same") + 0.05 * rng.normal(size=nsym * sps)

def sample(x, pos):                     # linear interpolation at fractional index
    i = int(np.floor(pos)); f = pos - i
    return (1 - f) * x[i] + f * x[i + 1]

mu, gain = 3.3, 0.6                     # deliberately wrong starting phase (samples)
trace = []
for k in range(2, nsym - 8):
    cur = sample(x, k * sps + mu)
    prev = sample(x, (k - 1) * sps + mu)
    mid = sample(x, (k - 0.5) * sps + mu)
    err = (cur - prev) * mid            # Gardner error (real signal)
    mu = np.clip(mu - gain * err, -sps / 2, sps / 2)   # step against the error
    trace.append(mu)
plt.plot(trace); plt.axhline(0, ls="--", color="k")
plt.xlabel("symbol"); plt.ylabel("sampling offset (samples)"); plt.title("Gardner loop converging"); plt.show()
print(f"final sampling offset: {np.mean(trace[-100:]):.2f} samples (ideal 0)")
