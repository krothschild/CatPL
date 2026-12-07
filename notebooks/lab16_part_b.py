# %% [markdown]
# # Lab 16, part b: Coexistence Budgets and PON Transition Paths
#
# Book chapter 25. The code below is generated from the book (`labs/lab16/part_b.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab16_part_b.txt`.

# %%
# Part B: comparing PON transition paths on one deployed ODN (illustrative relative costs)
RATE = 0.08            # discount rate
paths = {
    # each step: (year, description, cost units)
    "GPON -> XGS-PON -> 50G-PON (coexist each step)": [
        (0, "coexistence element or combo optics + XGS-PON port", 30),
        (0, "XGS-PON ONTs for upgrading customers (40 of 64)", 40),
        (4, "retire GPON; remaining ONT swaps (24)", 24),
        (6, "50G-PON port (upstream option compatible with XGS-PON)", 45),
        (6, "50G-PON ONTs for top tiers (16)", 32)],
    "GPON -> 50G-PON leapfrog at year 3": [
        (3, "50G-PON port + coexistence with GPON", 50),
        (3, "50G-PON ONTs for upgrading customers (40)", 80),
        (5, "retire GPON; remaining ONT swaps (24)", 48)],
    "10G-EPON -> XGS-PON flash cutover (same wavelengths)": [
        (2, "XGS-PON port", 25),
        (2, "all 64 ONTs swapped in one window, crews and overtime", 64 + 30),
        (2, "back-office: DPoE to ITU management mediation", 20)],
    "10G-EPON -> XGS-PON by segmentation (spare fiber)": [
        (2, "XGS-PON port + new splitter on spare fiber", 35),
        (2, "move customers in batches; ONT swaps (64)", 64),
        (2, "back-office: DPoE to ITU management mediation", 20)],
    "10G-EPON -> 50G-PON leapfrog (non-overlapping wavelengths)": [
        (4, "50G-PON port + coexistence element", 50),
        (4, "50G-PON ONTs, migrate gradually (64)", 128),
        (4, "back-office: DPoE to ITU management mediation", 20)],
}
for name, steps in paths.items():
    total = sum(c for _, _, c in steps)
    npv = sum(c / (1 + RATE) ** t for t, _, c in steps)
    print(f"{name}\n   total {total:4d}   NPV {npv:6.1f}")
