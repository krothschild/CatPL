# %% [markdown]
# # Lab 12, part b: Classifying Impairments with Machine Learning
#
# Book chapter 13. The code below is generated from the book (`labs/lab12/part_b.py`); edit the book, not this notebook's code. Use this notebook to experiment: change a parameter, re-run, and compare with the expected output in `labs/expected/lab12_part_b.txt`.

# %%
# This part reuses the code of lab12/part_a.py; run it first.
exec(open('../labs/lab12/part_a.py', encoding='utf-8').read())

# %%
def decide(rx):
    return ideal[np.argmin(np.abs(rx[:, None] - ideal[None, :]), axis=1)]

def dd_dataset(kind_list, n_each=300, harsh=False):
    X, y = [], []
    for label, kind in enumerate(kind_list):
        for _ in range(n_each):
            tx, rx = make(kind)
            if harsh:                                   # push the impairment harder
                rx = tx + 2.0 * (rx - tx)
            X.append(features(decide(rx), rx)); y.append(label)
    return np.array(X), np.array(y)

Xd, yd = dd_dataset(CLASSES)
Xd_tr, Xd_te, yd_tr, yd_te = train_test_split(Xd, yd, test_size=0.3, random_state=0, stratify=yd)
clf_dd = RandomForestClassifier(n_estimators=200, random_state=0).fit(Xd_tr, yd_tr)
print("decision-directed accuracy:", round(accuracy_score(yd_te, clf_dd.predict(Xd_te)), 3))

Xh, yh = dd_dataset(CLASSES, n_each=100, harsh=True)
print("trained model on harsher impairments:", round(accuracy_score(yh, clf_dd.predict(Xh)), 3))
for kind_label, kind in enumerate(CLASSES):
    tx, rx = make(kind); rx = tx + 2.0 * (rx - tx)
    print(f"{kind:12s} symbol decision error rate: {np.mean(decide(rx) != tx):.3f}")
