import csv
import math
import random
from collections import Counter
from pathlib import Path

from partie1 import (charger, tentative, solveur_budget, taux_succes,
                     GRAINES, TENTATIVES_PAR_GRAINE, BUDGET)
from partie1 import choisir as choisir_uniforme

DOSSIER_RESULTATS = Path(__file__).resolve().parent.parent / "resultats"

# Réglages mesurés : (nom lisible, stratégie, température)
REGLAGES_QUALITE_6 = [
    ("uniforme",        "uniforme", None),
    ("glouton_valeur",  "valeur",   0),
    ("glouton_densite", "densite",  0),
]
REGLAGES_COMPROMIS_10 = [
    ("uniforme",        "uniforme", None),
    ("glouton_densite", "densite",  0),
    ("softmax_0.05",    "densite",  0.05),
    ("softmax_0.15",    "densite",  0.15),
    ("softmax_0.30",    "densite",  0.30),
    ("softmax_0.70",    "densite",  0.70),
    ("softmax_2",       "densite",  2),
]


def qualites(objets, critere):
    """Score de chaque objet : 'valeur' -> v ; 'densite' -> v / w."""
    scores = []
    for poids, valeur in objets:
        if critere == "valeur":
            scores.append(valeur)
        elif critere == "densite":
            scores.append(valeur / poids)
        else:
            raise ValueError("Critere : valeur ou densite")
    return scores


def normaliser(scores):
    """Normalisation min-max (énoncé) : ramène les scores dans [0, 1].
    Si tous les scores sont égaux, on leur donne la même valeur, 1."""
    mini, maxi = min(scores), max(scores)
    if maxi == mini:
        return [1.0 for _ in scores]
    return [(q - mini) / (maxi - mini) for q in scores]


def probabilites_softmax(candidats, scores, T):
    """Softmax : probabilités des candidats, dans l'ordre de `candidats`."""
    maximum = max(scores[i] for i in candidats)
    a = [math.exp((scores[i] - maximum) / T) for i in candidats]
    total = sum(a)
    return [x / total for x in a]


def choisir_pondere(candidats, scores, T, rng):
    """Q4 : glouton si T == 0, softmax si T > 0. Un seul tirage de u par choix."""
    if not candidats:
        return None
    if T < 0:
        raise ValueError("T doit etre positif")

    if T == 0:   
        meilleur = max(scores[i] for i in candidats)
        meilleurs = [i for i in candidats
                     if math.isclose(scores[i], meilleur, abs_tol=1e-12)]
        return rng.choice(meilleurs)

    probas = probabilites_softmax(candidats, scores, T)
    u = rng.random()                      
    cumul = 0.0
    for i, p in zip(candidats, probas):
        cumul += p
        if cumul > u:                     
            return i
    return candidats[-1]                  

def succes_pour_graine(objets, K, V, strategie, T, graine,
                       nb=TENTATIVES_PAR_GRAINE):
    """Nombre de succès sur `nb` tentatives, avec un générateur neuf (graine)."""
    rng = random.Random(graine)
    if strategie == "uniforme":
        choix = choisir_uniforme
    else:
        scores = normaliser(qualites(objets, strategie))   
        choix = lambda candidats, r: choisir_pondere(candidats, scores, T, r)
    return sum(tentative(objets, K, V, rng, choix) is not None
               for _ in range(nb))


def mesurer(objets, K, V, strategie, T=0):
    """Total des succès et des tentatives sur les 3 graines."""
    succes = sum(succes_pour_graine(objets, K, V, strategie, T, g)
                 for g in GRAINES)
    return succes, len(GRAINES) * TENTATIVES_PAR_GRAINE

def premier_controle():
    print("\n--- Premier controle : cours_3 ---")
    objets, K, V = charger("cours_3")
    total_s = total_t = 0
    for graine in GRAINES:
        s, t = taux_succes(objets, K, V, graine, TENTATIVES_PAR_GRAINE)
        print(f"Graine {graine}: {s}/{t} = {s / t * 100:.2f}%")
        total_s += s
        total_t += t
    print(f"Global: {total_s}/{total_t} = {total_s / total_t * 100:.2f}%")
    print("Prediction theorique : 2/3 = 66.67%")

    for nom in ("cours_3", "impossible_3"):
        objets, K, V = charger(nom)
        print(f"{nom} (budget {BUDGET}) :",
              solveur_budget(objets, K, V, BUDGET, GRAINES[0]))


