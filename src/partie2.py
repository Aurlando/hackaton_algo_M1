import random
import math
import json
from pathlib import Path
from collections import Counter
from partie1 import valider, tentative, solveur_budget


DOSSIER_INSTANCES = Path(__file__).resolve().parent.parent / "instances"
DOSSIER_RESULTATS = Path(__file__).resolve().parent.parent / "resultats"


def charger(nom):
    with open(DOSSIER_INSTANCES / f"{nom}.json", encoding="utf-8") as f:
        d = json.load(f)
    objets = [(w, v) for w, v in d["objets"]]
    return objets, d["capacite"], d["cible"]


def valider(objets, K, V, indices):
    for i in indices:
        if not isinstance(i, int) or isinstance(i, bool):
            return False
        if i < 0 or i >= len(objets):
            return False
    if len(indices) != len(set(indices)):
        return False
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V


def qualites(objets, critere):
    scores = []
    for poids, valeur in objets:
        if critere == "valeur":
            scores.append(valeur)
        elif critere == "densite":
            scores.append(valeur / poids)
        else:
            raise ValueError("Critere : valeur ou densite")
    return scores


def choisir(candidats, scores, T=0):
    if not candidats:
        return None
    if T < 0:
        raise ValueError("T doit etre positif")

    if T == 0:
        meilleur = max(scores[i] for i in candidats)
        meilleurs = [i for i in candidats if scores[i] == meilleur]
        return random.choice(meilleurs)

    maximum = max(scores[i] for i in candidats)
    poids = [math.exp((scores[i] - maximum) / T) for i in candidats]
    total = sum(poids)
    probabilites = [p / total for p in poids]

    u = random.random()
    cumul = 0.0
    for i, p in zip(candidats, probabilites):
        cumul += p
        if cumul > u:
            return i
    return candidats[-1]


def tentative_ponderee(objets, K, V, scores, T):
    indices = []
    poids_total = valeur_totale = 0

    while valeur_totale < V:
        candidats = [
            i for i, (poids, valeur) in enumerate(objets)
            if i not in indices and poids_total + poids <= K
        ]
        if not candidats:
            return None

        i = choisir(candidats, scores, T)
        poids, valeur = objets[i]
        indices.append(i)
        poids_total += poids
        valeur_totale += valeur

    return indices if valider(objets, K, V, indices) else None


def probabilites_softmax(candidats, scores, T):
    maximum = max(scores[i] for i in candidats)
    poids = [math.exp((scores[i] - maximum) / T) for i in candidats]
    total = sum(poids)
    return [p / total for p in poids]


def tentative_uniforme(objets, K, V):
    indices = []
    poids_total = valeur_totale = 0

    while valeur_totale < V:
        candidats = [
            i for i, (poids, valeur) in enumerate(objets)
            if i not in indices and poids_total + poids <= K
        ]
        if not candidats:
            return None
        i = random.choice(candidats)
        poids, valeur = objets[i]
        indices.append(i)
        poids_total += poids
        valeur_totale += valeur

    return indices if valider(objets, K, V, indices) else None


def normaliser(scores):
    maximum = max(scores)
    if maximum == 0:
        return [0.0 for _ in scores]
    return [score / maximum for score in scores]


def mesurer(objets, K, V, strategie, T=0):
    graines = (101, 202, 303)
    tentatives = 300
    total_succes = 0

    sv = normaliser(qualites(objets, "valeur"))
    sd = normaliser(qualites(objets, "densite"))

    for graine in graines:
        random.seed(graine)
        succes = 0
        for _ in range(tentatives):
            if strategie == "uniforme":
                temoin = tentative_uniforme(objets, K, V)
            else:
                scores = sv if strategie == "valeur" else sd
                temoin = tentative_ponderee(objets, K, V, scores, T)
            if temoin is not None:
                succes += 1
        total_succes += succes

    return total_succes, 3 * tentatives


def premier_controle():
    objets = [(4, 7), (3, 5), (3, 5)]
    K, V = 6, 10
    graines = [101, 202, 303]
    total_succes = total_essais = 0

    print("\n--- Premier controle : cours_3 ---")
    for graine in graines:
        rng = random.Random(graine)
        succes = sum(
            tentative(objets, K, V, rng) is not None
            for _ in range(300)
        )
        print(f"Graine {graine}: {succes}/300 = {succes/300*100:.2f}%")
        total_succes += succes
        total_essais += 300

    print(f"Global: {total_succes}/{total_essais} = {total_succes/total_essais*100:.2f}%")
    print("Prediction theorique : 2/3 = 66.67%")
    print("impossible_3 (V=11):", solveur_budget(objets, 6, 11, 1000, graines[0]))
    print("L'instance est impossible : valeur maximale atteignable = 10.")


def analyse_qualite_6():
    objets = [(9, 19)] + [(2, 5)] * 5
    print("\n--- qualite_6 ---")
    scores_valeur = qualites(objets, "valeur")
    scores_densite = qualites(objets, "densite")
    print("Scores valeur :", scores_valeur)
    print("Scores densite :", scores_densite)

    random.seed(123)
    print("Glouton valeur :", tentative_ponderee(objets, 10, 25, scores_valeur, 0))
    random.seed(123)
    print("Glouton densite :", tentative_ponderee(objets, 10, 25, scores_densite, 0))
    print("Le glouton densite prend les cinq objets de poids 2 : poids 10, valeur 25.")


