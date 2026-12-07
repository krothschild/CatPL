"""Figures for CR-004 (Chapter 30, systems engineering)."""
import os, numpy as np, matplotlib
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
ONLY = os.environ.get("FIGS")
def want(n): return not ONLY or n in ONLY.split(",")
def save(fig, name): fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)
def canvas(w, h, xlim, ylim):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.axis("off"); return fig, ax
def box(ax, x, y, w, h, text, fc="#eef4fc", ec=C[0], fs=7.0, bold=False, tc=INK, ls="-"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                fc=fc, ec=ec, lw=1.0, linestyle=ls))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal", linespacing=1.1)
def arrow(ax, x0, y0, x1, y1, color=INK2, lw=1.0, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=style, mutation_scale=8, color=color, lw=lw,
                                 linestyle=ls, shrinkA=0, shrinkB=0))

# 1. V-model
if want("fig_vmodel_book"):
    fig, ax = canvas(6.6, 4.2, (0, 13.4), (0, 8.4))
    left = [("Stakeholder needs, SLAs", "Parts III–IV; WE 16.2, 17.3"), ("Requirements", "top-down examples; Ch 30"),
            ("Architecture", "Parts II–III; DAA, PON"), ("Design", "Parts I–II")]
    right = [("Validation, operation", "PNM (Ch 13); Ch 26–27"), ("Verification", "certification (Ch 27)"),
             ("Integration", "split matrix (Ch 15); labs"), ("Implementation", "labs; office trials")]
    for k, (a, b) in enumerate(left):
        x = 1.9 + k * 0.85; y = 7.2 - k * 1.7
        box(ax, x, y, 3.4, 1.05, f"{a}\n{b}", fs=6.5)
    for k, (a, b) in enumerate(right):
        x = 11.5 - k * 0.85; y = 7.2 - k * 1.7
        box(ax, x, y, 3.4, 1.05, f"{a}\n{b}", fc="#eaf8f3", ec=C[2], fs=6.5)
    for k in range(3):
        arrow(ax, 1.9 + k * 0.85 + 0.3, 7.2 - k * 1.7 - 0.55, 1.9 + (k + 1) * 0.85 - 0.3, 7.2 - (k + 1) * 1.7 + 0.55, color=C[0])
        arrow(ax, 11.5 - (k + 1) * 0.85 + 0.3, 7.2 - (k + 1) * 1.7 + 0.55, 11.5 - k * 0.85 - 0.3, 7.2 - k * 1.7 - 0.55, color=C[2])
    for k in range(4):
        y = 7.2 - k * 1.7
        arrow(ax, 1.9 + k * 0.85 + 1.75, y, 11.5 - k * 0.85 - 1.75, y, color=C[6], ls="--", style="<|-|>")
    box(ax, 6.7, 0.55, 3.9, 0.8, "Retirement and disposal\nCh 25 (satellites), 27 (sunsets)", fc="#f2f2f2", ec=INK2, fs=6.6)
    ax.text(6.7, 7.55, "each level is checked by its partner", ha="center", fontsize=6.8, color=C[6])
    ax.text(0.2, 8.2, "decompose and define", fontsize=7, color=C[0], fontweight="bold")
    ax.text(13.2, 8.2, "integrate, verify, validate", fontsize=7, color=C[5], fontweight="bold", ha="right")
    save(fig, "fig_vmodel_book")

