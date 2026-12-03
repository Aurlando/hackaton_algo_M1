<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** Bandy Akama (5 étudiants au plus) · **Mention et niveau :** IGGLIA M1

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| RANAIVOARIMANANA Kiady Harivelo | https://github.com/ranaivoarimananakiady-wq |
| RANDRIAMAMPANDRY Roberson Nandrianina | https://github.com/Nandrianina-R |
| RAZANADAMBO Harinony Aurlando | https://github.com/Aurlando |

| | |
|---|---|
| **Dépôt** | https://github.com/Aurlando/hackaton_algo_M1.git |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui  |
| **Date du dernier commit** | 03-12-2026 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3.13.15 |
| **Bibliothèques utilisées** (et pourquoi) | Bibliothèque standard Python : `json` (lecture des instances `.json`), `random` (générateur pseudo-aléatoire), `math` (`exp` et `isclose` pour le softmax et les ex æquo), `csv` (lecture/écriture des `.csv`), `pathlib` et `os` (chemins de fichiers), `collections` (`Counter`, `defaultdict`). Bibliothèque externe : `matplotlib` 3.11.2 (tracé et export de `resultats/courbe_T.png` dans `src/courbe.py`). |
| **Générateur pseudo-aléatoire** | `random.Random(seed)` de la bibliothèque standard Python (Mersenne Twister), instancié localement (`rng = random.Random(graine)`) au début de chaque appel à `solveur_budget`, `taux_succes`, `succes_pour_graine` et des vérifications de `src/partie2.py`. |
| **Graines** | `101`, `202`, `303` (`GRAINES = (101, 202, 303)`) |
| **Tentatives par graine et par réglage** | `300` tentatives par graine et par réglage (`TENTATIVES_PAR_GRAINE = 300`, soit 900 tentatives au total sur les 3 graines ; budget de `300` également pour `solveur_budget`). |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```bash
# Partie 1 : validation, premier contrôle sur cours_3 et solveur à budget (cours_3, impossible_3)
python src/partie1.py

# Partie 2 : contrôles (cours_3, qualite_6), mesures (qualite_6, compromis_10) et génération de resultats/mesures.csv
python src/partie2.py

# Partie 3 : mesures sur compromis_10 et génération de resultats/compromis_10.csv
python src/partie3.py

# Courbe : génération de resultats/courbe_T.png à partir de resultats/mesures.csv
python src/courbe.py
```

Organisation du dépôt (un mot par fichier ou dossier) :

