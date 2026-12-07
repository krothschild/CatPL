"""Figures for CR-001 (split mismatch, legacy tax) and CR-002 (coexistence on shared media)."""
import os, math, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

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
    return fig, ax


def box(ax, x, y, w, h, text, fc="#eef4fc", ec=C[0], fs=7.2, bold=False, tc=INK, ls="-"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                fc=fc, ec=ec, lw=1.0, linestyle=ls))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal",
            linespacing=1.1)


def arrow(ax, x0, y0, x1, y1, color=INK2, lw=1.0, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=8, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0))


ONLY = os.environ.get("FIGS")   # optional comma-separated subset


def want(n): return not ONLY or n in ONLY.split(",")


# ============================ CR-001 ============================
# 1. fig_split_mismatch: two stacked spectrum panels
if want("fig_split_mismatch"):
    fig, axs = plt.subplots(2, 1, figsize=(6.4, 5.2), sharex=True)
    tx, spur, ds, lim = 50.0, 2.0, -10.0, -43.2
    for k, ax in enumerate(axs):
        ax.set_xlim(0, 300); ax.set_ylim(-66, 62)
        ax.axvspan(5, 85, color=C[0], alpha=0.07); ax.axvspan(85, 108, color="#bbbbbb", alpha=0.35, hatch="///", lw=0)
        ax.text(45, -60, "plant upstream 5–85 MHz", ha="center", va="center", fontsize=6.6, color=C[0])
        ax.text(96.5, -57, "guard", ha="center", va="center", fontsize=6.5, color=INK2, rotation=90)
        for f0 in np.arange(108, 300, 6):
            ax.add_patch(Rectangle((f0 + 0.4, -66), 5.2, ds + 66, fc=C[2], alpha=0.30, lw=0))
        ax.plot([108, 300], [ds, ds], color=C[2], lw=1.2)
        ax.text(296, ds + 2.5, "downstream at the set-top, −10 dBmV", ha="right", fontsize=6.6, color=C[5])
        ax.axhline(lim, color=C[7], ls="--", lw=1.0)
        ax.text(296, lim - 6, "mid-split limit ≈ −43 dBmV/6 MHz", ha="right", fontsize=6.6, color=C[7])
        ax.set_ylabel("dBmV per 6 MHz")
        if k == 0:
            ax.set_title("High-split modem configured 5–204 MHz on a mid-split plant", loc="left")
            ax.fill_between([5, 85], tx, -54, color=C[1], alpha=0.25, lw=0)
            ax.plot([5, 85], [tx, tx], color=C[1]); ax.text(45, tx - 13, "modem transmit\n≈ 50 dBmV/6 MHz", ha="center",
                                                          fontsize=6.6, color=C[1])
            ax.plot([108, 204], [tx, tx], color=C[1]); ax.text(156, tx - 6, "transmit continues to 204 MHz", ha="center",
                                                             fontsize=6.6, color=C[1])
            ax.plot([108, 204], [spur, spur], color=C[7], lw=2.2)
            ax.text(156, spur + 3, "spurs at the port ≈ 2 dBmV", ha="center", fontsize=6.6, color=C[7])
            ax.plot([108, 204], [spur - 20, spur - 20], color=C[6], lw=1.6, ls="-.")
            ax.text(214, spur - 20 - 1.5, "after 20 dB splitter\nisolation: −18 dBmV", ha="left", va="center", fontsize=6.5,
                    color=C[6])
            ax.annotate("", xy=(200, ds), xytext=(200, spur - 20), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9,
                        shrinkA=0, shrinkB=0))
            ax.text(112, -5.5, "SNR = −10 − (−18) = 8 dB", fontsize=6.8, fontweight="bold", va="center")
        else:
            ax.set_title("Same modem configured 5–85 MHz (hard low-pass)", loc="left")
            ax.fill_between([5, 85], tx, -54, color=C[1], alpha=0.25, lw=0); ax.plot([5, 85], [tx, tx], color=C[1])
            ax.text(45, tx - 6, "modem transmit", ha="center", fontsize=6.6, color=C[1])
            ax.plot([108, 204], [spur - 40, spur - 40], color=C[7], lw=2.2)
            ax.text(156, spur - 40 + 3, "spurs ≥ 40 dB lower", ha="center", fontsize=6.6, color=C[7])
            ax.plot([108, 204], [spur - 60, spur - 60], color=C[6], lw=1.6, ls="-.")
            ax.text(214, spur - 60, "at the set-top: −58 dBmV", fontsize=6.5, color=C[6], va="center")
            ax.annotate("", xy=(150, ds), xytext=(150, spur - 60), arrowprops=dict(arrowstyle="<->", color=INK, lw=0.9))
            ax.text(153, -25, "SNR 48 dB", fontsize=6.8, fontweight="bold")
            ax.set_xlabel("frequency (MHz)")
    fig.tight_layout(); save(fig, "fig_split_mismatch")

