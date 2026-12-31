"""Prédire le mot suivant : compter, puis générer."""
import math, random; from collections import Counter, defaultdict
QUI = ["le robot", "la pince", "le drone", "la caméra"]; r = random.Random(0)
FAIT = {"le robot": ["porte la pièce", "évite le mur", "recharge sa batterie"], "la pince": ["serre la pièce", "lâche la pièce"], "le drone": ["survole le mur", "recharge sa batterie", "cherche la pièce"], "la caméra": ["voit le mur", "voit la pièce", "cherche la pièce"]}
def phrase(): q = r.choice(QUI); return (q + " " + r.choice(FAIT[q]) + r.choice([" .", " puis " + r.choice(FAIT[q]) + " ."])).split()
T, V = [phrase() for _ in range(1500)], [phrase() for _ in range(300)]; VOC = {m for p in T for m in p}
def modele(n):
    C = defaultdict(Counter)
    for p in T:
        s = ["<"] * n + p
        for i in range(n, len(s)): C[tuple(s[i - n:i])][s[i]] += 1
    return C
def perplexite(C, n, k=.01):
    s = m = 0
    for p in V:
        q = ["<"] * n + p
        for i in range(n, len(q)): c = C[tuple(q[i - n:i])]; s -= math.log((c[q[i]] + k) / (sum(c.values()) + k * len(VOC))); m += 1
    return math.exp(s / m)
def generer(C, n, temp, r):
    s = ["<"] * n
    while s[-1:] != ["."] and len(s) < 25:
        c = C[tuple(s[-n:])] if n else C[()]; mots = list(c); s.append(r.choices(mots, [c[x] ** (1 / temp) for x in mots])[0])
    return " ".join(s[n:])
print(f"{len(VOC)} mots connus. Perplexité : entre combien de mots le modèle hésite-t-il ?")
for n in range(5): C = modele(n); print(f"  {n} mot(s) de contexte : {perplexite(C, n):5.2f}   {generer(C, n, 1, random.Random(5))}")
C = modele(2); print("température"); [print(f"  {t} : " + " | ".join(generer(C, 2, t, random.Random(g)) for g in (1, 2))) for t in (.1, 1, 3)]
print("après « la pièce puis » :", dict(C[("pièce", "puis")])); print("deux mots ne disent plus QUI agit : le modèle peut faire « serrer » la caméra")