```text
.
├── README.md                  # Compte-rendu
├── .gitignore                 # Exclusions
├── instances/                 # Instances
│   ├── cours_3.json
│   ├── impossible_3.json
│   ├── qualite_6.json
│   ├── compromis_10.json
│   ├── correlee_12.json
│   ├── correlee_24.json
│   ├── correlee_48.json
│   ├── independante_12.json
│   ├── independante_24.json
│   └── independante_48.json
├── src/                       # Sources
│   ├── partie1.py             # Uniforme
│   ├── partie2.py             # Softmax
│   ├── partie3.py             # Compromis
│   └── courbe.py              # Graphique
└── resultats/                 # Résultats
    ├── mesures.csv            # Mesures
    ├── compromis_10.csv       # Compromis
    └── courbe_T.png           # Courbe
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

- **`resultats/mesures.csv`** (généré par `src/partie2.py`, utilisé par `src/courbe.py`, pour `qualite_6` et `compromis_10`) :
  - `instance` : nom de l'instance testée (`qualite_6` ou `compromis_10`)
  - `reglage` : nom du réglage (`uniforme`, `glouton_valeur`, `glouton_densite`, `softmax_0.05`, `softmax_0.15`, `softmax_0.30`, `softmax_0.70`, `softmax_2`)
  - `strategie` : critère de sélection utilisé (`uniforme`, `valeur` ou `densite`)
  - `temperature` : température T (`0` pour les gloutons, valeur positive pour le softmax, vide pour `uniforme`)
  - `graine` : graine passée à `random.Random` (`101`, `202` ou `303`)
  - `tentatives` : nombre de tentatives effectuées pour cette graine (`300`)
  - `succes` : nombre de tentatives ayant retourné un témoin valide
  - `taux` : taux de succès (`succes / tentatives`, formaté à 6 décimales)

- **`resultats/compromis_10.csv`** (généré par `src/partie3.py`, spécifique à `compromis_10`) :
  - `reglage` : nom du réglage (`uniforme`, `glouton_densite`, `softmax_0.05`, `softmax_0.15`, `softmax_0.30`, `softmax_0.70`, `softmax_2`)
  - `critere` : critère utilisé (`densite`, ou vide pour `uniforme`)
  - `T` : température T (`0` pour le glouton, valeur positive pour le softmax, vide pour `uniforme`)
  - `graine` : graine passée à `random.Random` (`101`, `202` ou `303`)
  - `tentatives` : nombre de tentatives effectuées pour cette graine (`300`)
  - `succes` : nombre de tentatives ayant retourné un témoin valide
  - `taux` : taux de succès (`succes / tentatives`)

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 7 | 12 | refusé |
| (1, 0, 0) | {A} | 4 | 7 | refusé |
| (0, 1, 1) | {B, C} | 6 | 10 | accepté |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Premier tirage : A, B ou C, chacun avec probabilité 1/3.

- Si A est tiré (poids 4), il reste 2 de capacité : ni B ni C ne tient → échec.
- Si B est tiré (poids 3), il reste 3 : C tient, A (poids 4) non. Seul C → on obtient {B, C} → succès.
- Si C est tiré (poids 3), il reste 3 : B tient, A (poids 4) non. Seul B → on obtient {C, B} → succès.

Donc P(succès) = 2/3 = 0,667.

### Questions 2 et 3 — nos choix d'implémentation

- **Représentation des objets, d'une décision x et d'un témoin :** les objets sont une liste de couples `(poids, valeur)`, indexés à partir de 0. Au lieu d'un vecteur de 0 et de 1, nous stockons une décision sous la forme d'une liste d'indices : ceux des objets pris (xᵢ = 1). Un témoin est simplement cette liste, une fois validée.
- **Ce que vérifie notre fonction de validation, dans quel ordre :** `valider` fait trois contrôles et renvoie `False` dès qu'un échoue. D'abord, chaque indice doit être un entier compris entre 0 et n − 1. Ensuite, il ne doit pas y avoir de doublon. Enfin, le poids total doit être ≤ K et la valeur totale ≥ V.
- **Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête :** la tentative part du sac vide (aucun objet, poids 0, valeur 0). À chaque étape, elle teste d'abord si la valeur atteint V : si oui, elle renvoie le sac après l'avoir validé. Sinon, elle liste les candidats, c'est-à-dire les objets pas encore pris qui tiennent encore dans la capacité restante. Si la liste est vide, elle s'arrête et renvoie `None`. Sinon, `choisir` tire un candidat uniformément avec un seul `rng.random()`, et nous l'ajoutons au sac en mettant à jour le poids et la valeur. Une nouvelle tentative repart toujours du sac vide.

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 188 | 0,627 |
| `cours_3` | 202 | 300 | 206 | 0,687 |
| `cours_3` | 303 | 300 | 208 | 0,693 |
| **Total** | | 900 | 602 | 0,669 |

Écart entre notre prédiction et notre mesure, et explication :


Nous avions prédit 2/3 ≈ 0,667 : si on tire A en premier, on perd (il ne reste que 2 kg
de place), et si on tire B ou C en premier, on gagne en prenant l'autre ensuite. Nous
avons mesuré 602/900 = 0,669, soit un écart de 0,002 seulement. Le taux varie un peu
d'une graine à l'autre (de 0,627 à 0,693) parce que c'est du hasard, mais sur 900
tentatives la moyenne reste très proche de la théorie.

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

- `cours_3` (budget 300, graine 101) : réponse OUI, témoin [1, 2] (c'est {B, C}), trouvé
  dès la 1re tentative.
- `impossible_3` (V = 11, budget 300, graine 101) : réponse INCONNU, les 300 tentatives
  ont été utilisées, aucun témoin.


**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

Une tentative au hasard ne teste qu'un seul sac parmi tous les sacs possibles. Si toutes
nos tentatives échouent, on n'a pas tout essayé : une solution peut exister sans qu'on
soit tombé dessus. Alors on répond INCONNU, pas NON.

- Ce qu'on peut conclure : un OUI est sûr, parce que le sac trouvé a été vérifié.
  Un INCONNU veut seulement dire « on n'a rien trouvé avec ce budget ».
- Ce qu'on ne peut pas conclure : qu'il n'y a pas de solution. Sur `impossible_3`,
  INCONNU est la bonne réponse (le maximum possible est 10, donc 11 est inatteignable),
  mais le solveur ne le sait pas : il n'a fait que rater 300 fois. Pour affirmer NON, il
  faudrait tout tester ou utiliser une méthode exacte.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : l’objet 0 `(9, 19)`, densité 19/9, mais il laisse trop peu de place pour atteindre efficacement la cible ; conséquence sur le remplissage : il échoue à atteindre V = 25.
- Premier choix du glouton par densité : les cinq petits objets `(2, 5)` sont ex æquo, avec une densité 2,5 contre 2,111 pour l’objet 0 ; conséquence : ils remplissent exactement 10 kg pour une valeur de 25.

### Question 4 — notre tirage pondéré

Pour chaque candidat i, on calcule d’abord m = max(qᵢ), puis aᵢ = exp((qᵢ-m)/T) et Pᵢ = aᵢ / Σ aⱼ. On tire u dans `[0, 1[`, puis on parcourt les candidats par ordre croissant en ajoutant Pᵢ au cumul ; l’objet choisi est celui dont le cumul devient strictement supérieur à u. À cause des arrondis, le cumul affiché peut rester légèrement inférieur à 1 ou ne pas dépasser u en fin de liste ; on retombe alors sur le dernier candidat comme sécurité.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---:|---:|---:|---:|
| A | 1,7500 | 1,0000 | 0,5350 | 0,5350 |
| B | 1,6667 | 0,4346 | 0,2325 | 0,7675 |
| C | 1,6667 | 0,4346 | 0,2325 | 1,0000 |

Somme des probabilités : 1,0000 · Objet tiré pour u = 0,60 : B (indice 1).

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---:|---:|
| A | 0,5350 | 0,5347 |
| B | 0,2325 | 0,2319 |
| C | 0,2325 | 0,2334 |

Mesures sur `qualite_6` (300 tentatives par graine, scores normalisés) :

| Politique | Succès / tentatives | Taux |
|---|---:|---:|
| Uniforme | 751 / 900 | 0,834 |
| Glouton par valeur | 0 / 900 | 0,000 |
| Glouton par densité | 900 / 900 | 1,000 |

Les gloutons se sont comportés comme prévu : la valeur choisit directement l’objet lourd qui bloque la cible, tandis que la densité choisit les petits objets ex æquo et construit exactement le sac optimal de poids 10 et valeur 25.

---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Dans `compromis_10`, un seul ensemble atteint la cible : {B, C}, de poids 6 et de valeur 10. Il faut donc tirer B puis C, ou C puis B. L'objet A est un piège : il a la meilleure densité, mais il pèse 4. Quand A est pris, il reste 2 de capacité et plus aucun objet ne peut entrer.

- **Si le tirage favorise presque toujours le plus grand score :** on prend A presque à chaque fois, et la tentative échoue. Le glouton (T = 0) prend toujours A, donc il ne peut jamais réussir.
- **Si les dix objets sont presque équiprobables :** au premier tirage, B ou C sort 2 fois sur 10. Au deuxième tirage, il reste 8 candidats (l'autre bon objet et les 7 objets D de valeur 1), et le bon objet sort 1 fois sur 8. La probabilité de succès est donc 2/10 × 1/8 = 2,5 %.

Il faut un compromis : assez de hasard pour ne pas tomber sur A, mais assez de préférence pour éviter les objets D.

### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | 20 / 900 | 2,2 % |
| Glouton par densité (T = 0) | 0 / 900 | 0,0 % |
| T = 0,05 | 341 / 900 | 37,9 % |
| T = 0,15 | 503 / 900 | 55,9 % |
| T = 0,30 | 390 / 900 | 43,3 % |
| T = 0,70 | 121 / 900 | 13,4 % |
| T = 2 | 42 / 900 | 4,7 % |

Ces valeurs viennent de `resultats/mesures.csv` (somme des 3 graines pour chaque réglage). Les scores sont les densités normalisées par min-max.

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_T.png)

**Meilleur réglage essayé :** T = 0,15, avec 503 succès sur 900 (55,9 %). C'est environ 25 fois mieux que l'uniforme (2,2 %). Le glouton ne réussit jamais (0 %).

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

Une tentative réussit seulement si les deux premiers tirages sont bons : B ou C d'abord, puis l'autre. Le taux de succès est donc le produit de deux probabilités. Voici leur valeur exacte, calculée avec la formule du softmax :

| Réglage | A tiré en premier | B ou C tiré en premier | Bon objet au 2e tirage | Succès calculé |
|---|---|---|---|---|
| Uniforme | 10 % | 20 % | 12,5 % | 2,5 % |
| T = 0,05 | 62 % | 38 % | 100 % | 38 % |
| T = 0,15 | 42 % | 57 % | 99 % | 56,5 % |
| T = 0,30 | 35 % | 57 % | 77 % | 43,6 % |
| T = 0,70 | 22 % | 41 % | 35 % | 14,4 % |
| T = 2 | 14 % | 27 % | 19 % | 5,0 % |

*Premier tirage.* A a le meilleur score, donc il est tiré souvent quand T est petit. À T = 0,05, A sort 62 % du temps, et la tentative est perdue. Quand T augmente, B et C (score 0,94, proche de celui de A) sont tirés plus souvent. À T = 0,15, B ou C sort 57 % du temps.

*Deuxième tirage.* Après un objet de poids 3, A n'est plus admissible, car il ne rentre plus dans le sac. Il reste C et les 7 objets D. C a un score de 0,94 et les D un score de 0. Avec T petit, C est presque toujours choisi (99 % à T = 0,15). Quand T augmente, les D prennent la place : C n'est choisi que 77 % du temps à T = 0,30, puis 35 % à T = 0,70.

*Conclusion.* Quand T diminue, le premier tirage devient mauvais (on prend A). Quand T augmente, le deuxième tirage devient mauvais (on prend un D). Le sommet de la courbe est entre les deux. À T = 0,30, le premier tirage est aussi bon qu'à T = 0,15 (57 %), mais le deuxième est moins bon (77 % contre 99 %). À T = 0,05, c'est l'inverse. T = 0,15 est le meilleur réglage essayé parce que ses deux tirages sont bons en même temps.

Les mesures (503, 390, 341…) sont proches des valeurs calculées (56,5 % ≈ 509 sur 900, 43,6 % ≈ 392, 38 % ≈ 343). Les petits écarts viennent du hasard.

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

Le tirage softmax avec température serait réutilisable tel quel : on calcule les probabilités à partir des scores, puis on tire un token au hasard avec un seul nombre u, comme nous l'avons fait pour choisir un objet. Les scores ne viendraient plus de la densité d'un objet mais du modèle de langage lui-même, qui donne un score (appelé « logit ») à chaque token possible selon le texte déjà écrit.

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

Il n'y a pas de meilleure stratégie dans tous les cas : tout dépend de l'instance.

- **Sur `qualite_6`**, le glouton par densité est le meilleur : 900/900 (100 %), contre 751/900 (83,4 %) pour l'uniforme. Le glouton par valeur échoue totalement (0/900), car il prend d'abord le gros objet (9, 19) et n'a plus de place ensuite.
- **Sur `compromis_10`**, le glouton par densité échoue lui aussi (0/900), car il choisit toujours l'objet A, qui bloque le sac. L'uniforme est faible (20/900, soit 2,2 %), car il tire trop souvent les objets D inutiles.
- **Le meilleur réglage est le softmax à T = 0,15 : 503/900 (55,9 %)**, soit environ 25 fois mieux que l'uniforme. Il garde assez de hasard pour éviter le piège A, tout en préférant les bons objets B et C aux objets D.

En résumé : le glouton est excellent quand le meilleur score mène vraiment à la solution, mais il peut échouer à chaque fois quand le meilleur score est un piège. L'uniforme est trop dispersé. Une température modérée (ici T = 0,15) offre le meilleur compromis, et son réglage doit être trouvé par la mesure, instance par instance.

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| RANAIVOARIMANANA Kiady Harivelo | ChatGPT (GPT-6) |  Expliquer les notions de tirage uniforme et de Softmax, aider au débogage et à la vérification des résultats |  src/partie2.py  ( tentative_ponderee, probabilites_softmax,tentative_uniforme,  normaliser,premier_controle, analyse_qualite_6, question_5, question_6, mesures_qualite_6, mesures_compromis_10 , ecrire_csv) |
| RANDRIAMAMPANDRY Roberson | Claude (Anthropic), via claude.ai| Comprendre l'énoncé, coder, déboguer, vérifier les resultats | src/partie1.py (valider, choisir, tentative, solveur_budget). |
| RAZANADAMBO Harinony Aurlando | Claude (Anthropic), via claude.ai | Comprendre (surtout), coder, vérifier les résultats, faire les démarches (dépôt, rendu) | src/partie3.py, src/courbe.py, Questions 7 et 8, sections 5 (Lien avec l'IA) et 6 (Conclusion) du README |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. Randriamampadry Roberson Nandrianina (https://claude.ai/share/1dfc9ac4-7d96-443d-b19b-b04a637acf85)
2. Kiady , https://chatgpt.com/c/6b114f18-330c-83ea-9f06-f54431fc43df
3. Aurlando, https://claude.ai/share/a1136bbe-23b8-455e-81a7-ac46fe940c3d

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Partie 1 : code (src/partie1.py) et README | Les fonctions valider, choisir, tentative, solveur_budget, taux_succes ; les tableaux et calculs (602/900, 188/206/208) | Chemin des instances corrigé après une FileNotFoundError ; commentaires reformulés pour mieux les comprendre ; phrases du README raccourcies et reformulées avec nos mots, surtout l'explication de INCONNU | Version avec chemin relatif instances/cours_3.json (elle plantait quand on lançait depuis src/) ; mention de la programmation dynamique (trop éloignée de ce que nous avons fait) |
| Partie2|Les formules de calcul des scores par valeur et densité, ainsi que le principe de sélection Softmax. | Les réponses ont été ajustées et intégrées à notre programme Python afin de répondre aux exigences de l’exercice. Nous avons également réalisé des tests pour vérifier le fonctionnement du programme et comparer les différentes stratégies| Nous n’avons pas rejeté de réponse, car les suggestions reçues nous ont servi de base pour avancer dans notre travail|
| Partie 3 et courbe (src/partie3.py, src/courbe.py) | Le principe de mesure : mêmes graines (101, 202, 303), 300 tentatives par graine, une ligne par réglage et par graine dans le CSV ; le tracé de la courbe avec échelle logarithmique | Code adapté à notre organisation de dépôt (chemins, noms de fichiers) ; explications du tableau « A tiré en premier / bon objet au 2e tirage » reformulées avec nos mots pour bien les comprendre | Aucune réponse rejetée en entier |
| Sections 5 et 6 du README | Les idées générales : le softmax réutilisable pour choisir un token, et la conclusion en 3 points | Phrases raccourcies et simplifiées ; tous les chiffres remplacés ou vérifiés avec nos tableaux (751/900, 900/900, 20/900, 503/900) | Aucune |


### Comment nous avons vérifié

Nous avons travaillé chacun de notre côté (partie 1, partie 2, partie 3), puis nous avons rassemblé le tout et vérifié ensemble que les résultats étaient cohérents. Nous avons utilisé trois méthodes :

- **Calculs à la main** : la probabilité de succès sur `cours_3` (2/3), les probabilités softmax de la question 5, et pour `compromis_10` la probabilité de tirer A, puis B ou C, puis le bon objet au deuxième tirage.
- **Comparaison avec la théorie** : nous avons comparé nos mesures aux valeurs calculées. Sur `cours_3`, 602/900 (0,669) pour 2/3 attendu. Sur le tirage pondéré, les fréquences observées sont proches des probabilités attendues (par exemple 0,5347 observé pour 0,5350 attendu pour l'objet A).
- **Relecture croisée** : chacun a relu le code des autres, ce qui a permis de repérer des incohérences entre nos fichiers.

**Erreur repérée dans une réponse d'IA :** en comparant nos mesures à notre théorie, nous avons vu des écarts : 401 succès au lieu de 343 pour T = 0,05, et 311 au lieu de 392 pour T = 0,30. Nous avons cherché l'origine de ces écarts et trouvé une vraie erreur dans la fonction `normaliser` de `partie2.py` (code généré avec l'aide d'une IA) : elle divisait chaque score par le maximum (`q / max`), alors que l'énoncé demande la normalisation min-max, `(q − min) / (max − min)`. Sur `compromis_10`, les deux formules ne donnent pas les mêmes scores : avec min-max, les objets D (densité 1/3) passent à 0, alors qu'avec `q / max` ils gardent un score non nul. Cela change les probabilités du softmax et donc tous les taux mesurés. Nous avons corrigé la fonction, relancé toutes les mesures et régénéré le CSV et la courbe. Après correction, nos mesures (341, 503, 390 succès) sont de nouveau proches des valeurs calculées à la main (343, 509, 392).

Nous avons aussi corrigé d'autres incohérences plus petites entre nos fichiers (partie 1, partie 2 et courbe) et nous avons relancé tout le code avant de rendre. Cette erreur nous a montré qu'il ne faut jamais faire confiance au code d'une IA sans le vérifier : nos calculs à la main nous ont permis de la détecter.

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| RANDRIAMAMPANDRY Roberson Nandrianina | Partie 1 : src/partie1.py (valider, choisir, tentative, solveur_budget, taux_succes) ; |
| RANAIVOARIMANANA Kiady Harivelo  | Partie 2 : src/partie2.py tentative_ponderee(), probabilites_softmax(), tentative_uniforme() et normaliser() |
| RAZANADAMBO Harinony Aurlando | Partie 3 : src/partie3.py (réglages et mesures sur compromis_10) et src/courbe.py (courbe du taux de succès en fonction de T) ; rédaction des sections 5 (Lien avec l'IA) et 6 (Conclusion) ; mise en place du dépôt GitHub et du rendu |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

- Le cours (présentation) du professeur : https://docs.google.com/presentation/d/1uvuajwFhHwsw49rRsZfw-dIH1RcM3XYU/edit?slide=id.p1#slide=id.p1
- L'énoncé et le dépôt du sujet : github.com/AndryRAB/hackathon-sac-a-dos

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| RANAIVOARIMANANA Kiady Harivelo | 03-12-2026 |
| RANDRIAMAMPANDRY Roberson Nandrianina | 03-12-2026 |
| RAZANADAMBO Harinony Aurlando | 03-12-2026 |
