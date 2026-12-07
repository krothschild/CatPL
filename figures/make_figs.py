"""Generate all figures for the textbook, companion and updated deck."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch
from math import erfc, sqrt, log2, pi

OUT = os.path.dirname(os.path.abspath(__file__))
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2, "savefig.dpi": 220,
    "savefig.bbox": "tight", "axes.titlesize": 10, "axes.titleweight": "bold", "legend.frameon": False})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)


def const_ax(ax, title, lim=1.35):
    ax.set_aspect("equal"); ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    ax.axhline(0, color=INK2, lw=0.8); ax.axvline(0, color=INK2, lw=0.8)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title); ax.grid(False)
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(lim * 0.97, 0.05 * lim, "I", ha="right", color=INK2); ax.text(0.05 * lim, lim * 0.92, "Q", color=INK2)


def qam(M):
    m = int(sqrt(M)); lv = np.arange(-(m - 1), m, 2)
    pts = np.array([(i, q) for q in lv for i in lv], float)
    return pts / np.max(np.abs(pts))


def gray(n):
    return n ^ (n >> 1)


# ---- 1. Basic constellations
fig, axs = plt.subplots(1, 4, figsize=(9, 2.6))
for ax, (t, pts) in zip(axs, [
        ("BPSK", np.array([[-1, 0], [1, 0]])),
        ("QPSK (4-QAM)", np.array([[np.cos(a), np.sin(a)] for a in np.deg2rad([45, 135, 225, 315])])),
        ("8-PSK", np.array([[np.cos(a), np.sin(a)] for a in np.deg2rad(np.arange(0, 360, 45))])),
        ("16-QAM (rectangular)", qam(16))]):
    const_ax(ax, t)
    ax.add_patch(Circle((0, 0), 1, fill=False, ls=":", color=GRID)) if "PSK" in t else None
    ax.plot(pts[:, 0], pts[:, 1], "o", ms=7, color=C[0])
save(fig, "fig_constellations_basic")

# ---- 2. Gray-coded 16-QAM
fig, ax = plt.subplots(figsize=(4.2, 4.2))
const_ax(ax, "Gray-coded 16-QAM: neighbors differ by one bit", 1.45)
lv = [-3, -1, 1, 3]
for i, x in enumerate(lv):
    for j, y in enumerate(lv):
        bits = format(gray(i), "02b") + format(gray(j), "02b")
        ax.plot(x / 3, y / 3, "o", ms=9, color=C[0])
        ax.text(x / 3, y / 3 + 0.13, bits, ha="center", fontsize=8, color=INK)
for v in [-2 / 3, 0, 2 / 3]:
    ax.axvline(v, color=C[1], lw=0.8, ls="--"); ax.axhline(v, color=C[1], lw=0.8, ls="--")
ax.text(1.42, -1.42, "dashed lines = decision boundaries", ha="right", fontsize=7, color=INK2)
save(fig, "fig_gray16qam")

# ---- 3. 16-point constellation family
fig, axs = plt.subplots(1, 4, figsize=(9, 2.6))
const_ax(axs[0], "Rectangular 16-QAM"); p = qam(16); axs[0].plot(p[:, 0], p[:, 1], "o", color=C[0])
const_ax(axs[1], "16-PSK")
a = np.deg2rad(np.arange(0, 360, 22.5)); axs[1].plot(np.cos(a), np.sin(a), "o", color=C[0])
const_ax(axs[2], "Star (8+8) 16-QAM")
a = np.deg2rad(np.arange(0, 360, 45)); axs[2].plot(0.5 * np.cos(a), 0.5 * np.sin(a), "o", color=C[0]); axs[2].plot(np.cos(a), np.sin(a), "o", color=C[0])
const_ax(axs[3], "16-APSK (4+12, DVB-S2)")
a4 = np.deg2rad(np.arange(45, 360, 90)); a12 = np.deg2rad(np.arange(15, 360, 30))
axs[3].plot(0.37 * np.cos(a4), 0.37 * np.sin(a4), "o", color=C[0]); axs[3].plot(np.cos(a12), np.sin(a12), "o", color=C[0])
for ax in axs[1:]: ax.add_patch(Circle((0, 0), 1, fill=False, ls=":", color=GRID))
save(fig, "fig_16pt_family")

# ---- 4. Higher order QAM
fig, axs = plt.subplots(1, 4, figsize=(9, 2.6))
for ax, M in zip(axs, [64, 256, 1024, 4096]):
    const_ax(ax, f"{M}-QAM\n{int(log2(M))} bits/symbol", 1.15); p = qam(M)
    ax.plot(p[:, 0], p[:, 1], "o", ms=max(0.35, 5.5 / sqrt(M / 16)), color=C[0])
save(fig, "fig_high_order_qam")

# ---- 5. Analog and digital keying waveforms
t = np.linspace(0, 1, 2000); fc = 12; msg = np.sin(2 * pi * 2 * t)
bits = np.array([1, 0, 1, 1, 0, 0, 1, 0]); b = bits[np.minimum((t * 8).astype(int), 7)]
rows = [("Message m(t)", msg, C[1]), ("AM", (1 + 0.6 * msg) * np.cos(2 * pi * fc * t), C[0]),
        ("FM", np.cos(2 * pi * fc * t + 3 * np.sin(2 * pi * 2 * t) / 1), C[0]),
        ("Bits", b * 2 - 1, C[1]), ("ASK (OOK)", b * np.cos(2 * pi * fc * t), C[0]),
        ("FSK", np.cos(2 * pi * (8 + 8 * b) * t * 1 + 0), C[0]), ("BPSK", np.cos(2 * pi * fc * t + pi * (1 - b)), C[0])]
fig, axs = plt.subplots(len(rows), 1, figsize=(8, 6.4), sharex=True)
for ax, (n, y, c) in zip(axs, rows):
    ax.plot(t, y, color=c, lw=1.2); ax.set_ylabel(n, rotation=0, ha="right", va="center"); ax.set_yticks([]); ax.grid(False)
    ax.set_ylim(-1.8, 1.8)
axs[-1].set_xlabel("time"); axs[-1].set_xticks([])
save(fig, "fig_keying")

# ---- 6. DSB vs SSB spectrum
fig, axs = plt.subplots(1, 2, figsize=(8, 2.4), sharey=True)
f = np.linspace(-1, 1, 400)
for ax, ttl, ssb in [(axs[0], "Double-sideband AM", False), (axs[1], "Single-sideband (USB only)", True)]:
    ax.vlines(0, 0, 1, color=C[1], lw=3) if not ssb else None
    lsb = (f < -0.1) & (f > -0.8); usb = (f > 0.1) & (f < 0.8)
    if not ssb: ax.fill_between(f, 0, np.where(lsb, 0.5 * (-f - 0.1) / 0.7 + 0.15, 0), color=C[0], alpha=0.6)
    ax.fill_between(f, 0, np.where(usb, 0.5 * (f - 0.1) / 0.7 + 0.15, 0), color=C[0], alpha=0.9)
    ax.set_title(ttl); ax.set_xticks([-0.45, 0, 0.45]); ax.set_xticklabels(["LSB", "f$_c$", "USB"] if not ssb else ["", "f$_c$", "USB"])
    ax.set_yticks([]); ax.grid(False)
save(fig, "fig_ssb")

# ---- 7. Raised cosine spectra
fig, ax = plt.subplots(figsize=(6, 2.8))
f = np.linspace(0, 1.2, 800)
for k, al in enumerate([0.12, 0.18, 0.35, 0.5]):
    H = np.where(f <= (1 - al) / 2, 1, np.where(f <= (1 + al) / 2, 0.5 * (1 + np.cos(pi / al * (f - (1 - al) / 2))), 0))
    ax.plot(f, H, color=C[k], label=f"α = {al}")
ax.set_xlabel("frequency / symbol rate  (f / R$_s$)"); ax.set_ylabel("|H(f)|"); ax.legend()
ax.set_title("Raised-cosine spectra: occupied bandwidth = R$_s$(1+α)")
save(fig, "fig_raised_cosine")

# ---- 8. Shannon capacity and real systems
fig, ax = plt.subplots(figsize=(6.6, 3.8))
snr = np.linspace(-5, 50, 400); ax.plot(snr, np.log2(1 + 10 ** (snr / 10)), color=INK, lw=2, label="Shannon limit log$_2$(1+SNR)")
pts = [("QPSK", 2, 10), ("16-QAM", 4, 17), ("64-QAM", 6, 23), ("256-QAM", 8, 29), ("1024-QAM", 10, 35), ("4096-QAM", 12, 41), ("16384-QAM", 14, 47)]
for n, bps, s in pts:
    ax.plot(s, bps, "o", color=C[0], ms=7); ax.text(s + 0.8, bps - 0.6, n, fontsize=8, color=INK)
ax.set_xlabel("SNR (dB)"); ax.set_ylabel("spectral efficiency (bits/s/Hz)"); ax.legend(loc="upper left")
ax.set_title("Uncoded QAM needs ~SNR shown for BER≈10$^{-6}$ (approx.)")
save(fig, "fig_shannon")

# ---- 9. BER curves
fig, ax = plt.subplots(figsize=(6.4, 3.8))
ebn0 = np.linspace(0, 30, 300); Q = lambda x: 0.5 * np.vectorize(erfc)(x / sqrt(2))
for k, M in enumerate([4, 16, 64, 256, 1024]):
    kb = log2(M); es = 10 ** (ebn0 / 10) * kb
    ser = 4 * (1 - 1 / sqrt(M)) * Q(np.sqrt(3 * es / (M - 1)))
    ax.semilogy(ebn0, np.clip(ser / kb, 1e-12, 1), color=C[k], label=f"{M}-QAM")
ax.set_ylim(1e-9, 1); ax.set_xlabel("E$_b$/N$_0$ (dB)"); ax.set_ylabel("bit error rate (Gray, approx.)"); ax.legend()
ax.set_title("Uncoded BER in AWGN")
save(fig, "fig_ber")

# ---- 10. OFDM subcarriers
fig, ax = plt.subplots(figsize=(6.6, 2.8))
f = np.linspace(-3, 8, 2000)
for k in range(6):
    ax.plot(f, np.sinc(f - k), color=C[k % 8], lw=1.4)
    ax.plot(k, 1, "o", color=C[k % 8], ms=5)
ax.axhline(0, color=INK2, lw=0.8); ax.set_xlabel("frequency (in units of subcarrier spacing Δf = 1/T$_u$)")
ax.set_title("OFDM: each subcarrier's peak sits on every other subcarrier's null")
save(fig, "fig_ofdm")

# ---- 11. ALOHA
fig, ax = plt.subplots(figsize=(6, 3.2))
G = np.linspace(0, 3, 400)
ax.plot(G, G * np.exp(-2 * G), color=C[1], label="Pure (unslotted) ALOHA  S = G·e$^{-2G}$")
ax.plot(G, G * np.exp(-G), color=C[0], label="Slotted ALOHA  S = G·e$^{-G}$")
ax.plot(0.5, 1 / (2 * np.e), "o", color=C[1]); ax.text(0.55, 0.19, "max 1/(2e) ≈ 0.184", fontsize=8)
ax.plot(1, 1 / np.e, "o", color=C[0]); ax.text(1.05, 0.375, "max 1/e ≈ 0.368", fontsize=8)
ax.set_xlabel("offered load G (attempts per slot)"); ax.set_ylabel("throughput S"); ax.legend(loc="upper right")
save(fig, "fig_aloha")

# ---- 12. Impairments
rng = np.random.default_rng(3); ideal = qam(16)
def cloud(f, n=60):
    return np.vstack([f(p, n) for p in ideal])
imps = [
    ("Clean (high MER)", lambda p, n: p + rng.normal(0, 0.025, (n, 2))),
    ("AWGN (low MER)", lambda p, n: p + rng.normal(0, 0.09, (n, 2))),
    ("Phase noise", lambda p, n: (lambda th: np.c_[p[0] * np.cos(th) - p[1] * np.sin(th), p[0] * np.sin(th) + p[1] * np.cos(th)])(rng.normal(0, 0.06, n)) + rng.normal(0, 0.015, (n, 2))),
    ("Gain compression", lambda p, n: p * (1 if np.linalg.norm(p) < 0.8 else (0.8 + 0.55 * (np.linalg.norm(p) - 0.8)) / np.linalg.norm(p)) + rng.normal(0, 0.02, (n, 2))),
    ("Quadrature (I/Q phase)\nerror", lambda p, n: np.c_[p[0] + 0.25 * p[1], p[1]] + rng.normal(0, 0.02, (n, 2))),
    ("Coherent interferer\n(donut)", lambda p, n: p + 0.09 * np.c_[np.cos(np.linspace(0, 2 * pi, n)), np.sin(np.linspace(0, 2 * pi, n))] + rng.normal(0, 0.01, (n, 2)))]
fig, axs = plt.subplots(2, 3, figsize=(9.2, 6.4))
for ax, (n, f) in zip(axs.flat, imps):
    const_ax(ax, n, 1.4); c = cloud(f); ax.plot(c[:, 0], c[:, 1], ".", ms=1.5, color=C[0], alpha=0.6)
    ax.plot(ideal[:, 0], ideal[:, 1], "+", color=C[7], ms=6, mew=1.2)
save(fig, "fig_impairments")

# ---- 13. EVM / MER vector
fig, ax = plt.subplots(figsize=(4.2, 3.6))
ax.set_aspect("equal"); ax.set_xlim(-0.1, 1.4); ax.set_ylim(-0.1, 1.2); ax.grid(False)
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks([]); ax.set_yticks([])
ax.annotate("", (1.33, 0), (0, 0), arrowprops=dict(arrowstyle="->", color=INK2)); ax.text(1.35, -0.06, "I")
ax.annotate("", (0, 1.15), (0, 0), arrowprops=dict(arrowstyle="->", color=INK2)); ax.text(-0.07, 1.12, "Q")
ax.annotate("", (1, 0.75), (0, 0), arrowprops=dict(arrowstyle="->", color=C[0], lw=2)); ax.text(0.62, 0.32, "ideal\n(reference)", color=C[0], fontsize=8)
ax.annotate("", (1.12, 0.9), (0, 0), arrowprops=dict(arrowstyle="->", color=C[1], lw=2)); ax.text(0.55, 0.85, "measured", color=C[1], fontsize=8)
ax.annotate("", (1.12, 0.9), (1, 0.75), arrowprops=dict(arrowstyle="->", color=C[7], lw=2)); ax.text(1.13, 0.75, "error\nvector", color=C[7], fontsize=8)
ax.set_title("Error vector: measured − ideal")
save(fig, "fig_evm")

# ---- 14. HFC spectrum splits
fig, ax = plt.subplots(figsize=(8.6, 3.6))
rows = [("DOCSIS 3.0 sub-split", [(5, 42, "u"), (54, 1002, "d")]),
        ("Mid-split (85 MHz)", [(5, 85, "u"), (108, 1218, "d")]),
        ("High-split (204 MHz)", [(5, 204, "u"), (258, 1218, "d")]),
        ("DOCSIS 4.0 FDD/ESD (e.g., 396 MHz up)", [(5, 396, "u"), (492, 1794, "d")]),
        ("DOCSIS 4.0 FDX (108–684 MHz shared)", [(5, 85, "u"), (108, 684, "x"), (684, 1794, "d")]),
        ("DOCSIS 4.0 3 GHz annex (optional)", [(5, 396, "u"), (492, 1794, "d"), (1794, 3000, "e")])]
col = {"u": C[1], "d": C[0], "x": C[6], "e": C[2]}
for i, (n, segs) in enumerate(rows[::-1]):
    for a, b2, k in segs:
        ax.barh(i, b2 - a, left=a, color=col[k], height=0.6, edgecolor="white", linewidth=2)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]]); ax.set_xlabel("frequency (MHz)")
ax.set_xlim(0, 3050); ax.grid(axis="y", visible=False)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=col["u"], label="upstream"), Patch(color=col["d"], label="downstream"),
                   Patch(color=col["x"], label="full duplex (both)"), Patch(color=col["e"], label="extended DS (annex)")],
          ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.15))
save(fig, "fig_hfc_splits")

# ---- 15. Generations timeline (peak rate, log)
fig, ax = plt.subplots(figsize=(7.6, 4.4))
series = {
    "Telephone modem / DSL": [(1964, 3e-4), (1984, 2.4e-3), (1994, 2.88e-2), (1998, 5.6e-2), (1999, 8), (2006, 100), (2014, 1000), (2021, 8000)],
    "Cable (DOCSIS)": [(1997, 40), (2001, 40), (2006, 160), (2013, 10000), (2017, 10000), (2025, 16000)],
    "Cellular": [(1991, 0.01), (2001, 0.38), (2006, 14), (2009, 300), (2017, 1000), (2020, 20000)],
    "Wi-Fi": [(1997, 2), (1999, 11), (2003, 54), (2009, 600), (2013, 6930), (2019, 9600), (2024, 23000)],
    "PON": [(2004, 1250), (2008, 2500), (2016, 10000), (2026, 50000)]}
for k, (n, pts) in enumerate(series.items()):
    x, y = zip(*pts); ax.semilogy(x, y, "o-", color=C[k], label=n, ms=5)
ax.set_ylabel("headline peak downstream rate (Mbps, log)"); ax.set_xlabel("year of standard / first deployment")
ax.set_title("Five families, one curve: ~10× every 5–7 years"); ax.legend(loc="lower right")
save(fig, "fig_timeline")

# ---- 16. PON wavelength plan
fig, ax = plt.subplots(figsize=(7.6, 2.6))
bands = [("GPON up", 1290, 1330, C[1]), ("50G-PON up (opt.)", 1284, 1288, C[3]), ("XGS-PON up", 1260, 1280, C[4]),
         ("50G-PON down", 1340, 1344, C[6]), ("GPON down", 1480, 1500, C[0]), ("XGS-PON down", 1575, 1581, C[2]),
         ("RF video", 1550, 1560, C[7])]
for i, (n, a, b2, c) in enumerate(bands):
    ax.barh(i % 4, b2 - a, left=a, color=c, height=0.6); ax.text((a + b2) / 2, i % 4 + 0.38, n, ha="center", fontsize=7)
ax.set_yticks([]); ax.set_xlabel("wavelength (nm)"); ax.set_xlim(1250, 1600); ax.grid(axis="y", visible=False)
ax.set_title("Coexistence on one fiber: each PON generation gets its own wavelengths")
save(fig, "fig_pon_wavelengths")

# ---- 17. Peak spectral efficiency by system
fig, ax = plt.subplots(figsize=(7, 3.8))
sysv = [("ATSC 1.0 8-VSB", 19.39 / 6), ("J.83B 256-QAM", 38.81 / 6), ("802.11a 64-QAM", 54 / 20),
        ("LTE 64-QAM SISO", 75 / 20), ("DOCSIS 3.1 4096-QAM", 9.8), ("Wi-Fi 7 4096-QAM/stream", 2882 / 320),
        ("5G NR 256-QAM, 4 layers", 30)]
n, v = zip(*sorted(sysv, key=lambda z: z[1]))
ax.barh(range(len(v)), v, color=C[0], height=0.6, edgecolor="white")
for i, x in enumerate(v): ax.text(x + 0.3, i, f"{x:.1f}", va="center", fontsize=8)
ax.set_yticks(range(len(v))); ax.set_yticklabels(n); ax.set_xlabel("peak net bits/s/Hz (approx.)"); ax.grid(axis="y", visible=False)
ax.set_title("Spectral efficiency across generations")
save(fig, "fig_spectral_eff")

# ---- 18. Coax cross-section
fig, ax = plt.subplots(figsize=(3.4, 3.4)); ax.set_aspect("equal"); ax.axis("off")
for r, c, n in [(1.0, "#555555", "jacket"), (0.86, "#b0b0b0", "shield"), (0.78, "#f6f1e4", "dielectric"), (0.17, "#c77d2e", "center conductor")]:
    ax.add_patch(Circle((0, 0), r, color=c))
for (x, y), n in [((0.6, 0.85), "jacket"), ((0.98, 0.45), "braid / foil shield"), ((0.95, -0.15), "foam dielectric"), ((0.1, -1.15), "center conductor")]:
    ax.text(x, y, n, fontsize=8)
ax.set_xlim(-1.1, 1.9); ax.set_ylim(-1.3, 1.2)
save(fig, "fig_coax")

# ---- 19. Duplexing
fig, axs = plt.subplots(1, 3, figsize=(9, 2.4))
for ax in axs: ax.set_yticks([]); ax.set_xticks([]); ax.grid(False)
axs[0].set_title("FDD:\nseparate frequencies"); axs[0].barh(1, 1, color=C[0]); axs[0].barh(0, 1, color=C[1]); axs[0].set_xlabel("time →"); axs[0].set_ylabel("freq →")
axs[1].set_title("TDD:\nseparate time slots")
for k in range(8): axs[1].barh(0.5, 0.11, left=k * 0.125, color=C[0] if k % 4 != 3 else C[1], height=1.6)
axs[1].set_xlabel("time →")
axs[2].set_title("Full duplex:\nsame time and frequency"); axs[2].barh(0.5, 1, color=C[0], height=1.6, alpha=0.7); axs[2].barh(0.5, 1, color=C[1], height=1.6, alpha=0.5, hatch="//")
axs[2].set_xlabel("time →  (echo cancellation required)")
from matplotlib.patches import Patch
fig.legend(handles=[Patch(color=C[0], label="downstream"), Patch(color=C[1], label="upstream")], loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.12))
save(fig, "fig_duplex")

# ---- 20. Multipath + cyclic prefix
fig, ax = plt.subplots(figsize=(7.4, 2.4)); ax.set_yticks([]); ax.grid(False)
for k, (d, a) in enumerate([(0, 1), (0.08, 0.55), (0.15, 0.3)]):
    for s in range(3):
        x0 = s * 1.25 + d
        ax.add_patch(Rectangle((x0, 2 - k), 0.25, 0.7, color=C[3], alpha=a)); ax.add_patch(Rectangle((x0 + 0.25, 2 - k), 1.0, 0.7, color=C[0], alpha=a))
ax.set_xlim(-0.05, 3.9); ax.set_ylim(-0.2, 3); ax.set_yticks([2.35, 1.35, 0.35]); ax.set_yticklabels(["direct path", "echo 1", "echo 2"])
ax.set_xlabel("time  (amber = cyclic prefix; echoes shorter than the prefix cause no inter-symbol interference)")
save(fig, "fig_cyclic_prefix")

# ---- 21. Interleaver
fig, axs = plt.subplots(2, 1, figsize=(7.0, 2.8))
for ax, title, burst in [(axs[0], "Received order: burst hits 4 adjacent symbols", True), (axs[1], "After de-interleaving: errors are spread out", False)]:
    ax.set_title(title, fontsize=9); ax.set_xlim(0, 16); ax.set_ylim(0, 1); ax.axis("off")
    order = list(range(16)) if burst else [0, 4, 8, 12, 1, 5, 9, 13, 2, 6, 10, 14, 3, 7, 11, 15]
    hit = {4, 5, 6, 7}
    hit_sym = hit if burst else {order[i] for i in hit}
    for i in range(16):
        ax.add_patch(Rectangle((i + 0.05, 0.3), 0.9, 0.4, color=C[7] if i in hit_sym else C[0], alpha=0.9))
        ax.text(i + 0.5, 0.45, format(i, "X"), ha="center", color="white", fontsize=8)
save(fig, "fig_interleave")
print("done", len([f for f in os.listdir(OUT) if f.endswith('.png')]))
