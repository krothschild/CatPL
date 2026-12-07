# %% [markdown]
# # Lab 18, part b: Planning a Spectrum Transition
#
# Book chapter 27. The code below is generated from the book (`labs/lab18/part_b.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab18_part_b.txt`.

# %%
# This part reuses the code of lab18/part_a.py; run it first.
exec(open('../labs/lab18/part_a.py', encoding='utf-8').read())

# %%
life = {n: min(years_until(p95_ds, d - T_MAX_DS, g_ds), years_until(p95_us, u - T_MAX_US, g_us))
        for n, d, u in states}                # years until each state is exhausted
cost = {"C": 30, "D": 5, "E": 60, "F": 40, "G": 5, "H": 120}   # relative CapEx per state (illustrative)
field = {"C", "E", "F", "H"}          # states that need an outside-plant construction visit
MOBILIZE = 25                          # fixed cost of each outside-plant program
RATE = 0.08                            # discount rate
def plan_cost(steps):
    """steps: list of (deploy_year, [state letters], name of resulting state)."""
    rows, npv = [], 0.0
    for k, (t, letters, name) in enumerate(steps):
        c = sum(cost[s] for s in letters) + (MOBILIZE if field & set(letters) else 0)
        runway = max(life[name] - t, 0.1)   # years this state serves before it exhausts
        npv += c / (1 + RATE) ** t
        rows.append((name, t, c, runway, c / runway))
    return rows, npv
start = lambda n: max(life[n] - lead, 0.0)   # deploy the next state 'lead' years before n exhausts
incremental = [(0.0, ["C"], "C mid-split"), (start("C mid-split"), ["D"], "D MPEG-4 video"),
               (start("D MPEG-4 video"), ["E"], "E 1.2 GHz"), (start("E 1.2 GHz"), ["F"], "F high-split"),
               (start("F high-split"), ["G"], "G video to IP"), (start("G video to IP"), ["H"], "H 1.8 GHz, ultra-high")]
leapfrog = [(0.0, ["D", "E", "F"], "F high-split"),
            (start("F high-split"), ["G"], "G video to IP"), (start("G video to IP"), ["H"], "H 1.8 GHz, ultra-high")]
for label, plan in [("Incremental A-C-D-E-F-G-H", incremental), ("Leapfrog A-F-G-H", leapfrog)]:
    rows, npv = plan_cost(plan)
    print(label)
    for name, t, c, run, cpy in rows:
        print(f"  {name:24s} deploy {t:4.1f}  cost {c:5.0f}  runway {run:4.1f} y  cost/runway-year {cpy:6.1f}")
    print(f"  total {sum(r[2] for r in rows):.0f}, NPV at {RATE:.0%}: {npv:.1f}")