# 2. fig_cpe_frontends
if want("fig_cpe_frontends"):
    fig, ax = canvas(6.6, 4.4, (0, 13.4), (0, 9.0))
    ax.text(0.1, 8.65, "Option A: switched low-pass filters", fontsize=8, fontweight="bold", color=C[0])
    y = 7.0
    box(ax, 0.9, y, 1.2, 0.8, "PA", fc="#fff4e6", ec=C[1], fs=7)
    box(ax, 2.6, y, 1.2, 0.8, "SP3T", fs=7)
    for yy, t in [(y + 1.0, "5–45 LPF"), (y, "5–85 LPF"), (y - 1.0, "bypass")]:
        box(ax, 4.6, yy, 1.6, 0.6, t, fs=6.6, fc="#eaf8f3", ec=C[2]); arrow(ax, 3.2, y, 3.8, yy); arrow(ax, 5.4, yy, 6.0, y)
    box(ax, 6.6, y, 1.2, 0.8, "SP3T", fs=7)
    box(ax, 8.5, y, 1.6, 0.8, "5–204 LPF", fs=6.8, fc="#eaf8f3", ec=C[2])
    box(ax, 12.4, 6.1, 1.4, 0.9, "coax\nport", fs=7, fc="#f2f2f2", ec=INK2)
    arrow(ax, 1.5, y, 2.0, y); arrow(ax, 7.2, y, 7.7, y); arrow(ax, 9.3, y, 11.7, 6.35)
    box(ax, 8.5, 5.2, 2.1, 0.8, "258–1,218 BPF", fs=6.8, fc="#eaf8f3", ec=C[2]); box(ax, 6.2, 5.2, 1.2, 0.8, "LNA", fs=7)
    arrow(ax, 11.7, 5.85, 9.55, 5.2); arrow(ax, 7.45, 5.2, 6.8, 5.2)
    ax.text(2.3, 5.2, "hard transmit cut\ndirectly after the PA", fontsize=6.6, color=C[5], ha="center", va="center")
    ax.text(11.4, 7.6, "second switch at full power:\n2 × (54–85) = 108–170 MHz\nharmonics land in\nmid-split downstream",
            fontsize=6.4, color=C[7], ha="center", va="center")
    ax.plot([0.1, 13.3], [4.35, 4.35], color=GRID, lw=1)
    ax.text(0.1, 4.0, "Option B: triplexer (as usually sketched)", fontsize=8, fontweight="bold", color=C[1])
    box(ax, 12.4, 2.0, 1.4, 0.9, "coax\nport", fs=7, fc="#f2f2f2", ec=INK2)
    box(ax, 9.4, 2.0, 1.8, 3.1, "triplexer", fs=7, fc="#fff4e6", ec=C[1])
    arrow(ax, 10.3, 2.0, 11.7, 2.0, style="<|-|>")
    ports = [(3.1, "5–42"), (2.0, "54–204"), (0.9, "258–1,218")]
    for yy, t in ports:
        ax.text(8.4, yy + 0.08, t, fontsize=6.6, ha="right", va="bottom")
    box(ax, 3.2, 3.1, 1.6, 0.6, "TX switch", fs=6.6); box(ax, 3.2, 1.45, 1.6, 0.6, "RX switch", fs=6.6)
    box(ax, 1.0, 3.1, 1.0, 0.6, "PA", fs=6.8, fc="#fff4e6", ec=C[1]); box(ax, 1.0, 1.45, 1.0, 0.6, "LNA", fs=6.8)
    arrow(ax, 1.5, 3.1, 2.4, 3.1); arrow(ax, 2.4, 1.45, 1.5, 1.45)
    for yy in (3.1, 2.0):
        arrow(ax, 4.0, 3.1, 6.1, yy)
    for yy in (2.0, 0.9):
        arrow(ax, 6.1, yy, 4.0, 1.45)
    ax.plot([6.1, 8.5], [3.1, 3.1], color=INK2, lw=1); ax.plot([6.1, 8.5], [2.0, 2.0], color=C[7], lw=2.0)
    ax.plot([6.1, 8.5], [0.9, 0.9], color=INK2, lw=1)
    ax.text(7.0, 1.85, "shared TX/RX:\nno hard cut", fontsize=6.4, color=C[7], ha="center", va="top")
    ax.text(5.0, 0.15, "upstream hole at 42–54 MHz: neither 5–85 nor 5–204 MHz is contiguous", fontsize=6.6, color=C[7],
            ha="center")
    save(fig, "fig_cpe_frontends")