def analyse_qualite_6():
    print("\n--- qualite_6 ---")
    objets, K, V = charger("qualite_6")
    for critere in ("valeur", "densite"):
        scores = qualites(objets, critere)
        rng = random.Random(GRAINES[0])
        choix = lambda c, r, s=scores: choisir_pondere(c, s, 0, r)
        temoin = tentative(objets, K, V, rng, choix)
        print(f"Scores {critere} : {[round(s, 3) for s in scores]}")
        if temoin is None:
            print(f"  Glouton {critere} : echec (aucun temoin)")
        else:
            poids = sum(objets[i][0] for i in temoin)
            valeur = sum(objets[i][1] for i in temoin)
            print(f"  Glouton {critere} : temoin {temoin}, poids {poids}, valeur {valeur}")


def question_5():
    print("\n--- Question 5 : cours_3, densites brutes, T=0.10 ---")
    objets, K, V = charger("cours_3")
    scores = qualites(objets, "densite")
    candidats = [0, 1, 2]
    probas = probabilites_softmax(candidats, scores, 0.10)
    cumul = 0.0
    for nom, p in zip("ABC", probas):
        cumul += p
        print(f"{nom}: P = {p:.4f}   cumul = {cumul:.4f}")
    print(f"Somme des probabilites : {sum(probas):.4f}")

    u, cumul, choix = 0.60, 0.0, candidats[-1]
    for i, p in zip(candidats, probas):
        cumul += p
        if cumul > u:
            choix = i
            break
    print("Avec u=0.60, objet tire :", "ABC"[choix])


def question_6():
    print("\n--- Question 6 : verification du tirage pondere (cours_3, T=0.10) ---")
    objets, K, V = charger("cours_3")
    scores = qualites(objets, "densite")
    n = 100_000
    rng = random.Random(GRAINES[0])
    freq = Counter(choisir_pondere([0, 1, 2], scores, 0.10, rng) for _ in range(n))
    attendu = probabilites_softmax([0, 1, 2], scores, 0.10)
    for i, nom in enumerate("ABC"):
        print(f"{nom}: frequence {freq[i] / n:.4f}   attendu {attendu[i]:.4f}")

    print("\n--- Question 6 : premier choix sur qualite_6 ---")
    objets, K, V = charger("qualite_6")
    indices = list(range(len(objets)))
    n = 10_000
    for strategie in ("uniforme", "valeur", "densite"):
        rng = random.Random(GRAINES[0])
        freq = Counter()
        for _ in range(n):
            if strategie == "uniforme":
                freq[choisir_uniforme(indices, rng)] += 1
            else:
                freq[choisir_pondere(indices, qualites(objets, strategie), 0, rng)] += 1
        detail = ", ".join(f"objet {i}: {freq[i] / n * 100:.1f}%" for i in indices)
        print(f"{strategie:9s} -> {detail}")


def mesures(nom_instance, reglages):
    objets, K, V = charger(nom_instance)
    print(f"\n--- Mesures {nom_instance} (3 graines x {TENTATIVES_PAR_GRAINE} tentatives) ---")
    for nom, strategie, T in reglages:
        s, t = mesurer(objets, K, V, strategie, T)
        print(f"{nom:16s}: {s}/{t} = {s / t:.3f}")

def ecrire_csv():
    DOSSIER_RESULTATS.mkdir(exist_ok=True)
    chemin = DOSSIER_RESULTATS / "mesures.csv"
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["instance", "reglage", "strategie", "temperature",
                    "graine", "tentatives", "succes", "taux"])
        for instance, reglages in (("qualite_6", REGLAGES_QUALITE_6),
                                   ("compromis_10", REGLAGES_COMPROMIS_10)):
            objets, K, V = charger(instance)
            for nom, strategie, T in reglages:
                for graine in GRAINES:
                    s = succes_pour_graine(objets, K, V, strategie, T, graine)
                    w.writerow([instance, nom, strategie,
                                "" if T is None else T,      
                                graine, TENTATIVES_PAR_GRAINE, s,
                                f"{s / TENTATIVES_PAR_GRAINE:.6f}"])
    print(f"\nCSV ecrit : {chemin}")


if __name__ == "__main__":
    premier_controle()
    analyse_qualite_6()
    question_5()
    question_6()
    mesures("qualite_6", REGLAGES_QUALITE_6)
    mesures("compromis_10", REGLAGES_COMPROMIS_10)
    ecrire_csv()