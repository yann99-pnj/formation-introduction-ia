"""Apprendre par essais et récompenses : un robot, une grille, une falaise."""
import random
L, H = 12, 4; DEP, BUT = (0, 0), (11, 0); FAL = {(x, 0) for x in range(1, 11)}; ACT = ((0, 1), (1, 0), (0, -1), (-1, 0))
def pas(e, a, r, glisse=0.):
    if r.random() < glisse: a = r.randrange(4)
    p = (min(max(e[0] + ACT[a][0], 0), L - 1), min(max(e[1] + ACT[a][1], 0), H - 1)); return (DEP, -100, False) if p in FAL else (p, -1, p == BUT)
def choisir(Q, e, eps, r): return r.randrange(4) if r.random() < eps else max(range(4), key=lambda a: Q[e][a])
def apprendre(methode, tours=500, eps=.1, alpha=.5, gamma=1., graine=0):
    r = random.Random(graine); Q = {(x, y): [0.] * 4 for x in range(L) for y in range(H)}; G = []
    for _ in range(tours):
        e, fin, g = DEP, False, 0; a = choisir(Q, e, eps, r)
        while not fin:
            e2, rec, fin = pas(e, a, r); g += rec; a2 = choisir(Q, e2, eps, r)
            futur = 0 if fin else max(Q[e2]) if methode == "Q-learning" else Q[e2][a2]                  # le meilleur coup possible, ou celui qu'on jouera vraiment
            Q[e][a] += alpha * (rec + gamma * futur - Q[e][a]); e = e2; a = choisir(Q, e, eps, r) if methode == "Q-learning" else a2
        G.append(g)
    return Q, G
def chemin(Q):
    e, C = DEP, [DEP]
    while e != BUT and len(C) < 60: e = pas(e, max(range(4), key=lambda a: Q[e][a]), random.Random(0))[0]; C.append(e)
    return C
if __name__ == "__main__":
    for m in ("Q-learning", "SARSA"):
        R = [apprendre(m, graine=g) for g in range(30)]; f = lambda a, b: sum(sum(G[a:b]) / (b - a) for _, G in R) / 30; print(f"{m:11s} gain moyen : tours 1-20 {f(0, 20):6.0f}, 100-150 {f(100, 150):5.0f}, 400-500 {f(400, 500):5.0f}"); C = chemin(R[0][0]); print("\n".join("     " + "".join("D" if (x, y) == DEP else "B" if (x, y) == BUT else "▒" if (x, y) in FAL else "●" if (x, y) in C else "·" for x in range(L)) for y in range(H - 1, -1, -1))); print(f"     appris, sans plus rien essayer : {len(C) - 1} pas")
    print("et si l'on n'explore jamais ? bras à dix leviers, 1000 essais, 500 robots")
    for eps in (0, .01, .1, .5):
        r, s = random.Random(3), 0
        for _ in range(500):
            M = [r.gauss(0, 1) for _ in range(10)]; q, n, b = [0.] * 10, [0] * 10, max(range(10), key=lambda a: M[a]); ok = 0
            for t in range(1000):
                a = r.randrange(10) if r.random() < eps else max(range(10), key=lambda a: q[a]); n[a] += 1; q[a] += (M[a] + r.gauss(0, 1) - q[a]) / n[a]; ok += a == b
            s += ok / 1000
        print(f"  explore {100 * eps:4.0f} % du temps : tire le meilleur levier {100 * s / 500:.0f} % du temps")