# 3. fig_legacy_tax
if want("fig_legacy_tax"):
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(width_ratios=[1.25, 1]))
    labels = ["Wi-Fi 3 (802.11g)\nalone", "with protection\n(802.11b client idle)", "fast station, 802.11b\nclient sending at 1 Mbit/s",
              "whole cell,\nsame case"]
    vals = [30.5, 14.8, 0.86, 1.7]
    yy = np.arange(4)[::-1]
    a.barh(yy, vals, color=[C[0], C[3], C[7], C[1]], height=0.6)
    for y_, v in zip(yy, vals): a.text(v + 0.6, y_, f"{v:g}", va="center", fontsize=7)
    a.set_yticks(yy); a.set_yticklabels(labels, fontsize=6.6); a.set_xlim(0, 36); a.set_xlabel("payload throughput (Mbit/s)")
    a.set_title("Capacity under legacy compatibility", loc="left"); a.grid(axis="y", visible=False)
    n = np.arange(1, 9)
    b.plot(n, n * 2.53125, color=C[7], marker="o", ms=3, label="1 Mbit/s basic rate, 1 AP")
    b.plot(n, n * 3 * 2.53125, color=C[1], marker="o", ms=3, label="1 Mbit/s, 3 co-channel APs")
    b.plot(n, n * 0.126953, color=C[0], marker="o", ms=3, label="24 Mbit/s basic rate, 1 AP")
    b.set_xlabel("SSIDs per access point"); b.set_ylabel("beacon airtime (%)"); b.set_ylim(0, 65)
    b.set_title("Beacon overhead", loc="left"); b.legend(fontsize=6.4, loc="upper left")
    fig.tight_layout(); save(fig, "fig_legacy_tax")


