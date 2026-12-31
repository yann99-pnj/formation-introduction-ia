"""Puissance 4 : prévoir les coups de l'adversaire."""
import random
L, H = 7, 6; LIG = [[(c + k * dc, l + k * dl) for k in range(4)] for c in range(L) for l in range(H) for dc, dl in ((1, 0), (0, 1), (1, 1), (1, -1)) if 0 <= c + 3 * dc < L and 0 <= l + 3 * dl < H]; PAR = {}
for g in LIG:
    for p in g: PAR.setdefault(p, []).append(g)
class Jeu:
    def __init__(self): self.g = {}; self.h = [0] * L; self.t = 1
    def coups(self): return [c for c in (3, 2, 4, 1, 5, 0, 6) if self.h[c] < H]                 # le centre d'abord : il est souvent meilleur
    def jouer(self, c): self.g[c, self.h[c]] = self.t; self.h[c] += 1; self.t = -self.t
    def annuler(self, c): self.h[c] -= 1; del self.g[c, self.h[c]]; self.t = -self.t
    def gagne(self, c): p = (c, self.h[c] - 1); v = self.g[p]; return any(all(self.g.get(q) == v for q in g) for g in PAR[p])
    def note(self):                                      # du point de vue de celui qui doit jouer
        s = 0
        for g in LIG:
            v = [self.g.get(q, 0) for q in g]; a, b = v.count(self.t), v.count(-self.t)
            if a and not b: s += (0, 1, 6, 30)[a]
            elif b and not a: s -= (0, 1, 6, 30)[b]
        return s
N = 0
def negamax(j, prof, a=-10 ** 9, b=10 ** 9, coupe=True):
    """Mon meilleur coup est celui qui laisse le pire meilleur coup à l'autre."""
    global N; N += 1; C = j.coups()
    if not C: return 0, None
    if prof == 0: return j.note(), None
    m, mc = -10 ** 9, C[0]
    for c in C:
        j.jouer(c); v = 10 ** 6 + prof if j.gagne(c) else -negamax(j, prof - 1, -b, -max(a, m), coupe)[0]; j.annuler(c)
        if v > m: m, mc = v, c
        if coupe and m >= b: break                       # l'adversaire ne nous laissera jamais venir ici : inutile de continuer
    return m, mc
def partie(A, B, debut):
    """Rend 1 si A gagne, 0 pour une nulle, -1 sinon. A commence, après deux coups imposés."""
    j = Jeu(); [j.jouer(c) for c in debut]; k = 0
    while j.coups():
        c = (A if k % 2 == 0 else B)(j); j.jouer(c)
        if j.gagne(c): return 1 if k % 2 == 0 else -1
        k += 1
    return 0
if __name__ == "__main__":
    j = Jeu(); [j.jouer(c) for c in (3, 3, 2, 4)]; print("positions examinées pour un seul coup\n profondeur     tout voir    alpha-bêta")
    for p in (2, 4, 5, 6):
        N = 0; v, c = negamax(j, p, coupe=False); n1 = N; N = 0; v2, c2 = negamax(j, p); print(f"  {p:5d}       {n1:9d}     {N:9d}    même note : {v == v2}")
    r = random.Random(1); ia = lambda p: lambda j: negamax(j, p)[1]; hasard = lambda j: r.choice(j.coups()); O = [(a, b) for a in range(L) for b in range(L)]; print("98 parties : les 49 débuts possibles, chacun commence à son tour")
    for n, A, B in (("prévoit 2 coups contre le hasard", ia(2), hasard), ("prévoit 2 coups contre 1 coup", ia(2), ia(1)), ("prévoit 4 coups contre 2 coups", ia(4), ia(2)), ("prévoit 5 coups contre 2 coups", ia(5), ia(2))): R = [partie(A, B, o) for o in O] + [-partie(B, A, o) for o in O]; print(f"  {n:34s} {R.count(1)} victoires, {R.count(0)} nulles, {R.count(-1)} défaites")
