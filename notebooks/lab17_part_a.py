# %% [markdown]
# # Lab 17, part a: Service-Group Capacity Planning
#
# Book chapter 26. The code below is generated from the book (`labs/lab17/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab17_part_a.txt`.

# %%
import numpy as np
rng = np.random.default_rng(16)

n_nodes = 400
C = 3.0                                   # payload capacity per service group (Gbit/s)
T_max = 1.1                               # 1 Gbit/s top tier plus 10 percent
growth = 0.25                             # annual busy-hour traffic growth
p95 = np.clip(rng.lognormal(np.log(1.4), 0.35, n_nodes), 0.2, 3.0)   # measured busy-hour P95 (Gbit/s)
util = p95 / C

def runway(p, cap, tmax=T_max, g=growth):
    limit = cap - tmax
    return np.where(p < limit, np.log(limit / p) / np.log(1 + g), 0.0)

print(f"nodes over 70%: {np.sum(util >= 0.7)}, over 80%: {np.sum(util >= 0.8)}, over 90%: {np.sum(util >= 0.9)}")

options = {
    "no action":                    (1.00, C),
    "2-way split (60/40)":          (0.60, C),
    "3-way split (40/36/24)":       (0.40, C),
    "add spectrum (+50%)":          (1.00, 1.5 * C),
    "2-way split + spectrum":       (0.60, 1.5 * C),
}
hot = p95[util >= 0.7]
print(f"\n{'option':28s} {'median runway (yr)':>18s} {'share >= 4 yr':>14s}")
for name, (share, cap) in options.items():
    r = runway(hot * share, cap)
    print(f"{name:28s} {np.median(r):18.1f} {np.mean(r >= 4):14.0%}")
