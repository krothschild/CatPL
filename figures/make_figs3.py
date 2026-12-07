"""Figures added in the systems-engineering revision (14 figures)."""
import os, math, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon, Arc, Rectangle

OUT = os.path.dirname(os.path.abspath(__file__))
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.8, "savefig.dpi": 220,
                     "savefig.bbox": "tight", "axes.titlesize": 9.5, "axes.titleweight": "bold", "legend.frameon": False})


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)


def canvas(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off")
    ax.set_aspect("auto"); return fig, ax


def box(ax, x, y, w, h, text, fc="#eef4fc", ec=C[0], fs=7.2, bold=False, tc=INK):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                fc=fc, ec=ec, lw=1.0))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal",
            linespacing=1.1)


def arrow(ax, x0, y0, x1, y1, color=INK2, lw=1.0, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=8, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0))


# 1. End-to-end PHY chain ------------------------------------------------------------
fig, ax = canvas(6.6, 3.5, (0, 13.6), (0, 6.8))
tx = [("Source\nbits", ""), ("Scramble,\nline code", "Ch 3"), ("FEC encode,\ninterleave", "Ch 6"),
      ("Map to\nconstellation", "Ch 4–5"), ("IFFT + CP\n(OFDM)", "Ch 9"), ("Pulse shape,\nDAC, PA", "Ch 2, 4, 7")]
rx = [("Bits out", ""), ("FEC decode,\ndeinterleave", "Ch 6"), ("Demap\n(slicer)", "Ch 5"),
      ("FFT,\nequalize", "Ch 9"), ("Sync: timing,\nCFO, phase", "Ch 7–8"), ("LNA, mix,\nAGC, ADC", "Ch 2, 7")]
xs = [0.95 + 1.98 * i for i in range(6)]
ax.text(0.1, 6.35, "Transmitter", fontsize=8, fontweight="bold", color=C[0])
ax.text(0.1, 0.15, "Receiver", fontsize=8, fontweight="bold", color=C[2])
for i, (t, ch) in enumerate(tx):
    box(ax, xs[i], 5.3, 1.8, 0.95, t, fs=6.3)
    if ch: ax.text(xs[i], 4.5, ch, ha="center", fontsize=6.3, color=INK2)
    if i: arrow(ax, xs[i - 1] + 0.9, 5.3, xs[i] - 0.9, 5.3)
for i, (t, ch) in enumerate(rx):
    box(ax, xs[i], 1.3, 1.8, 0.95, t, fc="#eaf8f3", ec=C[2], fs=6.3)
    if ch: ax.text(xs[i], 0.5, ch, ha="center", fontsize=6.3, color=INK2)
    if i: arrow(ax, xs[i] - 0.9, 1.3, xs[i - 1] + 0.9, 1.3)
box(ax, 12.85, 3.3, 1.4, 2.6, "Channel\n\nloss, noise,\nmultipath,\ninterference,\ndistortion\n\nCh 2, 10, 11",
    fc="#fff4e6", ec=C[1], fs=6.6)
arrow(ax, xs[5] + 0.9, 5.3, 12.85, 4.62); arrow(ax, 12.85, 1.98, xs[5] + 0.9, 1.3)
marks = [(xs[5] + 1.12, 1.3, "CNR", C[1]), (xs[3] - 0.99, 1.3, "MER / EVM", C[6]),
         (xs[2] - 0.99, 1.3, "pre-FEC\nBER", C[7]), (xs[1] - 0.99, 1.3, "post-FEC\nBER", C[5])]
for x, y, lab, col in marks:
    ax.plot([x], [y], marker="D", ms=7, color=col, mec="white", mew=1, zorder=5)
    ax.plot([x, x], [y + 0.12, 2.55], color=col, lw=0.9, ls=":")
    ax.text(x, 2.65, lab, ha="center", va="bottom", fontsize=6.8, color=col, fontweight="bold")
save(fig, "fig_phy_chain")

# 2. Cliff effect ----------------------------------------------------------------
from math import erfc
def q(x): return 0.5 * erfc(x / math.sqrt(2))
snr = np.linspace(0, 32, 400)
def ber16(s_db):
    es = 10 ** (s_db / 10); return 3 / 4 * 2 * (1 - 1 / 4) * np.array([q(math.sqrt(3 * e / 15)) for e in es]) / 1