# ============================ CR-002 ============================
# 4. fig_coax_spectrum_map
if want("fig_coax_spectrum_map"):
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    ax.set_xscale("log"); ax.set_xlim(5, 3300); ax.set_ylim(0.2, 10.6); ax.grid(axis="y", visible=False)
    ax.set_yticks([]); ax.spines["left"].set_visible(False)
    def bar(x0, x1, y, col, txt="", a=0.88):
        ax.add_patch(Rectangle((x0, y), x1 - x0, 0.48, fc=col, ec="white", lw=0.6, alpha=a))
        if txt: ax.text(x0 * 1.05, y + 0.24, txt, ha="left", va="center", fontsize=6.3, color="white")
    for y, tx in [(10.15, "DOCSIS (upstream splits, then downstream extents)"), (5.25, "over the air"), (2.75, "in the home")]:
        ax.text(5.5, y, tx, fontsize=7.4, fontweight="bold", color=INK, va="center")
    for k, (e_, tx) in enumerate([(42, "sub 5–42"), (85, "mid 5–85"), (204, "high 5–204"), (396, "ultra-high 5–396")]):
        bar(5, e_, 9.3 - k * 0.58, C[1], tx)
    for k, (s_, e_, tx) in enumerate([(54, 1218, "downstream to 1.2 GHz"), (258, 1794, "to 1.8 GHz (ESD/FDX)"),
                                      (492, 3000, "3 GHz annex (optional)")]):
        bar(s_, e_, 9.3 - (k + 4) * 0.58, C[0], tx)
    ota = [(88, 108, "FM", C[6], 4.3), (108, 137, "aero", C[7], 3.6), (225, 400, "aero/mil", C[7], 4.3),
           (600, 900, "LTE/5G", C[3], 3.6), (2400, 2483.5, "ISM", C[4], 4.3), (2700, 2900, "radar", C[7], 3.6)]
    for a_, b_, tx, col, y in ota:
        bar(a_, b_, y, col)
        ax.text(math.sqrt(a_ * b_), y + 0.56, tx, ha="center", va="bottom", fontsize=6.3, color=col)
    for f, tx, ha in [(1176, "GNSS L5 ", "right"), (1575, " GNSS L1", "left")]:
        ax.plot([f, f], [3.5, 4.85], color=C[5], lw=2.2); ax.text(f, 3.2, tx, ha=ha, fontsize=6.3, color=C[5])
    bar(1125, 1675, 1.85, C[2]); ax.text(1080, 2.09, "MoCA D band 1,125–1,675", ha="right", va="center", fontsize=6.3, color=C[2])
    bar(950, 2150, 1.15, C[5]); ax.text(910, 1.39, "satellite IF 950–2,150", ha="right", va="center", fontsize=6.3, color=C[5])
    ax.text(300, 0.6, "G.hn may also use coax", ha="right", va="center", fontsize=6.3, color=INK2)
    for a_, b_ in [(88, 204), (600, 900), (950, 2150), (2400, 2900)]:
        ax.axvspan(a_, b_, color=C[7], alpha=0.07, lw=0)
    ax.text(3200, 0.6, "shaded: main conflict zones", fontsize=6.3, color=C[7], ha="right", va="center")
    ax.set_xticks([5, 10, 50, 100, 200, 500, 1000, 2000, 3000]); ax.set_xticklabels(["5", "10", "50", "100", "200", "500", "1k", "2k", "3k"])
    ax.set_xlabel("frequency (MHz, log scale)")
    fig.tight_layout(); save(fig, "fig_coax_spectrum_map")

