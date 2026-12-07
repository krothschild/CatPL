# %% [markdown]
# # Lab 12, part a: Classifying Impairments with Machine Learning
#
# Book chapter 13. The code below is generated from the book (`labs/lab12/part_a.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab12_part_a.txt`.

# %%
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, accuracy_score
rng = np.random.default_rng(8)

lv = np.arange(-7, 8, 2); ideal = (lv[:, None] + 1j * lv[None, :]).ravel()
ideal /= np.sqrt(np.mean(np.abs(ideal) ** 2))
CLASSES = ["noise", "phase_noise", "compression", "iq_skew", "interferer"]

def make(kind, n=200):
    tx = ideal[rng.integers(0, 64, n)]
    mer = rng.uniform(26, 36)
    awgn = lambda x, m: x + np.sqrt(10 ** (-m / 10) / 2) * (rng.normal(size=n) + 1j * rng.normal(size=n))
    if kind == "noise":       rx = awgn(tx, rng.uniform(22, 30))
    if kind == "phase_noise": rx = awgn(tx * np.exp(1j * rng.normal(0, rng.uniform(0.01, 0.04), n)), mer)
    if kind == "compression":
        k = rng.uniform(0.6, 0.95); r = np.abs(tx)
        rx = awgn(np.where(r > 1, tx * (1 + k * (r - 1)) / r, tx), mer)
    if kind == "iq_skew":     rx = awgn(tx.real + 1j * (tx.imag + rng.uniform(0.03, 0.15) * tx.real), mer)
    if kind == "interferer":
        f = rng.uniform(0.005, 0.05)
        rx = awgn(tx + rng.uniform(0.02, 0.07) * np.exp(2j * np.pi * f * np.arange(n)), mer)
    return tx, rx

def features(tx, rx):
    e = rx - tx; r = np.abs(tx)
    radial = np.real(e * np.conj(tx) / np.maximum(r, 1e-9))         # error along the radius
    tangential = np.imag(e * np.conj(tx) / np.maximum(r, 1e-9))     # error across the radius
    outer = r > np.percentile(r, 75)
    return [10 * np.log10(np.mean(r ** 2) / np.mean(np.abs(e) ** 2)),   # MER
            np.std(tangential) / np.std(radial),                       # phase-like vs amplitude-like
            np.mean(radial[outer]),                                     # outer points pulled in or out?
            np.corrcoef(tx.real, e.imag)[0, 1],                          # I/Q cross-coupling
            np.std(np.abs(e)) / np.mean(np.abs(e))]                      # ring-shaped (constant |e|) error?

X, y = [], []
for label, kind in enumerate(CLASSES):
    for _ in range(300):
        X.append(features(*make(kind))); y.append(label)
X, y = np.array(X), np.array(y)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
clf = RandomForestClassifier(n_estimators=200, random_state=0).fit(Xtr, ytr)
pred = clf.predict(Xte)
print("accuracy:", round(accuracy_score(yte, pred), 3))
print(confusion_matrix(yte, pred))
print("feature importance:", np.round(clf.feature_importances_, 3))