b_unc = np.clip(ber16(snr), 1e-15, 0.5)
ok_unc = (1 - b_unc) ** 8000
gain = 7.0
ok_cod = 1 / (1 + np.exp(-(snr - (20.6 - gain)) * 4.0))
analog = np.clip((snr - 4) / 26, 0, 1) ** 0.8
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot(snr, 100 * analog, color=INK2, ls="--", label="analog (picture quality)")
ax.plot(snr, 100 * ok_unc, color=C[1], label="uncoded 16-QAM (frames delivered)")
ax.plot(snr, 100 * ok_cod, color=C[0], label="FEC-coded 16-QAM (frames delivered)")
x_unc = snr[np.argmin(abs(ok_unc - 0.5))]; x_cod = snr[np.argmin(abs(ok_cod - 0.5))]
ax.annotate("", xy=(x_cod, 50), xytext=(x_unc, 50), arrowprops=dict(arrowstyle="<->", color=C[6], lw=1.2))
ax.text((x_unc + x_cod) / 2, 36, f"coding gain\n≈ {x_unc - x_cod:.0f} dB", ha="center", fontsize=7.5, color=C[6], bbox=dict(fc="white", ec="none", pad=1))
op = 24.0
ax.axvline(op, color=C[5], lw=1, ls=":"); ax.text(op + 0.3, 30, "operating\npoint", fontsize=7.5, color=C[5])
ax.annotate("", xy=(x_cod, 10), xytext=(op, 10), arrowprops=dict(arrowstyle="<->", color=C[5], lw=1.2))
ax.text((x_cod + op) / 2, 13, f"operating margin ≈ {op - x_cod:.0f} dB", ha="center", fontsize=7.5, color=C[5])
ax.set_xlabel("SNR (dB)"); ax.set_ylabel("quality or delivery (%)"); ax.set_ylim(0, 105); ax.set_xlim(0, 32)
ax.legend(loc="upper left", fontsize=7)
ax.set_title("Digital links fail over a few decibels; FEC moves the cliff left")
save(fig, "fig_cliff")

# 3. Receiver architectures ------------------------------------------------------
fig, ax = canvas(6.6, 3.9, (0, 13.4), (0, 8.1))
def chain(y, items, title, col):
    ax.text(0.05, y + 0.85, title, fontsize=8, fontweight="bold", color=col)
    xs_ = np.linspace(0.75, 12.65, len(items))
    w = min(1.5, (xs_[1] - xs_[0]) * 0.9)
    for i, (t, hl) in enumerate(items):
        fc = "#fff4e6" if hl else "#eef4fc"; ec = C[1] if hl else C[0]
        box(ax, xs_[i], y, w, 0.95, t, fc=fc, ec=ec, fs=5.9)
        if i: arrow(ax, xs_[i - 1] + w / 2, y, xs_[i] - w / 2, y)
    return xs_
chain(6.7, [("Antenna,\nfilter", 0), ("LNA", 0), ("Image\nfilter", 0), ("Mixer 1\n(LO 1)", 1),
            ("IF filter\n+ gain", 0), ("AGC", 0), ("Mixer 2 /\nI-Q (LO 2)", 1), ("ADC", 1), ("DSP", 0)],
      "Superheterodyne: fixed IF, image filter, excellent selectivity", C[0])
chain(4.0, [("Antenna,\nfilter", 0), ("LNA", 0), ("I/Q mixer\n(LO at f_c)", 1), ("Baseband\nfilters", 0),
            ("AGC", 0), ("ADC ×2\n(I and Q)", 1), ("DSP: DC,\nI/Q fix", 0)],
      "Zero-IF: one chip; DC offset, 1/f noise, I/Q imbalance", C[0])
chain(1.3, [("Antenna,\nfilter", 0), ("LNA", 0), ("Zone\nfilter", 0), ("Gain /\nAGC", 0),
            ("RF ADC\nGS/s", 1), ("NCO mix,\nI/Q", 0), ("Decimate", 0), ("DSP", 0)],
      "Direct RF sampling: ENOB, SFDR and clock jitter set performance", C[0])
ax.text(13.3, 0.1, "orange = LO, mixer or ADC: where LO leakage, images\nand I/Q imbalance enter", ha="right",
        fontsize=6.5, color=C[1])
save(fig, "fig_rx_arch")

# 4. Timing hierarchy ------------------------------------------------------------
fig, ax = canvas(6.6, 3.9, (0, 13.6), (0, 7.8))
box(ax, 3.2, 7.2, 3.2, 0.8, "GNSS (GPS, Galileo …)", fc="#fff4e6", ec=C[1])
box(ax, 10.2, 7.2, 2.8, 0.8, "Cesium / ePRTC", fc="#fff4e6", ec=C[1])
box(ax, 6.8, 5.75, 4.4, 0.9, "PRTC / grandmaster (T-GM)\n±100 ns to UTC (G.8272)", fc="#f1ecfc", ec=C[6], bold=True, fs=6.8)
arrow(ax, 3.2, 6.8, 5.8, 6.2); arrow(ax, 10.2, 6.8, 7.8, 6.2)
for x in (3.4, 10.2):
    box(ax, x, 4.2, 3.4, 0.9, "Boundary clock (T-BC)\nSyncE + PTP, G.8275.1", fs=6.6)
    arrow(ax, 6.8, 5.3, x, 4.65)
leaves = [(1.1, "OLT\n(PON)"), (3.4, "Router /\naggregation"), (5.7, "CCAP core\n→ RPD"), (8.0, "gNB / DU\n(5G TDD)"),
          (10.3, "Small cell\nvia DTP"), (12.6, "Substation\nclock")]
