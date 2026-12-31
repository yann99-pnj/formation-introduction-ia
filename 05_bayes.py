"""Un réseau bayésien : remonter des symptômes aux causes."""
import itertools
O = ["panne moteur", "sol glissant", "roue patine", "surchauffe", "robot en retard"]; P = {"panne moteur": ([], {(): .02}), "sol glissant": ([], {(): .10}), "roue patine": (["sol glissant"], {(1,): .70, (0,): .05}), "surchauffe": (["panne moteur"], {(1,): .80, (0,): .04}), "robot en retard": (["panne moteur", "roue patine"], {(0, 0): .03, (0, 1): .60, (1, 0): .75, (1, 1): .95})}
def jointe(m):
    r = 1.
    for v, (par, t) in P.items(): p = t[tuple(m[x] for x in par)]; r *= p if m[v] else 1 - p
    return r
def proba(q, vu={}):
    """On additionne tous les mondes compatibles avec ce qu'on a vu."""
    s = [0., 0.]
    for w in itertools.product((0, 1), repeat=len(O)):
        m = dict(zip(O, w))
        if all(m[k] == v for k, v in vu.items()): s[m[q]] += jointe(m)
    return s[1] / sum(s)
if __name__ == "__main__":
    print(f"{'ce qu’on observe':48s}{'panne moteur':>14s}{'sol glissant':>14s}")
    for n, vu in (("rien", {}), ("en retard", {"robot en retard": 1}), ("en retard, surchauffe", {"robot en retard": 1, "surchauffe": 1}), ("en retard, surchauffe, la roue patine", {"robot en retard": 1, "surchauffe": 1, "roue patine": 1}), ("en retard, pas de surchauffe", {"robot en retard": 1, "surchauffe": 0})): print(f"  {n:46s}{100 * proba('panne moteur', vu):12.1f} %{100 * proba('sol glissant', vu):12.1f} %")
    a = 1; print("\ntest de panne : juste à 95 % dans les deux sens, panne présente dans 1 % des robots"); vp, fp = .01 * .95, .99 * .05; print(f"  le test sonne : la panne est là dans {100 * vp / (vp + fp):.0f} % des cas"); vp2, fp2 = .01 * .95 ** 2, .99 * .05 ** 2; print(f"  deux tests indépendants sonnent : {100 * vp2 / (vp2 + fp2):.0f} %"); print("  nombre de paramètres : tout croiser 31, avec le réseau", sum(len(t) for _, t in P.values()))
