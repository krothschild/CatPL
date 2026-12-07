"""Additional figures for the single-volume edition."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import pi, erf, sqrt

OUT = os.path.dirname(os.path.abspath(__file__))
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2, GRID = "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 1.8, "savefig.dpi": 220,
                     "savefig.bbox": "tight", "axes.titlesize": 9.5, "axes.titleweight": "bold", "legend.frameon": False})
rng = np.random.default_rng(11)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".png")); plt.close(fig)


def rc(t, a=0.35):
    t = np.asarray(t, float)
    out = np.sinc(t) * np.cos(pi * a * t) / (1 - (2 * a * t) ** 2 + 1e-12)
    out[np.isclose(np.abs(2 * a * t), 1)] = np.pi / 4 * np.sinc(1 / (2 * a))
    return out


# 1. Nyquist sinc pulse train
fig, ax = plt.subplots(figsize=(6.0, 2.8))
t = np.linspace(-3, 9, 2400); syms = [1, -1, 1, 1, -1, 1, -1]
total = np.zeros_like(t)
for k, s in enumerate(syms):
    p = s * np.sinc(t - k); total += p
    ax.plot(t, p, color=C[k % 3], lw=1, alpha=0.55)
ax.plot(t, total, color=INK, lw=2, label="sum (transmitted signal)")
ax.plot(range(len(syms)), syms, "o", color=C[7], ms=6, label="sampling instants")
for k in range(len(syms)): ax.axvline(k, color=GRID, lw=0.8, ls=":")
ax.set_xlabel("time (symbol periods)"); ax.set_yticks([-1, 0, 1]); ax.legend(loc="upper right", fontsize=7)
ax.set_title("Each pulse is zero at every other pulse's sampling instant")
save(fig, "fig_sinc_train")


# 2. Eye diagrams: clean vs degraded
def eye(ax, isi=0.0, jitter=0.0, noise=0.0, title=""):
    sps = 32; n = 400; a = 0.35
    syms = rng.choice([-1, 1], n)
    tt = np.arange(-6 * sps, 6 * sps) / sps
    h = rc(tt, a)
    if isi:
        h = h + isi * rc(tt - 0.6, a)
    up = np.zeros(n * sps); up[::sps] = syms
    x = np.convolve(up, h, mode="same")
    x += noise * rng.normal(size=x.size)
    for k in range(20, n - 20):
        off = int(round(jitter * sps * rng.normal()))
        seg = x[k * sps - sps + off: k * sps + sps + off]
        ax.plot(np.linspace(-1, 1, seg.size), seg, color=C[0], lw=0.5, alpha=0.25)
    ax.set_title(title); ax.set_xticks([-1, 0, 1]); ax.set_xticklabels(["−T", "0", "+T"]); ax.set_yticks([])
    ax.set_ylim(-2.2, 2.2)

fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.5))
eye(axs[0], title="Clean: wide-open eye")
eye(axs[1], isi=0.45, noise=0.06, title="ISI + noise: eye closes")
eye(axs[2], jitter=0.08, noise=0.03, title="Timing jitter: eye narrows")
save(fig, "fig_eye")

# 3. Line codes
bits = [0, 1, 1, 0, 1, 0, 0, 0, 1, 1]
n = len(bits); sps = 100; tt = np.arange(n * sps) / sps


def wave(levels):
    return np.repeat(levels, sps)

nrz = wave([1 if b else -1 for b in bits])
lvl, nrzi = 1, []
for b in bits:
    if b: lvl = -lvl
    nrzi.append(lvl)
nrzi = wave(nrzi)
man = np.concatenate([np.r_[np.full(sps // 2, -1 if b else 1), np.full(sps // 2, 1 if b else -1)] for b in bits])
lv, dm = 1, []
for b in bits:
    if not b: lv = -lv           # transition at start for 0
    first = lv; lv = -lv          # mid-bit transition always
    dm.append(np.r_[np.full(sps // 2, first), np.full(sps // 2, lv)])
dm = np.concatenate(dm)
seq = [0, 1, 0, -1]; idx = 0; mlt = []
for b in bits:
    if b: idx = (idx + 1) % 4
    mlt.append(seq[idx])
mlt = wave(mlt)
pam4 = np.repeat([-1, 3, 3, -3, 1], 2 * sps)   # Gray map 00→-3, 01→-1, 11→+1, 10→+3
rows = [("NRZ", nrz), ("NRZI", nrzi), ("Manchester", man), ("Diff. Manchester", dm), ("MLT-3", mlt), ("PAM-4 (2 bits/sym)", pam4 / 3)]
fig, axs = plt.subplots(len(rows), 1, figsize=(6.2, 5.0), sharex=True)
for ax, (name, y) in zip(axs, rows):
    ax.step(tt, y, where="post", color=C[0], lw=1.4); ax.set_ylim(-1.5, 1.5); ax.set_yticks([])
    ax.set_ylabel(name, rotation=0, ha="right", va="center", fontsize=8)
    for k in range(n + 1): ax.axvline(k, color=GRID, lw=0.6)
    ax.grid(False)
axs[0].set_title("Bits: " + " ".join(map(str, bits)))
axs[-1].set_xticks(np.arange(n) + 0.5); axs[-1].set_xticklabels(bits)
save(fig, "fig_linecodes")

# 4. Baseline wander
fig, axs = plt.subplots(2, 1, figsize=(6.0, 3.2), sharex=True)
b = np.r_[rng.choice([-1, 1], 20), np.ones(40), rng.choice([-1, 1], 20)]
x = np.repeat(b, 20).astype(float)
alpha = 0.985; y = np.zeros_like(x); prev_x = 0; prev_y = 0
for i, v in enumerate(x):
    prev_y = alpha * (prev_y + v - prev_x); prev_x = v; y[i] = prev_y
axs[0].plot(x, color=C[0], lw=1); axs[0].set_title("Transmitted NRZ with a long run of ones"); axs[0].set_yticks([])
axs[1].plot(y, color=C[1], lw=1); axs[1].axhline(0, color=INK2, lw=0.8, ls="--")
axs[1].set_title("After AC coupling: the baseline droops and the decision threshold is lost"); axs[1].set_yticks([])
axs[1].set_xticks([])
save(fig, "fig_baseline_wander")

# 5. FMCW chirps and beat
fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.7), gridspec_kw=dict(wspace=0.45))
T = 1.0; tt = np.linspace(0, 3 * T, 900)
f_tx = (tt % T) / T
tau = 0.15
f_rx = ((tt - tau) % T) / T
axs[0].plot(tt, f_tx, color=C[0], label="transmitted chirp")
axs[0].plot(tt, f_rx, color=C[1], label="echo (delay τ)")
axs[0].annotate("", xy=(1.5 + tau, 0.5), xytext=(1.5, 0.5), arrowprops=dict(arrowstyle="<->", color=INK))
axs[0].text(1.5, 0.56, "τ", fontsize=9); axs[0].set_xlabel("time"); axs[0].set_ylabel("frequency")
axs[0].legend(fontsize=6.5, loc="lower right", framealpha=0.9, frameon=True); axs[0].set_title("Beat frequency f_b = S·τ ∝ range")
# range-Doppler map
R = np.zeros((64, 128))
for (r, v, a) in [(30, 70, 1.0), (80, 50, 0.6), (100, 90, 0.4)]:
    yy, xx = np.mgrid[0:64, 0:128]
    R += a * np.exp(-((xx - r) ** 2 / 6 + (yy - (v - 32)) ** 2 / 3))
R += 0.03 * rng.random(R.shape)
axs[1].imshow(R, aspect="auto", origin="lower", cmap="Blues", extent=[0, 60, -10, 10])
axs[1].set_xlabel("range (m)  ← range FFT"); axs[1].set_ylabel("velocity (m/s)  ← Doppler FFT")
axs[1].set_title("Range-Doppler map (2D FFT)"); axs[1].grid(False)
save(fig, "fig_fmcw")

# 6. Latency vs bandwidth plane
fig, ax = plt.subplots(figsize=(6.0, 3.8))
apps = [("Tactile Internet", 1, 3, 1, 10), ("Autonomous driving", 3, 10, 5, 100), ("Cloud gaming", 10, 50, 15, 100),
        ("Video conferencing", 50, 150, 1, 10), ("Web browsing", 100, 1000, 1, 50), ("4K/8K\nstreaming", 300, 900, 25, 100),
        ("Cloud backup, large uploads,\nsoftware downloads", 1000, 10000, 100, 10000)]
for k, (n_, l0, l1, b0, b1) in enumerate(apps):
    ax.add_patch(plt.Rectangle((b0, l0), b1 - b0, l1 - l0, color=C[k % 8], alpha=0.25))
    ax.text(np.sqrt(b0 * b1), np.sqrt(l0 * l1), n_, ha="center", va="center", fontsize=7)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(0.1, 10000); ax.set_ylim(1, 10000)
ax.set_xlabel("bandwidth needed (Mbps)"); ax.set_ylabel("latency tolerated (ms)")
ax.set_title("Applications on the latency–bandwidth plane (illustrative)")
save(fig, "fig_latency_bandwidth")

# 7. Headroom: P95 capacity vs channel capacity
fig, ax = plt.subplots(figsize=(6.0, 3.0))
Cap = np.linspace(1.5, 6, 200); T = 1.1
ax.plot(Cap, Cap - T, color=C[0], label="usable P95 headroom  C − T$_{max}$")
ax.plot(Cap, Cap, color=INK2, ls="--", label="raw capacity C")
for c0 in (3.9,):
    ax.annotate("", xy=(c0 * 1.125, c0 * 1.125 - T), xytext=(c0, c0 - T), arrowprops=dict(arrowstyle="->", color=C[1]))
    ax.text(c0 + 0.05, c0 - T - 0.6, "+12.5% capacity\n→ +17.4% headroom", fontsize=7, color=C[1])
ax.set_xlabel("shared capacity C (Gbps)"); ax.set_ylabel("Gbps"); ax.legend(fontsize=7)
ax.set_title("A fixed top tier makes added capacity worth more in headroom")
save(fig, "fig_headroom")

# 8. Node utilization distribution and triggers
fig, ax = plt.subplots(figsize=(6.0, 2.9))
u = np.clip(rng.normal(56, 13, 5000), 0, 100)
ax.hist(u, bins=50, color=C[0], alpha=0.8)
for v, lab, c in [(70, "70% plan", C[3]), (80, "80% congested", C[1]), (90, "90% heavy", C[7])]:
    ax.axvline(v, color=c, lw=1.6); ax.text(v + 0.5, ax.get_ylim()[1] * 0.85, lab, fontsize=7, color=c, rotation=90, va="top")
ax.set_xlabel("busy-hour P95 utilization of service group (%)"); ax.set_ylabel("number of nodes")
ax.set_title("Utilization across a footprint (illustrative): plan where the tail crosses 70%")
save(fig, "fig_util_dist")

# 9. Generic transition states (HFC)
fig, ax = plt.subplots(figsize=(6.8, 4.2))
states = [("A  Sub-split, 1 GHz", [(5, 42, "u"), (54, 600, "v"), (600, 1002, "d")]),
          ("B  Clear 54–108 MHz", [(5, 42, "u"), (108, 600, "v"), (600, 1002, "d")]),
          ("C  Mid-split 85 MHz", [(5, 85, "u"), (108, 600, "v"), (600, 1002, "d")]),
          ("D  Video codec migration", [(5, 85, "u"), (108, 400, "v"), (400, 1002, "d")]),
          ("E  1.2 GHz CPE/plant", [(5, 85, "u"), (108, 400, "v"), (400, 1218, "d")]),
          ("F  High-split 204 MHz", [(5, 204, "u"), (258, 400, "v"), (400, 1218, "d")]),
          ("G  Video to IP, all-DOCSIS", [(5, 204, "u"), (258, 1218, "d")]),
          ("H  1.8 GHz, ultra-high split", [(5, 396, "u"), (492, 1794, "d")])]
col = {"u": C[1], "d": C[0], "v": C[3]}
for i, (n_, segs) in enumerate(states[::-1]):
    for a, b2, k in segs:
        ax.barh(i, b2 - a, left=a, color=col[k], height=0.62, edgecolor="white", linewidth=1.5)
ax.set_yticks(range(len(states))); ax.set_yticklabels([s[0] for s in states[::-1]], fontsize=8)
ax.set_xlabel("frequency (MHz)"); ax.grid(axis="y", visible=False); ax.set_xlim(0, 1850)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=col["u"], label="upstream"), Patch(color=col["v"], label="broadcast video / control"),
                   Patch(color=col["d"], label="DOCSIS downstream")], ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.12), fontsize=7)
save(fig, "fig_transition_states")

# 10. Certification framework
fig, ax = plt.subplots(figsize=(6.4, 1.9)); ax.axis("off")
steps = ["1. Office\ntrials", "2. Field\ntrials", "3. Ramp\nto scale", "4. Certified with\nearly-life warranty"]
for i, s in enumerate(steps):
    ax.add_patch(plt.Rectangle((i * 1.6, 0.2), 1.35, 0.7, color=C[0], alpha=0.15 + 0.2 * i))
    ax.text(i * 1.6 + 0.675, 0.55, s, ha="center", va="center", fontsize=8)
    if i < 3: ax.annotate("", xy=(i * 1.6 + 1.58, 0.55), xytext=(i * 1.6 + 1.37, 0.55), arrowprops=dict(arrowstyle="->"))
ax.text(0, 0.02, "Technology readiness  →", fontsize=7, color=C[1]); ax.text(3.6, 0.02, "←  Operational readiness", fontsize=7, color=C[2])
ax.set_xlim(-0.1, 6.4); ax.set_ylim(0, 1)
save(fig, "fig_certification")

# 11. Friis cascade illustration (bar of noise contributions)
fig, ax = plt.subplots(figsize=(5.8, 2.6))
stages = [("LNA\nNF 1 dB, G 20 dB", 1, 20), ("Mixer\nNF 10 dB, G 0 dB", 10, 0), ("IF amp\nNF 6 dB, G 20 dB", 6, 20)]
F = [10 ** (s[1] / 10) for s in stages]; G = [10 ** (s[2] / 10) for s in stages]
contrib = [F[0], (F[1] - 1) / G[0], (F[2] - 1) / (G[0] * G[1])]
ax.bar(range(3), contrib, color=[C[0], C[1], C[2]], width=0.55)
for i, v in enumerate(contrib): ax.text(i, v + 0.03, f"{v:.3f}", ha="center", fontsize=8)
ax.set_xticks(range(3)); ax.set_xticklabels([s[0] for s in stages], fontsize=7)
ax.set_ylabel("contribution to F$_{total}$"); ax.set_title(f"Cascaded noise factor = {sum(contrib):.3f} (NF = {10*np.log10(sum(contrib)):.2f} dB)")
save(fig, "fig_friis")
print("ok")