for i, (x, t) in enumerate(leaves):
    parent = 3.4 if x < 6.8 else 10.2
    box(ax, x, 2.45, 1.9, 0.9, t, fc="#eaf8f3", ec=C[2], fs=6.4)
    arrow(ax, parent, 3.75, x, 2.9)
    ax.text(x, 1.45, "holdover:\nOCXO" if i not in (2,) else "holdover:\nRb / OCXO", ha="center", fontsize=6.2, color=INK2)
ax.text(6.8, 0.35, "Time error enters wherever forward and reverse paths differ: unequal fiber lengths, "
        "different wavelengths,\nunequal queuing. Each nanosecond of asymmetry appears as half a nanosecond "
        "of time error.", ha="center", fontsize=6.6, color=C[7])
ax.text(0.2, 5.75, "frequency (SyncE)\n+ phase/time (PTP)", fontsize=6.4, color=INK2)
save(fig, "fig_timing_tree")

# 5. Resource grids --------------------------------------------------------------
fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.9))
rng = np.random.default_rng(5)
def grid_ax(a, title, xl, yl):
    a.set_title(title, fontsize=8); a.set_xlabel(xl, fontsize=7); a.set_ylabel(yl, fontsize=7)
    a.set_xticks([]); a.set_yticks([]); a.grid(False)
    for s in a.spines.values(): s.set_visible(True); s.set_color(INK2)
# NR: 14 symbols x 48 subcarriers (4 PRBs)
img = np.ones((48, 14, 3))
cols = [C[0], C[2], C[3], C[4]]
alloc = [(0, 12, 2, 14, 0), (12, 24, 2, 14, 1), (24, 36, 2, 8, 2), (24, 36, 8, 14, 3), (36, 48, 2, 14, 1)]
for f0, f1, t0, t1, c in alloc:
    img[f0:f1, t0:t1] = matplotlib.colors.to_rgb(cols[c])
img[:, 0:2] = matplotlib.colors.to_rgb("#c9c9c9")
axs[0].imshow(img, aspect="auto", origin="lower", extent=(0, 14, 0, 48))
for f in range(0, 48, 2): axs[0].plot(3.5, f + 0.5, ".", color=INK, ms=2.2)
for f in range(1, 48, 2): axs[0].plot(11.5, f + 0.5, ".", color=INK, ms=2.2)
for k in range(1, 4): axs[0].axhline(12 * k, color="white", lw=1.2)
grid_ax(axs[0], "5G NR: PRBs (12 sub-\ncarriers × 1 slot)", "slot (gray: control)", "subcarriers")
# Wi-Fi: RUs across 80 MHz with a punctured 20 MHz
img = np.ones((40, 10, 3))
ru = [(0, 4, 0), (4, 6, 1), (6, 10, 2), (20, 30, 3), (30, 34, 0), (34, 40, 2)]
for f0, f1, c in ru: img[f0:f1, 1:] = matplotlib.colors.to_rgb(cols[c])
img[10:20, 1:] = matplotlib.colors.to_rgb("#fde3e3")
img[:, 0] = matplotlib.colors.to_rgb("#c9c9c9")
axs[1].imshow(img, aspect="auto", origin="lower", extent=(0, 10, 0, 40))
axs[1].text(5.5, 15, "punctured\n20 MHz\n(occupied)", ha="center", va="center", fontsize=6.3, color=C[7])
for f in range(0, 40, 3): axs[1].plot([3, 7], [f + 0.5] * 2, ".", color=INK, ms=2.2)
grid_ax(axs[1], "Wi-Fi 6 (802.11ax) and Wi-Fi 7\n(802.11be): resource units", "symbols (gray: preamble)", "80 MHz channel")
# DOCSIS: minislots with exclusion band
img = np.ones((40, 12, 3))
for i, f0 in enumerate(range(0, 40, 8)):
    for j, t0 in enumerate(range(0, 12, 6)):
        img[f0:f0 + 8, t0:t0 + 6] = matplotlib.colors.to_rgb(cols[(i + 2 * j) % 4])
img[17:22, :] = 1.0
axs[2].imshow(img, aspect="auto", origin="lower", extent=(0, 12, 0, 40))
axs[2].axhspan(17, 22, color="white"); axs[2].text(6, 19.5, "excluded\n(LTE ingress)", ha="center", va="center",
                                                     fontsize=6.3, color=C[7])
for f in range(0, 40, 4):
    if not 17 <= f < 22: axs[2].plot([1.5, 7.5], [f + 0.5] * 2, ".", color=INK, ms=2.2)
for k in (8, 16, 24, 32): axs[2].axhline(k, color="white", lw=1.2)
axs[2].axvline(6, color="white", lw=1.2)
grid_ax(axs[2], "DOCSIS 3.1 / 4.0 upstream:\nminislots", "symbols (two frames)", "subcarriers")
fig.tight_layout(w_pad=0.8)
save(fig, "fig_resource_grids")