# 2. traceability tree
if want("fig_traceability_tree"):
    fig, ax = canvas(6.6, 4.6, (0, 13.4), (0, 9.4))
    cols = ["Need (MOE)", "MOP", "Requirement", "PHY parameter", "Verified by"]
    xs = [1.25, 3.85, 6.45, 9.05, 11.95]
    for x, c in zip(xs, cols): ax.text(x, 9.05, c, ha="center", fontsize=7.4, fontweight="bold")
    rows = [
        ["Gaming feels\nresponsive", "P99 RTT\n< 10 ms", "radio RTT ≤ 8.5 ms,\none HARQ retry", "μ = 1; configured\ngrant; BLER ≤ 5 %", "analysis;\ndrive test"],
        [None, "queueing\n≤ 1 ms at P99", "low-latency\nqueue", "L4S dual\nqueue", "test under\nload"],
        ["Cell site always\nconnected", "300 Mbit/s at\n99.999 %", "16-QAM fade\nmargin ≥ 35.6 dB", "0.3 m antennas\nsuffice", "P.530\nanalysis"],
        ["Cell site gets\npeak capacity", "1 Gbit/s at\n99.99 %", "4096-QAM fade\nmargin ≥ 18.3 dB", "0.6 m antennas\n(19.2 dB)", "analysis; 12-month\nmonitoring"]]
    ys = [7.6, 5.6, 3.4, 1.3]
    colrs = [C[0], C[1], C[6], C[2], C[5]]
    fcs = ["#eef4fc", "#fff4e6", "#f1edfc", "#eaf8f3", "#e8f5ea"]
    for y, r in zip(ys, rows):
        for j, (x, t) in enumerate(zip(xs, r)):
            if t is None: continue
            box(ax, x, y, 2.35, 1.25, t, fs=6.4, fc=fcs[j], ec=colrs[j])
            if j: arrow(ax, xs[j - 1] + 1.18 if r[j - 1] else xs[0] + 1.18, (ys[0] if r[j - 1] is None else y), x - 1.18, y)
    ax.text(6.7, 0.15, "Worked Example 16.2 (top two rows) and 17.3 (bottom two rows); trace down for coverage, up for orphans and gold-plating",
            ha="center", fontsize=6.3, color=INK2)
    save(fig, "fig_traceability_tree")

# 3. DAA interfaces
if want("fig_daa_interfaces"):
    fig, ax = canvas(6.6, 2.9, (0, 13.4), (0.9, 6.7))
    box(ax, 1.55, 3.8, 2.7, 2.6, "Hub\n\nCCAP core\n(vCMTS)\n+ PTP grandmaster", fc="#eef4fc", ec=C[0], fs=6.8)
    box(ax, 8.0, 3.8, 2.3, 2.0, "Node\n\nRemote PHY\ndevice", fc="#fff4e6", ec=C[1], fs=6.8)
    box(ax, 12.2, 3.8, 2.2, 2.0, "Coax plant\n\namplifiers,\ntaps, homes", fc="#eaf8f3", ec=C[2], fs=6.8)
    lines = [(5.0, "data: pseudowires, 10/25 GbE", C[0]), (4.2, "timing: PTP, G.8275.1", C[6]),
             (3.4, "management", C[3]), (2.6, "optical: optics, reach, budget", C[5])]
    for y, tx, col in lines:
        ax.plot([2.9, 6.85], [y, y], color=col, lw=1.6); ax.text(3.0, y + 0.1, tx, ha="left", fontsize=6.3, color=col, va="bottom")
    ax.plot([9.15, 11.1], [3.8, 3.8], color=C[7], lw=1.6); ax.text(9.25, 3.92, "RF: split,\nlevels", ha="left", fontsize=6.3, color=C[7], va="bottom")
    for x in (6.5, 10.6):
        ax.add_patch(Rectangle((x - 0.07, 2.0), 0.14, 3.9, fc="none", ec=INK2, ls="--", lw=0.9))
    ax.text(6.5, 1.5, "ICD boundary 1\n(Worked Example 30.2)", ha="center", fontsize=6.4, color=INK2)
    ax.text(10.6, 1.5, "ICD boundary 2", ha="center", fontsize=6.4, color=INK2)
    ax.text(7.0, 6.35, "environment and power: outdoor housing, 60/90 V AC plant power", ha="center", fontsize=6.6, color=INK2)
    save(fig, "fig_daa_interfaces")

