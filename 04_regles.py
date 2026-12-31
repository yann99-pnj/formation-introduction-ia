"""Un petit système expert de dépannage : des règles, un moteur, et des explications."""
REGLES = [({"ne démarre pas", "voyant éteint"}, "pas d'alimentation"), ({"pas d'alimentation", "batterie > 11 V"}, "fusible ou interrupteur"), ({"pas d'alimentation", "batterie < 11 V"}, "batterie vide"), ({"tourne en rond", "une roue immobile"}, "un côté sans traction"), ({"un côté sans traction", "moteur chaud"}, "moteur bloqué"), ({"un côté sans traction", "moteur froid"}, "câble ou pilote de moteur"), ({"tourne en rond", "deux roues tournent"}, "odométrie fausse"), ({"odométrie fausse", "sol lisse"}, "roue qui glisse"), ({"redémarre seul", "au démarrage des moteurs"}, "chute de tension"), ({"chute de tension", "batterie > 11 V"}, "alimentation du calculateur trop faible")]
def avancer(faits):
    """Des faits vers les conclusions : on applique les règles tant qu'il en sort du nouveau."""
    F, pourquoi, neuf = set(faits), {}, True
    while neuf:
        neuf = False
        for si, alors in REGLES:
            if si <= F and alors not in F: F.add(alors); pourquoi[alors] = si; neuf = True
    return F, pourquoi
def expliquer(c, p, n=1): return "".join(f"\n{'   ' * n}parce que : {s}" + (expliquer(s, p, n + 1) if s in p else " (constaté)") for s in sorted(p[c]))
def question(faits):
    """Quelle observation demander ensuite ? Celle qui débloque une règle presque satisfaite."""
    F, _ = avancer(faits); M = [(len(si - F), sorted(si - F)[0]) for si, a in REGLES if a not in F and si & F]; return min(M)[1] if M else None
if __name__ == "__main__":
    faits = ["ne démarre pas", "voyant éteint"]; print("on sait :", ", ".join(faits)); print("le système demande :", question(faits)); F, p = avancer(faits + ["batterie > 11 V"]); c = list(p)[-1]; print("réponse : non, elle est à 12,4 V\nconclusion :", c, expliquer(c, p)); k = list(avancer(["tourne en rond", "une roue immobile", "moteur froid"])[1]); print("\nautre robot :", " → ".join(k)); print("cas non prévu (« fume ») :", list(avancer(["fume"])[1]) or "aucune règle, aucune réponse")