# 6. MIMO modes ------------------------------------------------------------------
fig = plt.figure(figsize=(6.4, 2.6))
a1 = fig.add_axes([0.0, 0.08, 0.31, 0.8]); a2 = fig.add_axes([0.34, 0.08, 0.31, 0.8])
a3 = fig.add_axes([0.70, 0.04, 0.29, 0.86], projection="polar")
for a in (a1, a2):
    a.set_xlim(0, 10); a.set_ylim(0, 10); a.axis("off")
def ant(a, x, y, col):
    a.plot([x, x], [y - 0.8, y], color=col, lw=1.5); a.plot([x - 0.4, x, x + 0.4], [y + 0.5, y, y + 0.5], color=col, lw=1.5)
# (a) diversity
ant(a1, 1, 5, C[0])
for y in (8, 2): ant(a1, 7.2, y, C[2])
for y, col in ((8, C[1]), (2, C[3])):
    a1.plot([1.2, 3.8, 7.0], [5.3, y + (1 if y > 5 else -1), y + 0.3], color=col, lw=1)
t = np.linspace(0, 1, 100)
a1.plot(7.8 + 1.8 * t, 7.2 + 0.9 * np.abs(np.sin(9 * t)), color=C[1], lw=1)
a1.plot(7.8 + 1.8 * t, 1.2 + 0.9 * np.abs(np.sin(9 * t + 1.3)), color=C[3], lw=1)
a1.text(8.6, 4.8, "combine\n(MRC)", ha="center", fontsize=7, color=C[2])
a1.text(5, 9.6, "(a) Diversity", ha="center", fontsize=8, fontweight="bold")
a1.text(5, -0.2, "one stream, independent fades", ha="center", fontsize=6.8, color=INK2)
# (b) spatial multiplexing
for y in (7, 3): ant(a2, 1, y, C[0]); ant(a2, 9, y, C[2])
for (x, y) in ((4, 9), (6, 1), (5, 5.3)):
    a2.add_patch(Rectangle((x - 0.35, y - 0.35), 0.7, 0.7, color="#c9c9c9"))
for y0, col in ((7, C[1]), (3, C[6])):
    for (x, y) in ((4, 9), (6, 1), (5, 5.3)):
        for y1 in (7, 3):
            a2.plot([1.2, x, 8.8], [y0 + 0.2, y, y1 + 0.2], color=col, lw=0.6, alpha=0.7)
a2.text(1, 8.6, "s₁", fontsize=8, color=C[1]); a2.text(1, 1.3, "s₂", fontsize=8, color=C[6])
a2.text(5, 9.9, "(b) Spatial multiplexing", ha="center", fontsize=8, fontweight="bold")
a2.text(5, -0.2, "parallel streams via scatterers", ha="center", fontsize=6.8, color=INK2)
# (c) beamforming: 8-element ULA array factor steered to 25 deg
th = np.linspace(-np.pi / 2, np.pi / 2, 721); N = 8; steer = np.radians(25)
psi = np.pi * (np.sin(th) - np.sin(steer))
af = np.abs(np.sin(N * psi / 2) / (N * np.sin(psi / 2) + 1e-12)); af[np.isnan(af)] = 1
a3.plot(th, 20 * np.log10(af + 1e-3) + 30, color=C[0], lw=1.4)
a3.set_thetamin(-90); a3.set_thetamax(90); a3.set_theta_zero_location("N"); a3.set_theta_direction(-1)
a3.set_ylim(0, 31); a3.set_yticks([10, 20, 30]); a3.set_yticklabels(["−20", "−10", "0 dB"], fontsize=6)
a3.tick_params(axis="x", labelsize=6)
a3.set_title("(c) Beamforming: 8 elements\nsteered to 25°", fontsize=8, fontweight="bold", pad=-2)
save(fig, "fig_mimo_modes")

# 7. Analog HFC vs DAA -----------------------------------------------------------
fig, ax = canvas(6.6, 3.2, (0, 13.2), (0, 6.4))
ax.text(0.05, 5.85, "Legacy analog HFC", fontsize=8, fontweight="bold", color=C[1])
row = [("Headend\nCMTS", 1.0), ("Analog\nlaser", 2.9), ("Node\n(O/E)", 6.3), ("Amp", 8.0), ("Amp", 9.4),
       ("Amp", 10.8), ("Homes", 12.3)]
for i, (t, x) in enumerate(row):
    box(ax, x, 4.8, 1.25 if i in (0, 1, 2, 6) else 0.9, 0.85, t, fc="#fff4e6", ec=C[1], fs=6.8)
ax.plot([3.55, 5.65], [4.8, 4.8], color=C[1], lw=2.2); ax.text(4.6, 5.05, "analog fiber (AM)", ha="center",
                                                               fontsize=6.6, color=C[1])