# 5. fig_fiber_wavelength_map
if want("fig_fiber_wavelength_map"):
    fig = plt.figure(figsize=(6.6, 4.4))
    ax = fig.add_axes([0.24, 0.40, 0.74, 0.57])
    rows = [("GPON", [(1480, 1500, "d"), (1290, 1330, "u")], C[0]),
            ("1G-EPON", [(1480, 1500, "d"), (1260, 1360, "u")], C[1]),
            ("XGS-PON", [(1575, 1581, "d"), (1260, 1280, "u")], C[0]),
            ("10G-EPON", [(1575, 1580, "d"), (1260, 1280, "u")], C[1]),
            ("25G/50G-EPON", [(1356, 1360, "d"), (1260, 1280, "u"), (1290, 1310, "u")], C[1]),
            ("50G-PON", [(1340, 1344, "d"), (1260, 1280, "u"), (1284, 1288, "u"), (1298, 1302, "u")], C[0]),
            ("RF overlay", [(1550, 1560, "d")], C[2]),
            ("RFoG", [(1550, 1560, "d"), (1600, 1620, "u")], C[2]),
            ("OTDR", [(1625, 1625.5, "m"), (1645, 1655, "m")], INK2)]
    for i, (n, spans, col) in enumerate(rows):
        y = len(rows) - 1 - i
        for a_, b_, kind in spans:
            ax.add_patch(Rectangle((a_, y - 0.32), max(b_ - a_, 2.5), 0.64, fc=col, alpha=0.9 if kind == "d" else 0.45,
                                   hatch=None if kind == "d" else "////", ec=col, lw=0.6))
        ax.text(1255, y, n, ha="right", va="center", fontsize=6.8)
    ax.set_xlim(1255, 1665); ax.set_ylim(-0.7, len(rows) - 0.3); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_xlabel("wavelength (nm)"); ax.grid(axis="y", visible=False)
    ax.add_patch(Rectangle((1365, -0.55), 8, 0.4, fc=INK2, alpha=0.9)); ax.text(1376, -0.35, "downstream", fontsize=6.3, va="center")
    ax.add_patch(Rectangle((1425, -0.55), 8, 0.4, fc=INK2, alpha=0.45, hatch="////")); ax.text(1436, -0.35, "upstream or test", fontsize=6.3, va="center")
    ax.text(1660, -0.35, "ITU blue, IEEE orange;\noptions approximate", fontsize=6.3, ha="right", va="center", color=INK2)
    # compatibility matrix
    m = fig.add_axes([0.24, 0.02, 0.74, 0.27]); m.axis("off"); m.set_xlim(0, 7); m.set_ylim(0, 3.2)
    pairs = [("GPON + XGS-PON", "yes", "standard coexistence pair"),
             ("XGS-PON + 50G-PON", "yes", "with a compatible 50G upstream option"),
             ("GPON + 50G-PON", "yes", "with a different 50G upstream option"),
             ("GPON + XGS-PON + 50G-PON", "maybe", "depends on the 50G upstream option"),
             ("10G-EPON + XGS-PON", "no", "same wavelengths"),
             ("GPON + 1G-EPON", "no", "same downstream band")]
    m.text(0, 3.05, "Can they share one ODN?", fontsize=7.4, fontweight="bold", va="center")
    for k, (p, v, why) in enumerate(pairs):
        col, row = k % 2, k // 2
        x0, y0 = col * 3.6, 2.4 - row * 0.85
        colr = {"yes": C[5], "no": C[7], "maybe": C[3]}[v]
        m.add_patch(FancyBboxPatch((x0, y0 - 0.28), 0.62, 0.56, boxstyle="round,pad=0.02,rounding_size=0.08", fc=colr, ec="none"))
        m.text(x0 + 0.31, y0, v, ha="center", va="center", fontsize=6.6, color="white", fontweight="bold")
        m.text(x0 + 0.75, y0 + 0.11, p, fontsize=6.6, va="center")
        m.text(x0 + 0.75, y0 - 0.17, why, fontsize=6.3, va="center", color=INK2)
    save(fig, "fig_fiber_wavelength_map")

