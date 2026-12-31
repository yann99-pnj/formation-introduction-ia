"""Le taquin 3 x 3 : quatre façons de chercher une solution."""
import heapq, random; from collections import deque
BUT = (1, 2, 3, 4, 5, 6, 7, 8, 0); VOIS = [[j for j in (i - 3, i + 3, i - 1 if i % 3 else -1, i + 1 if i % 3 < 2 else -1) if 0 <= j < 9] for i in range(9)]
def suivants(e):
    v = e.index(0)
    for j in VOIS[v]: l = list(e); l[v], l[j] = l[j], 0; yield tuple(l)
mal_places = lambda e: sum(x and x != b for x, b in zip(e, BUT))
distance = lambda e: sum(abs(i // 3 - (x - 1) // 3) + abs(i % 3 - (x - 1) % 3) for i, x in enumerate(e) if x)      # chaque case, à vol d'oiseau
def largeur(d):
    vu, F, n = {d: 0}, deque([d]), 0
    while F:
        e = F.popleft(); n += 1
        if e == BUT: return vu[e], n
        for s in suivants(e):
            if s not in vu: vu[s] = vu[e] + 1; F.append(s)
def etoile(d, h, poids=1.):
    """Toujours ouvrir l'état dont (chemin fait + chemin estimé) est le plus petit."""
    g, T, ferme, n = {d: 0}, [(poids * h(d), 0, d)], set(), 0
    while T:
        _, m, e = heapq.heappop(T)
        if e in ferme: continue
        ferme.add(e); n += 1
        if e == BUT: return g[e], n
        for s in suivants(e):
            c = g[e] + 1
            if c < g.get(s, 1e9): g[s] = c; heapq.heappush(T, (c + poids * h(s), -c, s))
def melanger(r):
    while True:
        l = list(range(9)); r.shuffle(l); s = [x for x in l if x]
        if sum(a > b for i, a in enumerate(s) for b in s[i + 1:]) % 2 == 0: return tuple(l)      # une position sur deux est insoluble
if __name__ == "__main__":
    r = random.Random(4); D = [melanger(r) for _ in range(20)]; print("moyenne sur 20 taquins mélangés       coups   états ouverts")
    for n, f in (("en largeur", largeur), ("A*, cases mal placées", lambda d: etoile(d, mal_places)), ("A*, distances", lambda d: etoile(d, distance)), ("A*, distances comptées 3 fois", lambda d: etoile(d, distance, 3))): R = [f(d) for d in D]; print(f"  {n:34s} {sum(x for x, _ in R) / 20:5.1f}   {sum(y for _, y in R) / 20:9.0f}")