# 4. trade study
if want("fig_trade_study"):
    S = np.array([[7, 8, 8, 7, 6, 7], [9, 4, 4, 8, 9, 9], [5, 9, 9, 5, 4, 5], [3, 7, 9, 5, 2, 4]], float)
    w = np.array([0.25, 0.25, 0.15, 0.15, 0.10, 0.10]); names = ["HFC with DAA", "FTTH (XGS-PON)", "5G FWA", "LEO satellite"]
    crit = ["capacity", "cost per home", "time to deploy", "availability", "energy per bit", "upgrade options"]
    th = [0.390, 0.585, 0.530, 0.415, 0.220, 0.270]; who = ["FTTH", "FWA", "FWA", "FTTH", "FTTH", "FTTH"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9), gridspec_kw=dict(width_ratios=[1, 1.25]))
    sc = S @ w; yy = np.arange(4)[::-1]
    a.barh(yy, sc, color=[C[0], C[2], C[3], C[6]], height=0.6)
    for y, v in zip(yy, sc): a.text(v + 0.08, y, f"{v:.2f}", va="center", fontsize=7)
    a.set_yticks(yy); a.set_yticklabels(names, fontsize=7); a.set_xlim(0, 8.6); a.set_xlabel("weighted score")
    a.set_title("Baseline scores", loc="left"); a.grid(axis="y", visible=False)
    order = np.argsort([t - wi for t, wi in zip(th, w)])
    yb = np.arange(6)[::-1]
    for y, i in zip(yb, order):
        b.plot([w[i], th[i]], [y, y], color=C[1] if who[i] == "FWA" else C[2], lw=4, solid_capstyle="butt")
        b.plot([w[i]], [y], "o", color=INK, ms=4)
        b.text(th[i] + 0.012, y, f"{th[i]:.3f} → {who[i]}", va="center", fontsize=6.6)
    b.set_yticks(yb); b.set_yticklabels([crit[i] for i in order], fontsize=7); b.set_xlim(0, 0.78)
    b.set_xlabel("weight (dot: baseline; bar end: leader changes)"); b.set_title("How far each weight can move", loc="left")
    b.grid(axis="y", visible=False)
    fig.tight_layout(); save(fig, "fig_trade_study")

# 5. availability RBD
if want("fig_availability_rbd"):
    fig, ax = canvas(6.6, 2.9, (0, 13.4), (0, 5.8))
    items = [("feeder\nfiber", "0.99980", 0.9), ("node", "0.99995", 2.6), ("3 amps", "0.99998³", 4.3)]
    for t, v, x in items:
        box(ax, x, 3.0, 1.4, 1.1, f"{t}\n{v}", fs=6.5)
    for x0, x1 in [(0.1, 0.2), (1.6, 1.9), (3.3, 3.6), (5.0, 5.7)]: ax.plot([x0, x1], [3.0, 3.0], color=INK2, lw=1)
    box(ax, 7.1, 4.0, 1.9, 0.9, "utility power\n0.99900", fs=6.5, fc="#fff4e6", ec=C[1])
    box(ax, 7.1, 2.0, 1.9, 0.9, "battery\n0.99500", fs=6.5, fc="#fff4e6", ec=C[1])
    ax.plot([5.7, 5.7], [2.0, 4.0], color=INK2, lw=1); ax.plot([8.5, 8.5], [2.0, 4.0], color=INK2, lw=1)
    for y in (2.0, 4.0): ax.plot([5.7, 6.15], [y, y], color=INK2, lw=1); ax.plot([8.05, 8.5], [y, y], color=INK2, lw=1)
    ax.plot([8.5, 9.4], [3.0, 3.0], color=INK2, lw=1)
    box(ax, 10.2, 3.0, 1.5, 1.1, "CPE\n0.99990", fs=6.5, fc="#eaf8f3", ec=C[2])
    ax.plot([10.95, 11.4], [3.0, 3.0], color=INK2, lw=1); ax.text(11.5, 3.0, "service", va="center", fontsize=7)
    ax.add_patch(Rectangle((5.95, 1.35), 2.3, 3.3, fc="none", ec=C[7], ls="--", lw=1.1))
    ax.text(7.1, 5.0, "common mode β = 10 %:\nflood, fire, theft defeat both", ha="center", fontsize=6.5, color=C[7])
    ax.text(6.7, 0.55, "chain 0.999585 (218 min/yr); with β = 10 %: 0.999486 (271 min/yr)", ha="center", fontsize=6.8)
    save(fig, "fig_availability_rbd")

