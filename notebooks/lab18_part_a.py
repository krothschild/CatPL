# %% [markdown]
# # Lab 18, part a: Planning a Spectrum Transition
#
# Book chapter 27. The code below is generated from the book (`labs/lab18/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab18_part_a.txt`.

# %%
import numpy as np

T_MAX_DS, T_MAX_US = 1.1, 0.055        # 1 Gbit/s and 50 Mbit/s tiers, plus 10 percent (Gbit/s)
states = [  # name, downstream payload, upstream payload (Gbit/s, illustrative)
    ("A sub-split 1 GHz",        2.9, 0.10),
    ("C mid-split",              2.9, 0.50),
    ("D MPEG-4 video",           4.7, 0.50),
    ("E 1.2 GHz",                6.5, 0.50),
    ("F high-split",             6.5, 1.50),
    ("G video to IP",            8.5, 1.50),
    ("H 1.8 GHz, ultra-high",   11.5, 3.20),
]
p95_ds, p95_us = 1.4, 0.06             # today's busy-hour P95 (Gbit/s)
g_ds, g_us = 0.22, 0.30                # annual growth
lead = 0.75                            # years needed to deploy a state

def years_until(p, limit, g):
    return 0.0 if p >= limit else np.log(limit / p) / np.log(1 + g)

t_prev = 0.0
print(f"{'state':24s} {'DS exhausts':>11s} {'US exhausts':>11s} {'lasts until':>11s} {'start next by':>13s}")
for name, cds, cus in states:
    t_ds = years_until(p95_ds, cds - T_MAX_DS, g_ds)
    t_us = years_until(p95_us, cus - T_MAX_US, g_us)
    t_end = min(t_ds, t_us)
    print(f"{name:24s} {t_ds:11.1f} {t_us:11.1f} {t_end:11.1f} {max(t_end - lead, 0):13.1f}")