for a, b in ((6.95, 7.55), (8.45, 8.95), (9.85, 10.35), (11.25, 11.65)): ax.plot([a, b], [4.8, 4.8], color=INK2, lw=1.4)
ax.text(9.6, 3.95, "coax cascade N+3 … N+6: noise and distortion accumulate", ha="center", fontsize=6.6, color=INK2)
ax.text(4.6, 4.2, "laser noise caps\nend-of-line MER", ha="center", va="top", fontsize=6.6, color=C[7])
ax.text(0.05, 2.75, "Distributed access architecture (DAA)", fontsize=8, fontweight="bold", color=C[2])
row = [("vCMTS /\nCCAP core\n(servers)", 1.0), ("Ethernet\nswitch", 2.9), ("Node:\nRemote\nPHY", 6.3),
       ("Smart amp\n(or none)", 8.5), ("Homes", 12.3)]
for i, (t, x) in enumerate(row):
    box(ax, x, 1.55, 1.45 if i != 3 else 1.55, 1.15, t, fc="#eaf8f3", ec=C[2], fs=6.4)
ax.plot([3.6, 5.6], [1.55, 1.55], color=C[2], lw=2.2)
ax.text(4.6, 1.8, "digital 10G / 25G\nEthernet + PTP", ha="center", fontsize=6.4, color=C[2], va="bottom")
ax.plot([7.0, 7.75], [1.55, 1.55], color=INK2, lw=1.4); ax.plot([9.25, 11.65], [1.55, 1.55], color=INK2, lw=1.4)
ax.text(10.4, 0.35, "N+0 or N+1: short coax,\nhigher MER, 1.8 GHz ready", ha="center", fontsize=6.6, color=INK2)
ax.text(4.6, 0.55, "RF generated in the node (RF DAC/ADC)", ha="center", fontsize=6.6, color=C[2])
save(fig, "fig_daa")

# 8. PON tree and ranging ------------------------------------------------------
fig = plt.figure(figsize=(6.4, 2.8))
a = fig.add_axes([0.0, 0.0, 0.42, 1.0]); a.set_xlim(0, 10); a.set_ylim(0, 10); a.axis("off")
box(a, 1.1, 5, 1.6, 1.1, "OLT", fc="#f1ecfc", ec=C[6], bold=True)
a.plot([1.9, 4.0], [5, 5], color=C[6], lw=1.8); a.text(2.95, 5.3, "feeder", ha="center", fontsize=6.6, color=INK2)
a.add_patch(Polygon([[4.0, 5], [4.9, 5.7], [4.9, 4.3]], color=C[3])); a.text(4.45, 3.6, "1:32 / 1:64\nsplitter",
                                                                             ha="center", fontsize=6.4, color=INK2)
ys = [8.8, 6.9, 5.0, 3.1, 1.2]; lens = [8.2, 6.0, 9.2, 7.0, 8.6]
for k, (y, L) in enumerate(zip(ys, lens)):
    a.plot([4.9, L - 0.6], [5, y], color=C[6], lw=0.9)
    box(a, L, y, 1.2, 0.8, f"ONT {k + 1}", fc="#eaf8f3", ec=C[2], fs=6.6)
a.text(5, 9.85, "downstream: broadcast to all ONTs", ha="center", fontsize=6.8, color=C[6])
b = fig.add_axes([0.47, 0.15, 0.52, 0.75])
dist = np.array([12.0, 3.0, 19.0, 7.0, 15.0])   # km
grant = np.array([0, 1, 2, 3, 4]) * 10.0         # µs grant start, 8 µs bursts + 2 µs guard
rtt = 2 * dist * 5.0                             # µs (5 µs/km)
for k in range(5):
    t_arr = grant[k] + (rtt[k] - rtt.min()) * 0.12   # compressed: unranged bursts drift
    b.add_patch(Rectangle((t_arr, 1.1), 8, 0.6, color=cols[k % 4] if False else C[k], alpha=0.75))
    b.add_patch(Rectangle((grant[k], 0.1), 8, 0.6, color=C[k], alpha=0.85))
    b.text(grant[k] + 4, 0.4, str(k + 1), ha="center", va="center", fontsize=6.5, color="white")
b.set_ylim(-0.1, 2.2); b.set_xlim(-2, 72)
b.set_yticks([0.4, 1.4]); b.set_yticklabels(["after\nranging", "before\nranging"], fontsize=7)
b.set_xlabel("arrival time at the OLT (µs, illustrative)", fontsize=7); b.grid(False)
b.set_title("Upstream bursts: overlapped and gapped, then aligned", fontsize=8)
save(fig, "fig_pon_ranging")

