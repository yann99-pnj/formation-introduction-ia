"""Projet 3 : un robot apprend seul à livrer, à éviter l'eau et à recharger sa batterie."""
import random; from collections import deque
PLAN = ["#########", "#D..~...#", "#.#.~.#.#", "#.#...#C#", "#...#...#", "#B..~..A#", "#########"]; ACT = ((0, -1), (1, 0), (0, 1), (-1, 0)); CASE = {(x, y): c for y, l in enumerate(PLAN) for x, c in enumerate(l) if c != "#"}; LIEU = {c: p for p, c in CASE.items() if c in "ABCD"}; BMAX = 16
def pas(e, a, r, glisse=.1):
    """État : (position, colis chargé ?, batterie). Prendre en A, livrer en B, recharger en C."""
    p, col, bat = e; a = r.randrange(4) if r.random() < glisse else a; q = (p[0] + ACT[a][0], p[1] + ACT[a][1]); q = q if q in CASE else p; rec = -1 - 6 * (CASE[q] == "~"); bat -= 1
    if CASE[q] == "C": bat = BMAX
    if CASE[q] == "A" and not col: col = 1; rec += 10
    if CASE[q] == "B" and col: return (q, 0, bat), rec + 60, True
    return (q, col, bat), rec - (80 if bat <= 0 else 0), bat <= 0
def depart(r): return r.choice([p for p, c in CASE.items() if c in ".D"]), 0, r.randint(6, BMAX)
def etudier(tours, graine=0, eps0=1., alpha=.2, gamma=.97, suivi=None):
    r = random.Random(graine); Q = {}; q = lambda e: Q.setdefault(e, [0.] * 4)
    for t in range(tours):
        e, fin, n, eps = depart(r), False, 0, max(.05, eps0 * (1 - t / (.7 * tours)))
        while not fin and n < 100: a = r.randrange(4) if r.random() < eps else max(range(4), key=lambda k: q(e)[k]); e2, rec, fin = pas(e, a, r); q(e)[a] += alpha * (rec + (0 if fin else gamma * max(q(e2))) - q(e)[a]); e = e2; n += 1
    return Q
def noter(pol, n=3000, graine=99):
    r = random.Random(graine); ok = vide = pasn = eau = 0
    for _ in range(n):
        e, fin, k = depart(r), False, 0
        while not fin and k < 100: e, rec, fin = pas(e, pol(e, r), r); k += 1; eau += CASE[e[0]] == "~"
        l = fin and CASE[e[0]] == "B" and e[2] > 0; ok += l; vide += e[2] <= 0; pasn += k if l else 0
    return 100 * ok / n, 100 * vide / n, pasn / max(ok, 1), eau / n
def carte(cible):
    d, F = {LIEU[cible]: 0}, deque([LIEU[cible]])
    while F:
        p = F.popleft()
        for dx, dy in ACT:
            q = (p[0] + dx, p[1] + dy)
            if q in CASE and q not in d and CASE[q] != "~": d[q] = d[p] + 1; F.append(q)
    return d
dA, dB, dC = carte("A"), carte("B"), carte("C")
def regle(e, r):
    """Un programme écrit à la main : recharger si la batterie ne suffit pas pour finir, avec 4 de marge."""
    p, col, bat = e; reste = dB.get(p, 9) if col else dA.get(p, 9) + dB[LIEU["A"]]; d = dC if bat < reste + 4 and bat < BMAX and (CASE[p] != "C") else dB if col else dA; return min(range(4), key=lambda a: d.get((p[0] + ACT[a][0], p[1] + ACT[a][1]), 99))
def meilleure(gamma=.97, glisse=.1):
    """Quand on connaît les règles du monde, inutile d'essayer : on calcule la valeur de chaque état (itération de la valeur)."""
    class R:                                             # un faux hasard, pour poser les questions une à une
        def random(s): return 1.
        def randrange(s, n): return 0
    E = [(p, c, b) for p in CASE for c in (0, 1) for b in range(1, BMAX + 1)]; S = {e: [pas(e, a, R(), 0) for a in range(4)] for e in E}; V = dict.fromkeys(E, 0.)
    for _ in range(300):
        G = {e: [rec + (0 if fin else gamma * V[e2]) for e2, rec, fin in S[e]] for e in E}; V = {e: (1 - glisse) * max(g) + glisse * sum(g) / 4 for e, g in G.items()}
    return lambda e, r: max(range(4), key=lambda a: G[e][a])
if __name__ == "__main__":
    print("\n".join("   " + l for l in PLAN)); print("A : prendre, B : livrer, C : recharger, ~ : eau. Une fois sur dix, la roue glisse.\n"); print(f"{'':28s}{'livré':>8s}{'à plat':>9s}{'pas':>7s}{'eau':>7s}"); L = [("au hasard", lambda e, r: r.randrange(4)), ("programme écrit à la main", regle)]
    for t in (500, 3000, 20000, 100000): Q = etudier(t); L.append((f"appris en {t} livraisons", lambda e, r, Q=Q: max(range(4), key=lambda k: Q.get(e, [0] * 4)[k])))
    L.append(("calculé, règles connues", meilleure()))
    for n, p in L: o, v, k, w = noter(p); print(f"{n:28s}{o:6.0f} %{v:7.0f} %{k:7.1f}{w:7.2f}")
    print(f"états rencontrés : {len(Q)}")
    for b in (4, 7, 12): a = max(range(4), key=lambda k: Q.get((LIEU["A"], 1, b), [0] * 4)[k]); print(f"  en A, chargé, batterie {b:2d} : va vers {('le haut, où est le chargeur', 'la droite', 'le bas', 'la gauche, vers B')[a]}")
