"""Un emploi du temps : les machines, les robots, les interdits."""
import itertools
def resoudre(V, D, C, malin=True):
    """V : variables. D : valeurs possibles. C : (a, b, test). Rend une solution et le nombre d'essais."""
    vois = {v: [] for v in V}; n = 0
    for a, b, t in C: vois[a].append((b, t)); vois[b].append((a, lambda y, x, t=t: t(x, y)))
    def suite(sol, dom):
        nonlocal n
        if len(sol) == len(V): return sol
        v = min((x for x in V if x not in sol), key=lambda x: (len(dom[x]), -len(vois[x]))) if malin else next(x for x in V if x not in sol)      # le plus coincé d'abord
        for x in dom[v]:
            n += 1
            if any(b in sol and not t(x, sol[b]) for b, t in vois[v]): continue
            d = dict(dom); d[v] = [x]
            if malin:                                    # on retire tout de suite, chez les voisins, ce qui devient impossible
                for b, t in vois[v]:
                    if b not in sol: d[b] = [y for y in d[b] if t(x, y)]
                if any(not d[b] for b in V): continue
            r = suite({**sol, v: x}, d)
            if r: return r
    return suite({}, {v: list(D[v]) for v in V}), n
T = {"percer A": ("perceuse", 1), "percer B": ("perceuse", 1), "percer C": ("perceuse", 1), "souder A": ("robot", 2), "souder B": ("robot", 2), "peindre A": ("cabine", 2), "peindre C": ("cabine", 2), "contrôler A": ("banc", 1), "contrôler B": ("banc", 1), "contrôler C": ("banc", 1)}; FIN = 8
V = list(T)[::-1]; D = {v: range(FIN - T[v][1] + 1) for v in V}; suivant = lambda a, b: (a, b, lambda x, y: y >= x + T[a][1])
C = [suivant("percer A", "souder A"), suivant("souder A", "peindre A"), suivant("peindre A", "contrôler A"), suivant("percer B", "souder B"), suivant("souder B", "contrôler B"), suivant("percer C", "peindre C"), suivant("peindre C", "contrôler C")] + [(a, b, lambda x, y, a=a, b=b: x + T[a][1] <= y or y + T[b][1] <= x) for a, b in itertools.combinations(V, 2) if T[a][0] == T[b][0]]
S, n2 = resoudre(V, D, C)
print("heure           " + " ".join(f"{h:2d}" for h in range(FIN)))
for m in ("perceuse", "robot", "cabine", "banc"): print(f"  {m:12s}  " + " ".join(next((f" {v[-1]}" for v in T if T[v][0] == m and S[v] <= h < S[v] + T[v][1]), " .") for h in range(FIN)))
def reine(n, malin): V = list(range(n)); return resoudre(V, {v: range(n) for v in V}, [(a, b, lambda x, y, d=b - a: x != y and abs(x - y) != d) for a, b in itertools.combinations(V, 2)], malin)[1]
print("\nles n reines, nombre d'essais       naïf    malin"); [print(f"  {n:2d} reines {'':20s}{reine(n, False):8d} {reine(n, True):8d}") for n in (8, 12, 16, 20)]
print("emploi du temps :", resoudre(V, D, C, False)[1], "essais en naïf,", n2, "en malin")
