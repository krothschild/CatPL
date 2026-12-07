# %% [markdown]
# # Lab 5, part a: Interleaving Against Burst Errors
#
# Book chapter 6. The code below is generated from the book (`labs/lab05/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab05_part_a.txt`.

# %%
import numpy as np
rng = np.random.default_rng(3)

def encode(data):            # repetition code: each symbol sent 3 times in a row
    return np.repeat(data, 3)

def decode(rx):              # majority vote per group of 3
    g = rx.reshape(-1, 3)
    out = []
    for a, b, c in g:
        out.append(a if a == b or a == c else b)
    return np.array(out)

def interleave(x, rows, cols):
    return x.reshape(rows, cols).T.ravel()        # write by rows, read by columns

def deinterleave(x, rows, cols):
    return x.reshape(cols, rows).T.ravel()

def burst(x, start, length):
    y = x.copy(); y[start:start + length] = rng.integers(0, 256, length); return y

data = rng.integers(0, 256, 64)
coded = encode(data)                               # 192 symbols
for L in (1, 2, 3, 6, 12, 24, 64, 65, 96):
    plain = decode(burst(coded, 50, L))
    tx = interleave(coded, 64, 3)                  # 64 rows (one codeword each) x 3 columns
    rx = deinterleave(burst(tx, 50, L), 64, 3)
    inter = decode(rx)
    print(f"burst {L:2d}: errors without interleaving {np.sum(plain != data):2d}, "
          f"with interleaving {np.sum(inter != data):2d}")