# 6. fig_interference_path
if want("fig_interference_path"):
    fig, ax = canvas(6.6, 3.3, (0, 13.4), (0, 6.6))
    box(ax, 1.3, 3.9, 2.2, 1.5, "Source\n\nMoCA node,\nhandset, leak,\nlaser, radar", fc="#fff4e6", ec=C[1], fs=6.6)
    box(ax, 12.0, 3.9, 2.3, 1.5, "Victim receiver\n\nwanted signal,\nrequired SNR\nor I/N", fc="#eaf8f3", ec=C[2], fs=6.6)
    losses = [("isolation", "splitter, tap"), ("shielding", "cable,\nconnectors"), ("distance", "path loss"),
              ("filter", "rejection"), ("antenna", "pattern,\npolarization")]
    xs = np.linspace(3.5, 9.8, len(losses))
    for x, (a_, b_) in zip(xs, losses):
        box(ax, x, 3.9, 1.25, 1.0, a_ + "\n−L dB", fs=6.4)
        ax.text(x, 3.05, b_, ha="center", va="top", fontsize=6.3, color=INK2)
    for x0, x1 in zip([2.4] + list(xs + 0.63), list(xs - 0.63) + [10.85]):
        arrow(ax, x0, 3.9, x1, 3.9, color=C[1])
    ax.text(6.6, 4.85, "coupling path: interference = source − Σ losses", ha="center", fontsize=7, color=C[1])
    ctl = [("1. Separate", "frequency, wavelength,\ntime, space, code"), ("2. Filter", "POE, blocking,\ndiplexer, selectivity"),
           ("3. Regulate", "limits, masks, LBT,\nDFS, SAS, AFC"), ("4. Detect", "patrols, telemetry,\nmonitoring")]
    for k, (a_, b_) in enumerate(ctl):
        x = 2.0 + k * 3.15
        ax.add_patch(Rectangle((x - 1.4, 0.15), 2.8, 1.35, fc="#f2f2f2", ec=INK2, lw=0.8))
        ax.text(x, 1.18, a_, ha="center", fontsize=7, fontweight="bold")
        ax.text(x, 0.6, b_, ha="center", va="center", fontsize=6.3, color=INK2)
    ax.text(6.6, 5.9, "margin = (wanted − interference) − required ratio", ha="center", fontsize=7.4, fontweight="bold")
    ax.text(0.1, 1.75, "control layers, in order of preference", fontsize=6.6, color=INK2)
    save(fig, "fig_interference_path")

# 7. fig_pon_transition_states
if want("fig_pon_transition_states"):
    fig, ax = canvas(6.6, 3.8, (0, 13.4), (0, 7.6))
    states = [("P0", "GPON", "—", "nothing"), ("P1", "GPON +\nXGS-PON", "combo or CEx", "nothing yet"),
              ("P2", "XGS-PON", "—", "GPON ports"), ("P3", "XGS-PON +\n50G-PON", "combo or CEx", "maybe P1 CEx"),
              ("P4", "50G-PON\ndominant", "—", "XGS-PON ports")]
    for k, (s, g, m_, r) in enumerate(states):
        x = 1.35 + k * 2.6; y = 5.2 + k * 0.28
        box(ax, x, y, 2.2, 1.2, f"{s}\n{g}", fc="#eef4fc", ec=C[0], fs=6.8)
        ax.text(x, y - 0.85, "via: " + m_, ha="center", fontsize=6.3, color=C[2])
        ax.text(x, y - 1.2, "strands: " + r, ha="center", fontsize=6.3, color=C[7])
        if k: arrow(ax, x - 1.5, y - 0.14, x - 1.1, y, color=C[0])
    ax.text(0.15, 7.35, "ITU path on one ODN (time →)", fontsize=7.4, fontweight="bold", color=C[0])
    ax.plot([0.1, 13.3], [3.05, 3.05], color=GRID, lw=1)
    ax.text(0.15, 2.7, "10G-EPON (DPoE): XGS-PON uses the same wavelengths", fontsize=7.4, fontweight="bold", color=C[1])
    box(ax, 1.5, 1.4, 2.4, 1.1, "10G-EPON\n+ DPoE back office", fc="#fff4e6", ec=C[1], fs=6.6)
    opts = [("flash cutover", "all ONUs in one window", 0.3 + 1.9), ("segmentation", "new tree on spare fiber", 1.4),
            ("leapfrog to 50G-PON", "different wavelengths", 0.6)]
    for k, (a_, b_, y) in enumerate(opts):
        x = 6.0 + k * 0.0
        box(ax, 6.4, 2.25 - k * 0.85, 2.6, 0.62, a_, fs=6.5)
        ax.text(7.85, 2.25 - k * 0.85, b_, fontsize=6.3, color=INK2, va="center")
        arrow(ax, 2.75, 1.4, 5.05, 2.25 - k * 0.85, color=C[1])
    box(ax, 12.25, 1.4, 2.2, 1.1, "optional first:\nconverge the\nmanagement plane", fc="#f2f2f2", ec=INK2, fs=6.4, ls="--")
    save(fig, "fig_pon_transition_states")

