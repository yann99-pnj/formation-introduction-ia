"""Projet 2 : découvrir des activités dans des mesures de mouvement, sans aucune étiquette."""
import numpy as np; from groupes import kmoyennes, dbscan, melange, silhouette, accord
r = np.random.default_rng(2); FE, N = 50, 128; NOMS = ["assis", "debout", "marche", "escalier", "course"]
def fenetre(a, p):
    """2,56 s d'accéléromètre (g) simulées. p : une personne, avec sa cadence et sa façon de porter le téléphone."""
    t = np.arange(N) / FE; ph = r.uniform(0, 6.28); cad, amp, pen = p; g = np.array([.95, .25, .15]) if a == 0 else np.array([.12, .97, .1]); g = g + pen; X = np.tile(g / np.linalg.norm(g), (N, 1))
    if a >= 2: f, A = [(1.9, .28), (1.5, .36), (2.8, .95)][a - 2]; f *= cad; A *= amp; s = np.sin(2 * np.pi * f * t + ph); X = X + A * np.c_[.45 * np.sin(np.pi * f * t + ph), s + .35 * np.sin(4 * np.pi * f * t + 2 * ph), (.8 if a == 3 else .35) * np.cos(2 * np.pi * f * t + ph)]
    return X + r.normal(0, .02 if a < 2 else .06, (N, 3))
def resumer(X): m, s = X.mean(0), X.std(0); y = np.linalg.norm(X, axis=1); F = np.abs(np.fft.rfft(y - y.mean())) ** 2; f = np.fft.rfftfreq(N, 1 / FE); E = F.sum() + 1e-9; return [*m, *np.log(s + .01), np.log(y.std() + .01), (f * F).sum() / E if y.std() > .05 else 0, F[1:].max() / E if y.std() > .05 else 0, np.log(np.abs(np.diff(X, axis=0)).mean() + .01)]
gens = [(r.normal(1, .06), r.normal(1, .12), r.normal(0, .06, 3)) for _ in range(12)]; Y = np.repeat(np.arange(5), 120); P = np.tile(np.arange(12), 50); X = np.array([resumer(fenetre(a, gens[p])) for a, p in zip(Y, P)])
Z = (X - X.mean(0)) / X.std(0); U, S, Vt = np.linalg.svd(Z, full_matrices=False); v = S ** 2 / (S ** 2).sum(); d = int(np.searchsorted(np.cumsum(v), .95)) + 1; W = Z @ Vt[:d].T; print(f"{len(Z)} fenêtres, {Z.shape[1]} grandeurs ; {d} axes gardent {100 * v[:d].sum():.0f} % de l'information (les deux premiers : {100 * v[:2].sum():.0f} %)")
print("  k   silhouette   BIC"); B = {}
for k in range(2, 9): i, g, _ = kmoyennes(W, k, r); R, l, p = melange(W, k, r); B[k] = p * np.log(len(W)) - 2 * l; print(f"  {k}{silhouette(W, g):10.2f}{B[k]:11.0f}")
print("la silhouette et le BIC ne donnent pas forcément le même nombre : aucun ne connaît tes activités\n")
A = {"k-moyennes (5)": kmoyennes(W, 5, r)[1], "gaussiennes (5)": melange(W, 5, r)[0].argmax(1)}
dist = np.sort(np.sqrt(((W[:, None] - W) ** 2).sum(-1)), 1)[:, 8]; eps = np.percentile(dist, 90); A[f"DBSCAN (rayon {eps:.2f})"] = dbscan(W, eps, 8)
for n, g in A.items(): print(f"{n:24s} {len(set(g) - {-1})} groupes, {np.mean(g == -1) * 100:3.0f} % hors groupe, accord avec la vérité {accord(Y, g):.2f}")
g = A["gaussiennes (5)"]; print("\nque contient chaque groupe ?  " + "".join(f"{n:>10s}" for n in NOMS))
for j in range(5): print(f"   groupe {j + 1}                   " + "".join(f"{np.sum((g == j) & (Y == a)):10d}" for a in range(5)))