# 6. SoS map
if want("fig_sos_map"):
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    ax.set_xlim(0, 4); ax.set_ylim(0, 4)
    ax.set_xticks([0.5, 1.5, 2.5, 3.5]); ax.set_xticklabels(["directed", "acknowledged", "collaborative", "virtual"], fontsize=7)
    ax.set_yticks([0.6, 2.0, 3.4]); ax.set_yticklabels(["low", "medium", "high"], fontsize=7)
    ax.set_xlabel("managerial control (central → none)"); ax.set_ylabel("operational independence")
    pts = [(0.5, 0.9, "PON + RF overlay\n(Raman crosstalk)", C[2]), (0.8, 2.0, "transport + PHY adaptation\n(bufferbloat)", C[0]),
           (1.6, 2.7, "cellular + GNSS timing\n(common-mode failure)", C[6]), (1.55, 1.35, "CBRS, 6 GHz AFC\n(database sharing)", C[3]),
           (2.7, 3.45, "LEO + terminals + GEO\n(EPFD, refresh)", C[1]), (3.2, 2.2, "cable plant + in-home\nnetworks (interference)", C[7])]
    for x, y, t, col in pts:
        ax.plot([x], [y], "o", ms=7, color=col); ax.text(x + 0.07, y + 0.08, t, fontsize=6.4, va="bottom")
    ax.set_title("Systems of systems in this book", loc="left")
    fig.tight_layout(); save(fig, "fig_sos_map")

# 7. capstone timeline
if want("fig_capstone_timeline"):
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.set_xlim(2027, 2037.5); ax.set_ylim(-0.5, 4.6); ax.set_yticks([4, 3, 2, 1, 0])
    ax.set_yticklabels(["HFC states", "PON states", "timing", "coexistence", "certification"], fontsize=7)
    ax.grid(axis="y", visible=False)
    def seg(y, a, b, t, col):
        ax.add_patch(Rectangle((a, y - 0.3), b - a, 0.6, fc=col, alpha=0.85, ec="white"))
        ax.text((a + b) / 2, y, t, ha="center", va="center", fontsize=6.3, color="white")
    seg(4, 2027, 2028.6, "mid-split + DAA", C[0]); seg(4, 2028.6, 2031, "high split (F)", C[0]); seg(4, 2031, 2037.5, "1.8 GHz in dense nodes (H)", C[6])
    seg(3, 2027, 2028, "GPON", C[2]); seg(3, 2028, 2033, "GPON + XGS-PON (combo)", C[2]); seg(3, 2033, 2037.5, "XGS + 50G-PON (business)", C[5])
    seg(2, 2027, 2029, "single source", INK2); seg(2, 2029, 2037.5, "two grandmasters, diverse GNSS + terrestrial backup", C[3])
    seg(1, 2027.5, 2030.5, "MoCA survey + POE filters", C[1]); seg(1, 2030.5, 2037.5, "aero/GNSS leakage program to 1.8 GHz", C[1])
    for x in (2028.0, 2030.6, 2033.0):
        ax.plot([x], [0], "D", color=C[7], ms=6); ax.text(x, -0.38, "gate", ha="center", fontsize=6.3, color=C[7])
    for x, t in [(2028.98, "70 %"), (2029.58, "80 %"), (2030.11, "90 %")]:
        ax.axvline(x, color=C[7], ls=":", lw=1); ax.text(x, 4.45, t, ha="center", fontsize=6.4, color=C[7])
    ax.set_xlabel("year"); ax.set_title("Metro Cable, 2027–2037", loc="left")
    fig.tight_layout(); save(fig, "fig_capstone_timeline")