# 9. LEO pass geometry and Doppler -------------------------------------------------
Re, h, mu_e, cl = 6371.0, 550.0, 398600.4, 299792.458
v = math.sqrt(mu_e / (Re + h)); w = v / (Re + h)
el_min = math.radians(25)
# central angle at 25 deg elevation
lam_max = math.acos(Re / (Re + h) * math.cos(el_min)) - el_min
tt = np.linspace(-lam_max / w, lam_max / w, 600)
lam = w * tt
r = np.sqrt(Re ** 2 + (Re + h) ** 2 - 2 * Re * (Re + h) * np.cos(lam))
rr = np.gradient(r, tt)
dop = -rr / cl * 12e9 / 1e3
fspl = 32.44 + 20 * np.log10(r) + 20 * np.log10(12000)
fig, (a, b) = plt.subplots(1, 2, figsize=(6.4, 2.6))
a.plot(tt / 60, r, color=C[0]); a.set_xlabel("time from closest approach (min)"); a.set_ylabel("slant range (km)", color=C[0])
a2 = a.twinx(); a2.plot(tt / 60, fspl, color=C[1], ls="--"); a2.set_ylabel("FSPL at 12 GHz (dB)", color=C[1])
a2.spines["right"].set_visible(True); a2.grid(False)
a.set_title("Slant range: 550 → about 1,120 km at 25°")
b.plot(tt / 60, dop, color=C[6]); b.axhline(0, color=INK2, lw=0.8)
b.set_xlabel("time from closest approach (min)"); b.set_ylabel("Doppler at 12 GHz (kHz)")
b.set_title(f"Doppler S-curve: ±{abs(dop).max():.0f} kHz")
fig.tight_layout()
save(fig, "fig_leo_pass")

# 10. PoE center-tapped transformers --------------------------------------------
fig, ax = canvas(6.4, 3.6, (0, 14), (-0.8, 8.2))
def xfmr(xc, yc, label_side):
    """Transformer drawn as two coil columns; returns center-tap point on the line side."""
    for dx in (-0.25, 0.25):
        for k in range(4):
            ax.add_patch(Arc((xc + dx, yc - 0.75 + 0.5 * k), 0.4, 0.5,
                             theta1=-90 if dx > 0 else 90, theta2=90 if dx > 0 else 270, color=INK, lw=1.0))
    ax.plot([xc - 0.03, xc - 0.03], [yc - 1.05, yc + 1.05], color=INK2, lw=0.8)
    ax.plot([xc + 0.03, xc + 0.03], [yc - 1.05, yc + 1.05], color=INK2, lw=0.8)
for yc, lab in ((5.8, "pair A"), (1.5, "pair B")):
    for xc in (2.6, 11.4):
        xfmr(xc, yc, 0)
    # line-side wires between transformers
    for dy in (1.0, -1.0):
        ax.plot([2.85, 11.15], [yc + dy, yc + dy], color=INK, lw=1.1)
    ax.text(7.0, yc + 1.15, lab + " (twisted pair)", ha="center", fontsize=6.8, color=INK2)
    # PHY-side stubs
    for dy in (1.0, -1.0):
        ax.plot([1.6, 2.35], [yc + dy, yc + dy], color=INK, lw=1.0); ax.plot([11.65, 12.4], [yc + dy, yc + dy], color=INK, lw=1.0)
    # differential data arrows (opposite on the two wires)
    arrow(ax, 4.0, yc + 1.0, 5.2, yc + 1.0, color=C[2], lw=1.5); arrow(ax, 5.2, yc - 1.0, 4.0, yc - 1.0, color=C[2], lw=1.5)
box(ax, 0.8, 3.65, 1.3, 1.2, "switch\nPHY", fs=7); box(ax, 13.2, 3.65, 1.3, 1.2, "device\nPHY", fs=7)
# power: PSE+ to center tap of pair A line side; PSE- to pair B
box(ax, 4.6, 7.75, 1.9, 0.55, "PSE +  (≈ 50 V)", fc="#fdeaea", ec=C[7], fs=6.8)
box(ax, 4.6, -0.45, 1.9, 0.55, "PSE −", fc="#e8f1fc", ec=C[0], fs=6.8)
ax.plot([2.85, 3.3, 3.3, 4.6, 4.6], [5.8, 5.8, 7.2, 7.2, 7.48], color=C[7], lw=1.5)
ax.plot([2.85, 3.3, 3.3, 4.6, 4.6], [1.5, 1.5, 0.1, 0.1, -0.18], color=C[0], lw=1.5)
ax.plot([2.85], [5.8], "o", color=C[7], ms=4); ax.plot([2.85], [1.5], "o", color=C[0], ms=4)
ax.text(3.45, 6.35, "center tap", fontsize=6.4, color=C[7])
box(ax, 9.9, 3.65, 2.5, 0.9, "PD load\n(powered device)", fc="#fff4e6", ec=C[1], fs=6.6)
ax.plot([11.15, 10.0, 10.0], [5.8, 5.8, 4.1], color=C[7], lw=1.5)
ax.plot([11.15, 10.0, 10.0], [1.5, 1.5, 3.2], color=C[0], lw=1.5)
ax.plot([11.15], [5.8], "o", color=C[7], ms=4); ax.plot([11.15], [1.5], "o", color=C[0], ms=4)
ax.text(5.8, 3.65, "green: differential data, opposite on the two\nwires of a pair, coupled through the windings\n"
        "red / blue: DC current, equal on both wires of a\npair (common mode), so it adds no data voltage",
        ha="center", va="center", fontsize=6.5, color=INK2)
