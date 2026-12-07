"""Figures for CR-003: PNM echo analysis and a legacy diplexer inside an OFDM channel (Lab 11 Parts C1 and C2 models)."""
import os, csv, glob, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.dirname(os.path.abspath(__file__))
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.4, "savefig.dpi": 220,
                     "savefig.bbox": "tight", "axes.titlesize": 9.5, "axes.titleweight": "bold", "legend.frameon": False})
def save(fig, name): fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)

# 1. fig_pnm_echo (Lab 11 Part C1 model)
df, nfft, f0 = 50e3, 4096, 750e6
k = np.arange(nfft); f = f0 + k * df; active = (k >= 148) & (k < 3948); rng = np.random.default_rng(7)
a, delay = 0.10, 586e-9
H = (1 + a * np.exp(-2j * np.pi * f * delay)) * 10 ** (-(f - f0) / 190e6 * 3 / 20) * np.exp(-2j * np.pi * f * 1.2e-6)
H[~active] = 0
rxmer = 42 - 3 * (f - f0) / 190e6 + rng.normal(0, 0.4, nfft); rxmer[(f > 770e6) & (f < 780e6)] -= 15
h = np.fft.ifft(H); mag = np.abs(h); fs = nfft * df; t = np.arange(nfft) / fs
tau = -np.gradient(np.unwrap(np.angle(H[active])), f[active]) / (2 * np.pi)
fig, ax = plt.subplots(3, 1, figsize=(6.4, 6.4))
ax[0].plot(f[active] / 1e6, rxmer[active], color=C[0], lw=0.8); ax[0].set_ylabel("RxMER (dB)"); ax[0].set_ylim(20, 48)
ax[0].set_title("RxMER per subcarrier", loc="left"); ax[0].annotate("LTE ingress", xy=(775, 27.5), xytext=(800, 23),
                fontsize=7, arrowprops=dict(arrowstyle="->", color=INK2, lw=0.8))
ax[0].text(850, 44.5, "3 dB tilt across the channel", fontsize=7, color=INK2, ha="center")
ax[0].set_xlabel("frequency (MHz)")
lvl = 20 * np.log10(mag[:400] / mag.max() + 1e-9)
ax[1].plot(t[:400] * 1e9, lvl, color=C[1], lw=1.0); ax[1].set_ylabel("|h| (dB)"); ax[1].set_ylim(-60, 8)
ax[1].set_xlabel("time (ns)"); ax[1].set_title("Impulse response (inverse FFT of the channel estimate)", loc="left")
i0 = np.argmax(mag); ie = i0 + 120
ax[1].annotate("", xy=(t[ie] * 1e9, -8), xytext=(t[i0] * 1e9, -8), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9))
ax[1].text((t[i0] + t[ie]) / 2 * 1e9, -5, "Δt = 586 ns → 76.4 m on RG-6", ha="center", fontsize=7)
ax[1].text(t[i0] * 1e9 - 10, 1, "main path", ha="right", fontsize=7); ax[1].text(t[ie] * 1e9 + 10, -18, "echo, −20 dBc", fontsize=7)
ax[2].plot(f[active] / 1e6, tau * 1e9, color=C[6], lw=0.9); ax[2].set_ylabel("group delay (ns)")
ax[2].set_xlabel("frequency (MHz)"); ax[2].set_title("Group delay (10 MHz detail): ripple from the echo", loc="left")
ax[2].axhline(1200, color=INK2, ls=":", lw=0.8)
ax[2].text(800.1, 1268, "+53 / −65 ns about the 1,200 ns bulk delay; period 1/586 ns = 1.71 MHz", fontsize=7)
ax[2].set_ylim(1125, 1285); ax[2].set_xlim(800, 810)
fig.tight_layout(); save(fig, "fig_pnm_echo")

# 2. fig_diplexer_gd (Lab 11 Part C2 model)
fp, order, rdb = 1.002e9, 9, 0.5
eps = np.sqrt(10 ** (rdb / 10) - 1); mu = np.arcsinh(1 / eps) / order; kk = np.arange(1, order + 1)
th = np.pi * (2 * kk - 1) / (2 * order)
poles = 2 * np.pi * fp * (-np.sinh(mu) * np.sin(th) + 1j * np.cosh(mu) * np.cos(th)); g0 = np.prod(-poles).real
ff = np.arange(912e6, 1104e6, 50e3); s = 2j * np.pi * ff; Hf = g0 / np.prod([s - p for p in poles], axis=0)
mdb = 20 * np.log10(np.abs(Hf)); ph = np.unwrap(np.angle(Hf)); gd = -np.gradient(ph, ff) / (2 * np.pi)
fig, ax = plt.subplots(3, 1, figsize=(6.4, 5.8), sharex=True)
ax[0].plot(ff / 1e6, mdb, color=C[0]); ax[0].set_ylabel("|H| (dB)"); ax[0].set_title("Magnitude", loc="left")
ax[0].axhline(-10, color=C[7], ls="--", lw=0.8); ax[0].text(1095, -8.5, "−10 dB", fontsize=7, color=C[7], ha="right")
i3 = np.argmin(abs(mdb[ff > 1.002e9] + 3)) + np.sum(ff <= 1.002e9)
ax[0].plot([ff[i3] / 1e6], [mdb[i3]], "o", color=C[1], ms=4); ax[0].text(ff[i3] / 1e6 + 4, mdb[i3], "−3 dB at 1,020 MHz", fontsize=7, va="center")
ax[1].plot(ff / 1e6, ph, color=C[2]); ax[1].set_ylabel("phase (rad)"); ax[1].set_title("Unwrapped phase", loc="left")
ax[2].plot(ff / 1e6, gd * 1e9, color=C[6]); ax[2].set_ylabel("group delay (ns)"); ax[2].set_xlabel("frequency (MHz)")
ax[2].set_title("Group delay", loc="left"); ip = np.argmax(gd)
ax[2].plot([ff[ip] / 1e6], [gd[ip] * 1e9], "o", color=C[1], ms=4); ax[2].text(ff[ip] / 1e6 + 5, gd[ip] * 1e9, "peak 5.55 ns near 1,005 MHz", fontsize=7, va="center")
for a_ in ax: a_.axvline(1002, color=INK2, ls=":", lw=0.9)
ax[0].text(1000, -18, "passband edge\n1,002 MHz", fontsize=7, ha="right", color=INK2)
fig.tight_layout(); save(fig, "fig_diplexer_gd")

# 3. fig_moca_evm: not generated. The per-channel columns of the MIT-licensed EVM-probe data could not be
#    interpreted with confidence (measured versus calculated receive power, and power-control effects), so the
#    Chapter 25 paragraph is text-only, per CR-003 Section 4. See review/garcia/CHANGELOG.md for the question.