def question_5():
    objets = [(4, 7), (3, 5), (3, 5)]
    scores = qualites(objets, "densite")
    candidats = [0, 1, 2]
    probs = probabilites_softmax(candidats, scores, 0.10)

    print("\n--- Question 5 : cours_3, densites brutes, T=0.10 ---")
    for nom, p in zip("ABC", probs):
        print(f"{nom}: {p:.4f} ({p*100:.2f}%)")

    u, cumul = 0.60, 0.0
    choix = candidats[-1]
    for i, p in zip(candidats, probs):
        cumul += p
        if cumul > u:
            choix = i
            break
    print("Avec u=0.60, indice choisi :", choix, "(B correspond a l'indice 1)")


def question_6():
    objets = [(4, 7), (3, 5), (3, 5)]
    scores = qualites(objets, "densite")
    candidats = [0, 1, 2]
    n = 100000
    random.seed(123)
    freq = Counter(choisir(candidats, scores, 0.10) for _ in range(n))

    print("\n--- Question 6 : frequences Softmax ---")
    for i, nom in enumerate("ABC"):
        print(f"{nom}: {freq[i]/n:.4f} ({freq[i]/n*100:.2f}%)")
    print("Theorique approx. : A=53.50%, B=23.25%, C=23.25%")

    objets = [(9, 19)] + [(2, 5)] * 5
    indices = list(range(6))
    sv = qualites(objets, "valeur")
    sd = qualites(objets, "densite")
    n = 10000

    print("\n--- Question 6 : comparaison du premier choix sur qualite_6 ---")
    for strategie in ("uniforme", "valeur", "densite"):
        random.seed(123)
        freq = Counter()
        for _ in range(n):
            if strategie == "uniforme":
                i = random.choice(indices)
            elif strategie == "valeur":
                i = choisir(indices, sv, 0)
            else:
                i = choisir(indices, sd, 0)
            freq[i] += 1
        print("\nStrategie :", strategie)
        for i in indices:
            print(f"Objet {i}: {freq[i]/n*100:.2f}%")


def mesures_qualite_6():
    objets, K, V = charger("qualite_6")
    print("\n--- Mesures qualite_6 (300 tentatives par graine) ---")

    for strategie in ("uniforme", "valeur", "densite"):
        succes, essais = mesurer(objets, K, V, strategie)
        print(f"{strategie}: {succes}/{essais} = {succes/essais:.3f}")


def mesures_compromis_10():
    objets, K, V = charger("compromis_10")
    T_list = (0, 0.05, 0.15, 0.30, 0.70, 2)

    print("\n--- Mesures compromis_10 (300 tentatives par graine) ---")
    succes, essais = mesurer(objets, K, V, "uniforme")
    print(f"Uniforme: {succes}/{essais} = {succes/essais:.3f}")

    succes, essais = mesurer(objets, K, V, "densite", 0)
    print(f"Glouton densite: {succes}/{essais} = {succes/essais:.3f}")

    for T in T_list:
        if T == 0:
            continue
        succes, essais = mesurer(objets, K, V, "densite", T)
        print(f"T={T:g}: {succes}/{essais} = {succes/essais:.3f}")


def ecrire_csv():
    DOSSIER_RESULTATS.mkdir(exist_ok=True)

    lignes = ["instance,politique,temperature,graine,tentatives,succes,taux"]

    objets, K, V = charger("qualite_6")
    for strategie in ("uniforme", "valeur", "densite"):
        for graine in (101, 202, 303):
            random.seed(graine)
            succes = 0
            sv = normaliser(qualites(objets, "valeur"))
            sd = normaliser(qualites(objets, "densite"))
            for _ in range(300):
                if strategie == "uniforme":
                    temoin = tentative_uniforme(objets, K, V)
                else:
                    scores = sv if strategie == "valeur" else sd
                    temoin = tentative_ponderee(objets, K, V, scores, 0)
                if temoin is not None:
                    succes += 1
            lignes.append(f"qualite_6,{strategie},0,{graine},300,{succes},{succes/300:.6f}")

    objets, K, V = charger("compromis_10")
    politiques = [("uniforme", None), ("densite", 0), ("densite", 0.05),
                  ("densite", 0.15), ("densite", 0.30), ("densite", 0.70),
                  ("densite", 2)]

    sd = normaliser(qualites(objets, "densite"))
    for politique, T in politiques:
        for graine in (101, 202, 303):
            random.seed(graine)
            succes = 0
            for _ in range(300):
                if politique == "uniforme":
                    temoin = tentative_uniforme(objets, K, V)
                else:
                    temoin = tentative_ponderee(objets, K, V, sd, T if T is not None else 0)
                if temoin is not None:
                    succes += 1
            temperature = 0 if T is None else T
            lignes.append(f"compromis_10,{politique},{temperature},{graine},300,{succes},{succes/300:.6f}")

    chemin = DOSSIER_RESULTATS / "mesures.csv"
    chemin.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"\nCSV écrit : {chemin}")


if __name__ == "__main__":
    premier_controle()
    analyse_qualite_6()
    question_5()
    question_6()
    mesures_qualite_6()
    mesures_compromis_10()
    ecrire_csv()