# 8. fig_shared_band_ladder
if want("fig_shared_band_ladder"):
    fig, ax = canvas(6.6, 3.6, (0, 13.4), (0, 7.4))
    rungs = [("2.4 GHz ISM", "2.400–2.4835 GHz", "etiquette only: AFH, arbitration in combo chips", C[3]),
             ("5 GHz U-NII", "5.15–5.85 GHz", "listen-before-talk (Wi-Fi, LAA); DFS for radar", C[1]),
             ("6 GHz", "5.925–7.125 GHz (U.S.)", "AFC database (standard power); low-power indoor; very low power", C[0]),
             ("CBRS", "3.55–3.70 GHz", "SAS: incumbents > Priority Access > General Authorized Access", C[6]),
             ("C-band vs. altimeters", "3.7–3.98 vs. 4.2–4.4 GHz", "≈ 220 MHz guard band + power limits + receiver filters", C[7])]
    for k, (n, f, m_, col) in enumerate(rungs):
        y = 6.6 - k * 1.4
        ax.add_patch(FancyBboxPatch((0.2, y - 0.5), 3.4, 1.0, boxstyle="round,pad=0.02,rounding_size=0.08", fc=col, ec="none", alpha=0.9))
        ax.text(1.9, y + 0.15, n, ha="center", va="center", fontsize=7, color="white", fontweight="bold")
        ax.text(1.9, y - 0.23, f, ha="center", va="center", fontsize=6.3, color="white")
        arrow(ax, 3.7, y, 4.4, y, color=col)
        ax.text(4.55, y, m_, va="center", fontsize=6.8)
    ax.annotate("", xy=(13.2, 0.9), xytext=(13.2, 6.9), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1))
    ax.text(12.95, 3.9, "more coordination", ha="center", va="center", fontsize=6.4, color=INK2, rotation=90)
    save(fig, "fig_shared_band_ladder")

# 9. fig_constellation_refresh
if want("fig_constellation_refresh"):
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(width_ratios=[1.6, 1]))
    t = np.linspace(0, 8, 161); N, L = 4400, 5.0
    g2 = np.clip(t / L, 0, 1) * N
    g3 = np.clip((t - L) / L, 0, 1) * N
    g2 = g2 - g3; g1 = N - g2 - g3
    a.stackplot(t, g1, g2, g3, colors=[C[0], C[1], C[2]], alpha=0.8, labels=["generation 1", "generation 2", "generation 3"])
    a.set_xlim(0, 8); a.set_ylim(0, 6000); a.set_xlabel("years"); a.set_ylabel("satellites in orbit")
    a.axhspan(4650, 5050, xmin=0, xmax=7 / 8, color=C[3], alpha=0.5)
    a.text(0.15, 4850, "terminal bought in year 0 (7-year life)", fontsize=6.4, va="center")
    a.legend(fontsize=6.4, loc="upper right", ncol=3, bbox_to_anchor=(1.0, 1.0)); a.set_title("A fleet replaced on a 5-year life", loc="left")
    cap = (g1 * 1 + g2 * 4 + g3 * 16) / N
    b.plot(t, cap, color=C[6]); b.set_xlabel("years"); b.set_ylabel("capacity relative to year 0")
    b.set_title("Fleet capacity", loc="left"); b.set_xlim(0, 8)
    for yr in (1, 2, 5):
        v = 1 + 3 * yr / 5; b.plot([yr], [v], "o", color=C[6], ms=4); b.text(yr + 0.2, v - 0.6, f"{v:.1f}×", fontsize=6.6)
    b.text(0.3, 9.6, "each generation carries\n4× its predecessor", fontsize=6.4, color=INK2)
    fig.tight_layout(); save(fig, "fig_constellation_refresh")
