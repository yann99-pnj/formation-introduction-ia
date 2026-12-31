"""Trois façons de former des groupes sans étiquettes, écrites à la main."""
import numpy as np
def kmoyennes(X, k, r, essais=10):
    best = None
    for _ in range(essais):
        C = [X[r.integers(len(X))]]
        while len(C) < k: d = np.min([((X - c) ** 2).sum(1) for c in C], 0); C.append(X[r.choice(len(X), p=d / d.sum())])      # départs éloignés les uns des autres
        C = np.array(C)
        for _ in range(100):
            g = ((X[:, None] - C) ** 2).sum(-1).argmin(1); N = np.array([X[g == j].mean(0) if (g == j).any() else C[j] for j in range(k)])
            if np.allclose(N, C): break
            C = N
        i = ((X - C[g]) ** 2).sum()
        if best is None or i < best[0]: best = i, g, C
    return best
def dbscan(X, eps, m):
    """Un point entouré de m voisins fait grandir son groupe. Les isolés restent dehors (-1)."""
    V = [np.where(((X - x) ** 2).sum(1) <= eps ** 2)[0] for x in X]; g = np.full(len(X), -1); k = 0
    for i in range(len(X)):
        if g[i] >= 0 or len(V[i]) < m: continue
        pile = [i]; g[i] = k
        while pile:
            for j in V[pile.pop()]:
                if g[j] < 0: g[j] = k; pile += [j] if len(V[j]) >= m else []
        k += 1
    return g
def melange(X, k, r, tours=200, essais=12):
    """Mélange de gaussiennes, par l'algorithme EM. Rend une appartenance en probabilité."""
    n, d = X.shape; best = None
    for e in range(essais):                              # plusieurs départs : EM s'arrête au sommet le plus proche
        g = kmoyennes(X, k, r, 3)[1] if e == 0 else ((X[:, None] - X[r.choice(n, k, False)]) ** 2 @ np.exp(r.normal(0, 1.5, d))).argmin(1); R = np.eye(k)[g]; av = -np.inf
        for _ in range(tours):
            N = R.sum(0) + 1e-9; pi = N / n; mu = R.T @ X / N[:, None]; L = np.zeros((n, k))
            for j in range(k): D = X - mu[j]; S = (R[:, j, None] * D).T @ D / N[j] + 1e-3 * np.eye(d); L[:, j] = np.log(pi[j]) - .5 * (np.linalg.slogdet(S)[1] + d * np.log(2 * np.pi) + (D @ np.linalg.inv(S) * D).sum(1))      # M : recalculer les cloches
            m = L.max(1, keepdims=True); t = m[:, 0] + np.log(np.exp(L - m).sum(1)); R = np.exp(L - t[:, None]); v = t.sum()                                        # E : qui appartient à qui ?
            if v - av < 1e-7 * abs(v): break
            av = v
        if best is None or v > best[1]: best = R, v
    return *best, k * (1 + d + d * (d + 1) / 2) - 1
def silhouette(X, g):
    D = np.sqrt(((X[:, None] - X) ** 2).sum(-1)); s = []
    for i in range(len(X)):
        m = g == g[i]
        if m.sum() < 2: s.append(0); continue
        a = D[i, m].sum() / (m.sum() - 1); b = min(D[i, g == j].mean() for j in set(g) - {g[i], -1}); s.append((b - a) / max(a, b))
    return np.mean(s)
def accord(a, b):
    """Indice de Rand ajusté : 1 = mêmes groupes, 0 = pas mieux que le hasard."""
    c2 = lambda x: (x * (x - 1) / 2).sum(); T = np.array([[np.sum((a == i) & (b == j)) for j in set(b)] for i in set(a)], float); s, u, v, n = c2(T), c2(T.sum(1)), c2(T.sum(0)), len(a) * (len(a) - 1) / 2; e = u * v / n; return (s - e) / ((u + v) / 2 - e)
