import csv
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")            
import matplotlib.pyplot as plt

RACINE = Path(__file__).resolve().parent.parent
CSV = RACINE / "resultats" / "mesures.csv"
IMAGE = RACINE / "resultats" / "courbe_T.png"

succes = defaultdict(int)
tentatives = defaultdict(int)
temperature = {}
with open(CSV, encoding="utf-8") as f:
    for ligne in csv.DictReader(f):
        if ligne["instance"] != "compromis_10":
            continue
        nom = ligne["reglage"]
        succes[nom] += int(ligne["succes"])
        tentatives[nom] += int(ligne["tentatives"])
        temperature[nom] = ligne["temperature"]       


def taux(nom):
    return succes[nom] / tentatives[nom]


points = sorted((float(t), taux(nom)) for nom, t in temperature.items() if t != "" and float(t) > 0)
Ts = [p[0] for p in points]
ys = [p[1] for p in points]
T_best, y_best = max(points, key=lambda p: p[1])

plt.figure(figsize=(7.5, 4.8))
plt.plot(Ts, ys, "o-", color="tab:blue", label="Softmax (densités normalisées)")
plt.axhline(taux("uniforme"), color="gray", linestyle="--", label=f"Uniforme ({taux('uniforme') * 100:.1f} %)")
plt.axhline(taux("glouton_densite"), color="red", linestyle=":", label=f"Glouton T = 0 ({taux('glouton_densite') * 100:.1f} %)")
plt.annotate(f"meilleur : T = {T_best:g}\n{y_best * 100:.1f} %",
             xy=(T_best, y_best), xytext=(T_best * 1.6, y_best * 0.9),
             arrowprops={"arrowstyle": "->"})
plt.xscale("log")                # T va de 0,05 à 2 : échelle logarithmique
plt.xticks(Ts, [f"{t:g}" for t in Ts])
plt.xlabel("Température T")
plt.ylabel("Taux de succès (900 tentatives)")
plt.title("compromis_10 : taux de succès en fonction de T")
plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=8)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(IMAGE, dpi=150, bbox_inches="tight")
print("Image ecrite :", IMAGE)