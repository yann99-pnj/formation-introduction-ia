import numpy as np; from groupes import kmoyennes, dbscan, melange, silhouette, accord
r = np.random.default_rng(1)
def boules(): return np.concatenate([r.normal(c, .5, (80, 2)) for c in ((0, 0), (4, 0), (2, 3.5))]), np.repeat([0, 1, 2], 80)
def allonges(): return np.concatenate([r.normal(0, 1, (120, 2)) * [3, .35] + [0, 1.3 * k] for k in range(2)]) @ np.array([[.8, .6], [-.6, .8]]), np.repeat([0, 1], 120)
def lunes(): t = r.uniform(0, np.pi, 240); y = np.repeat([0, 1], 120); return np.where(y[:, None] == 0, np.c_[np.cos(t), np.sin(t)], np.c_[1 - np.cos(t), .45 - np.sin(t)]) * 2 + r.normal(0, .13, (240, 2)), y
print("accord avec les vrais groupes (1 = parfait, 0 = hasard)"); print(f"{'':24s}{'k-moyennes':>12s}{'gaussiennes':>13s}{'DBSCAN':>9s}")
for n, f, k, e in (("boules séparées", boules, 3, .6), ("groupes allongés", allonges, 2, .7), ("croissants", lunes, 2, .5)): X, y = f(); print(f"{n:24s}{accord(y, kmoyennes(X, k, r)[1]):12.2f}{accord(y, melange(X, k, r)[0].argmax(1)):13.2f}{accord(y, dbscan(X, e, 5)):9.2f}")
X, y = boules(); print("\ncombien de groupes ? (boules)     inertie   silhouette   BIC des gaussiennes")
for k in range(2, 7): i, g, _ = kmoyennes(X, k, r); _, v, p = melange(X, k, r); print(f"  k = {k}{i:33.0f}{silhouette(X, g):12.2f}{p * np.log(len(X)) - 2 * v:16.0f}")