save(fig, "fig_poe")

# 11. Differential signaling and termination ------------------------------------
fig, (a, b) = plt.subplots(2, 1, figsize=(6.0, 3.6), gridspec_kw={"height_ratios": [1, 1]})
t = np.linspace(0, 8, 1600)
bits = np.array([1, 0, 1, 1, 0, 1, 0, 0])
sig = np.repeat(bits * 2 - 1, 200)[:1600] * 0.5
noise = 1.4 * np.exp(-((t - 4.6) / 0.12) ** 2)
a.plot(t, 2.5 + sig + noise, color=C[1], lw=1.2, label="V+")
a.plot(t, 2.5 - sig + noise, color=C[0], lw=1.2, label="V−")
a.plot(t, (sig + noise) - (-sig + noise) - 1.2, color=C[5], lw=1.6, label="V+ − V−")
a.annotate("common-mode spike", xy=(4.6, 3.9), xytext=(5.6, 4.3), fontsize=7, color=C[7],
           arrowprops=dict(arrowstyle="->", color=C[7], lw=0.8))
a.set_yticks([]); a.set_xticks([]); a.legend(loc="upper left", fontsize=7, ncol=3)
a.set_title("Noise couples equally onto both wires and cancels in the difference")
tt = np.linspace(0, 40, 4000); Td = 3.0
v_term = 1.0 * (tt >= Td)
v_open = np.zeros_like(tt); amp = 1.0; tcur = Td; gs = -0.6
while tcur < 40:
    v_open += amp * (tt >= tcur); amp *= gs; tcur += 2 * Td
b.plot(tt, v_term, color=C[5], label="daisy chain, 120 Ω at both ends")
b.plot(tt, v_open + 0.0, color=C[7], label="unterminated star: reflections ring")
b.set_xlabel("time (ns, illustrative)"); b.set_ylabel("received level")
b.legend(loc="lower right", fontsize=7); b.set_ylim(-0.15, 1.75)
fig.tight_layout()
save(fig, "fig_diff_term")

# 12. SEM, ACLR, ACS --------------------------------------------------------------
f = np.linspace(-15, 35, 2001)
def psd(f, fc, bw, floor):
    x = np.abs(f - fc) - bw / 2
    return np.where(x <= 0, 0.0, np.maximum(-30 - 5 * x, floor) - 0) * (x > 0) + 0 * (x <= 0)
tx = np.where(np.abs(f) <= 9, 0.0, np.maximum(-28 - 3.5 * (np.abs(f) - 9), -60))
victim_center = 20.0
rxf = np.where(np.abs(f - victim_center) <= 9, 0.0, np.maximum(-25 - 3.0 * (np.abs(f - victim_center) - 9), -55))
mask = np.where(np.abs(f) <= 10, 3.0, np.where(np.abs(f) <= 15, -20, -40))
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot(f, tx, color=C[0], label="aggressor transmit spectrum")
ax.plot(f, mask, color=C[7], ls="--", lw=1.2, label="spectral emission mask")
ax.plot(f, rxf - 0.0, color=C[2], label="victim receiver filter")
ax.fill_between(f, -62, tx, where=(np.abs(f - victim_center) <= 9), color=C[0], alpha=0.25)
ax.fill_between(f, -62, rxf, where=(np.abs(f) <= 9), color=C[2], alpha=0.2)
ax.text(20, -34, "ACLR:\nleakage into\nvictim channel", ha="center", fontsize=7, color=C[0])
ax.text(0, -50, "ACS: aggressor power\npassed by victim filter", ha="center", fontsize=7, color=C[2])
ax.text(-14.5, 6, "1/ACIR = 1/ACLR + 1/ACS (linear): the weaker one dominates", fontsize=7.5, color=INK)
ax.axvspan(-9, 9, color=C[0], alpha=0.04); ax.axvspan(11, 29, color=C[2], alpha=0.05)
ax.set_xlabel("frequency offset from aggressor center (MHz)"); ax.set_ylabel("relative level (dB)")
ax.set_ylim(-62, 12); ax.legend(loc="upper right", fontsize=6.8, bbox_to_anchor=(1.0, 0.86))
ax.set_title("Aggressor channel (left) and victim channel (right)")
save(fig, "fig_sem_acir")

# 13. Runway sawtooth -------------------------------------------------------------
T_MAX = 1.1; p0, g = 1.4, 0.22; lead = 0.75
steps = [("A/C", 2.9, 0.0), ("D", 4.7, None), ("E", 6.5, None), ("G", 8.5, None), ("H", 11.5, None)]
def exhaust(cap): return math.log((cap - T_MAX) / p0) / math.log(1 + g)
times = [0.0]; caps = [steps[0][1]]
for k in range(1, len(steps)):
    tk = exhaust(caps[-1]); times.append(tk); caps.append(steps[k][1])
