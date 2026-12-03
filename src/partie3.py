import csv
import os
from partie2 import charger, succes_pour_graine

GRAINES = (101, 202, 303)
NB = 300

REGLAGES = [                               # (nom, critere, T)
    ("uniforme", None, None),
    ("glouton_densite", "densite", 0),
    ("softmax_0.05", "densite", 0.05),
    ("softmax_0.15", "densite", 0.15),
    ("softmax_0.30", "densite", 0.30),
    ("softmax_0.70", "densite", 0.70),
    ("softmax_2", "densite", 2),
]

def main():
    objets, K, V = charger("compromis_10")
    os.makedirs("resultats", exist_ok=True)
    with open("resultats/compromis_10.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["reglage", "critere", "T", "graine", "tentatives", "succes", "taux"])
        for nom, critere, T in REGLAGES:
            for graine in GRAINES:
                s = succes_pour_graine(objets, K, V, critere or "uniforme", T, graine, NB)
                w.writerow([nom, critere or "", "" if T is None else T, graine, NB, s, s / NB])

if __name__ == "__main__":
    main()