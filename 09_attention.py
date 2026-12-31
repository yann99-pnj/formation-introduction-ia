"""L'attention, apprise de zéro : retrouver dans la phrase le mot qui compte."""
import numpy as np
r = np.random.default_rng(0); NOMS, COUL, D, M = 12, 6, 8, 5                        # « A est rouge, F est bleu, … quelle est la couleur de F ? »
def lot(n): k = np.array([r.permutation(NOMS)[:M] for _ in range(n)]); v = r.integers(0, COUL, (n, M)); i = r.integers(0, M, n); return k, v, i, k[np.arange(n), i], v[np.arange(n), i]
def avant(K, Q, k, v, q): s = np.einsum("nmd,nd->nm", K[k], Q[q]) / np.sqrt(D); a = np.exp(s - s.max(1, keepdims=True)); a /= a.sum(1, keepdims=True); p = np.zeros((len(k), COUL)); np.add.at(p, (np.arange(len(k))[:, None], v), a); return a, p
def note(K, Q, n=4000): k, v, i, q, y = lot(n); a, p = avant(K, Q, k, v, q); return (p.argmax(1) == y).mean(), a[np.arange(n), i].mean()
K, Q = r.normal(0, .1, (NOMS, D)), r.normal(0, .1, (NOMS, D)); print("exemples vus   bonnes réponses   attention portée au bon mot")
for t in range(1501):
    if t in (0, 100, 300, 600, 1500): a, b = note(K, Q); print(f"{64 * t:12d}{100 * a:15.0f} %{100 * b:22.0f} %")
    k, v, i, q, y = lot(64); a, p = avant(K, Q, k, v, q); py = p[np.arange(64), y][:, None] + 1e-9; g = (a - a * (v == y[:, None]) / py) / 64 / np.sqrt(D)      # dérivée de l'erreur par rapport à chaque note
    gK, gQ = np.zeros_like(K), np.zeros_like(Q); np.add.at(gK, k, g[..., None] * Q[q][:, None]); np.add.at(gQ, q, np.einsum("nm,nmd->nd", g, K[k])); K -= 8 * gK; Q -= 8 * gQ
k, v, i, q, y = lot(1); a, _ = avant(K, Q, k, v, q); C = ["rouge", "bleu", "vert", "jaune", "noir", "blanc"]; print("\n" + ", ".join(f"{chr(65 + n)} est {C[c]}" for n, c in zip(k[0], v[0])) + f". Couleur de {chr(65 + q[0])} ?"); [print(f"   {chr(65 + n)} {C[c]:6s} {'█' * int(30 * w)} {100 * w:.0f} %") for n, c, w in zip(k[0], v[0], a[0])]