tend = 11.0
tg = np.linspace(0, tend, 500)
dem = p0 * (1 + g) ** tg + T_MAX
fig, ax = plt.subplots(figsize=(6.0, 3.1))
ax.plot(tg, dem, color=C[1], label="busy-hour P95 + top-tier allowance")
xs_, ys_ = [], []
for k in range(len(times)):
    t0 = times[k]; t1 = times[k + 1] if k + 1 < len(times) else tend
    xs_ += [t0, t1]; ys_ += [caps[k], caps[k]]
ax.plot(xs_, ys_, color=C[0], lw=2, label="usable capacity of the deployed state")
for k in range(1, len(times)):
    tk = times[k]
    ax.axvline(tk, color=GRID, lw=0.8)
    ax.annotate("", xy=(tk, caps[k - 1] + 0.45), xytext=(tk - lead, caps[k - 1] + 0.45),
                arrowprops=dict(arrowstyle="<->", color=C[6], lw=1))
    ax.text(tk - lead / 2, caps[k - 1] + 0.6, "lead", ha="center", fontsize=6.3, color=C[6])
    ax.text(tk, 0.55, f"need-by\n{tk:.1f} y", ha="center", fontsize=6.3, color=INK2)
    ax.text((tk + (times[k + 1] if k + 1 < len(times) else tend)) / 2, caps[k] + 0.25, steps[k][0],
            ha="center", fontsize=7.5, color=C[0], fontweight="bold")
    run = (times[k + 1] if k + 1 < len(times) else 99) - tk
    if run < 2.0:
        ax.axvspan(tk, tk + run, color=C[7], alpha=0.10)
        ax.text(tk + run / 2, 12.3, "short-lived\n(regrettable)", ha="center", fontsize=6.3, color=C[7])
ax.text(0.2, caps[0] + 0.9, "A/C", fontsize=7.5, color=C[0], fontweight="bold")
ax.set_xlabel("years from today"); ax.set_ylabel("downstream (Gbit/s)"); ax.set_ylim(0, 13.4); ax.set_xlim(0, tend)
ax.legend(loc="upper left", fontsize=7)
ax.set_title("Exponential demand against step-function capacity (illustrative)")
save(fig, "fig_runway_sawtooth")

# 14. OTDR trace ------------------------------------------------------------------
x = np.linspace(0, 12, 3000)
alpha = 0.35
p = -alpha * x
events = [(2.0, 0.08, 0.0, "fusion splice\n0.08 dB"), (4.5, 0.35, 14.0, "connector:\nreflection + 0.35 dB"),
          (6.2, 0.04, 0.0, "bend tap\n0.04 dB"), (9.0, 0.10, 0.0, "fusion splice")]
loss = np.zeros_like(x)
for pos, l, refl, _ in events: loss += l * (x >= pos)
p = p - loss
spike = np.zeros_like(x)
for pos, l, refl, _ in events:
    if refl: spike += refl * np.exp(-((x - pos) / 0.025) ** 2)
end = 10.5
p = np.where(x < end, p, -22 + rng.normal(0, 0.6, x.size)) + 0.0
spike += 18 * np.exp(-((x - end) / 0.03) ** 2)
noise = rng.normal(0, 0.012, x.size) * (x < end)
trace = p + spike + noise
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ax.plot(x, trace, color=C[0], lw=1.0)
for pos, l, refl, lab in events:
    yy = -alpha * pos - sum(e[1] for e in events if e[0] < pos)
    off = {2.0: (0.1, 4.0), 4.5: (-3.6, 12.5), 6.2: (0.4, -6.5), 9.0: (-0.6, 4.0)}[pos]
    ax.annotate(lab, xy=(pos, yy + (refl if refl else 0) * 0.9), xytext=(pos + off[0], yy + off[1]),
                fontsize=6.6, color=C[7] if "tap" in lab else INK2,
                arrowprops=dict(arrowstyle="->", color=C[7] if "tap" in lab else INK2, lw=0.7))
ax.annotate("fiber end\n(Fresnel reflection)", xy=(end, 14), xytext=(end - 2.6, 12), fontsize=6.6, color=INK2,
            arrowprops=dict(arrowstyle="->", color=INK2, lw=0.7))
ax.text(0.3, -10.5, "slope ≈ 0.35 dB/km (1310 nm)", fontsize=6.8, color=INK2)
ax.set_xlabel("distance (km)"); ax.set_ylabel("backscatter level (dB, relative)")
ax.set_ylim(-24, 19); ax.set_xlim(0, 12)
ax.set_title("OTDR trace: splices, a connector and a tiny bend tap")
save(fig, "fig_otdr")
print("ok")
