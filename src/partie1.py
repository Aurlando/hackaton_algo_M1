"""Partie 1 : validation, tirage uniforme, tentative, solveur à budget."""
import json
import random
from pathlib import Path


# Dossier des instances = <racine du dépôt>/instances
DOSSIER_INSTANCES = Path(__file__).resolve().parent.parent / "instances"

GRAINES = (101, 202, 303)
TENTATIVES_PAR_GRAINE = 300
BUDGET = 300


def charger(nom):
    """Charge instances/<nom>.json -> (objets, K, V).
    Un objet est un couple (poids, valeur) ; objets[i] est l'objet i."""
    with open(DOSSIER_INSTANCES / f"{nom}.json", encoding="utf-8") as f:
        d = json.load(f)
    objets = [(w, v) for w, v in d["objets"]]
    return objets, d["capacite"], d["cible"]


def valider(objets, K, V, indices):
    """Q2 : True si `indices` (objets avec x_i = 1) est un témoin valide."""
    n = len(objets)
    for i in indices: # 1. indices valides
        if not isinstance(i, int) or i < 0 or i >= n:
            return False
    if len(set(indices)) != len(indices):# 2. pas de doublon
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V # 3. les deux inégalités


def choisir(candidats, rng):
    """Q2 : tire uniformément un indice parmi les candidats (un seul tirage de u)."""
    u = rng.random() # u dans [0, 1[
    return candidats[int(u * len(candidats))]


def tentative(objets, K, V, rng):
    """Q3 : construit un sac depuis le sac vide.
    Retourne la liste des indices (témoin validé) ou None en cas d'échec."""
    n = len(objets)
    pris = [] # indices avec x_i = 1
    poids = 0
    valeur = 0
    while True:
        if valeur >= V: # cible atteinte ?
            return pris if valider(objets, K, V, pris) else None
        candidats = [j for j in range(n)
                     if j not in pris and poids + objets[j][0] <= K]
        if not candidats: # liste épuisée -> pas de témoin
            return None
        j = choisir(candidats, rng)
        pris.append(j)
        poids += objets[j][0]
        valeur += objets[j][1]


def solveur_budget(objets, K, V, budget, seed):
    """Enchaîne jusqu'à `budget` tentatives, s'arrête au premier témoin.
    Retourne (réponse, témoin, tentatives_utilisées) avec réponse = "OUI" ou "INCONNU"."""
    rng = random.Random(seed)
    for k in range(1, budget + 1):
        temoin = tentative(objets, K, V, rng)
        if temoin is not None:
            return "OUI", temoin, k
    return "INCONNU", None, budget


def taux_succes(objets, K, V, seed, nb_tentatives):
    """Retourne (succès, tentatives) pour une graine donnée."""
    rng = random.Random(seed)
    succes = sum(tentative(objets, K, V, rng) is not None
                 for _ in range(nb_tentatives))
    return succes, nb_tentatives


if __name__ == "__main__":
    objets, K, V = charger("cours_3")

    # Q1 : vérification des trois décisions à la main
    print("Q1 - verdicts du validateur")
    print("  {A,B} :", valider(objets, K, V, [0, 1]))   # False (poids 7 > 6)
    print("  {A}   :", valider(objets, K, V, [0]))      # False (valeur 7 < 10)
    print("  {B,C} :", valider(objets, K, V, [1, 2]))   # True

    # Premier contrôle : taux sur cours_3
    print("\nPremier controle - cours_3")
    total_s = total_t = 0
    for seed in GRAINES:
        s, t = taux_succes(objets, K, V, seed, TENTATIVES_PAR_GRAINE)
        total_s += s
        total_t += t
        print(f"  graine {seed} : {s}/{t} = {s / t:.3f}")
    print(f"  total : {total_s}/{total_t} = {total_s / total_t:.3f} (prediction 2/3 = {2/3:.3f})")

    # Solveur à budget
    print("\nSolveur a budget")
    rep, temoin, k = solveur_budget(objets, K, V, BUDGET, GRAINES[0])
    print(f"  cours_3      : {rep}, temoin={temoin}, tentatives utilisees={k}")

    objets, K, V = charger("impossible_3")
    rep, temoin, k = solveur_budget(objets, K, V, BUDGET, GRAINES[0])
    print(f"  impossible_3 : {rep}, temoin={temoin}, tentatives utilisees={k}")