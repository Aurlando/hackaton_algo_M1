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
| **Date du dernier commit** | 01-12-2026 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | … |
| **Bibliothèques utilisées** (et pourquoi) | … |
| **Générateur pseudo-aléatoire** | … (lequel, comment il est initialisé) |
| **Graines** | … |
| **Tentatives par graine et par réglage** | … |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
…
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
…
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

…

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

-Si A est tiré (poids 4), il reste 2 de capacité : ni B ni C ne tient → échec.\
-Si B est tiré (poids 3), il reste 3 : C tient, A (poids 4) non. Seul C → on obtient {B, C} → succès.\
-Si C est tiré (poids 3), il reste 3 : B tient, A (poids 4) non. Seul C → on obtient {C, B} → succès.

Donc P(succès) = 2/3 = 0,667.

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : …
- Ce que vérifie notre fonction de validation, dans quel ordre : …
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : …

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

Pour chaque candidat i, on calcule d’abord m = max(qᵢ), puis aᵢ = exp((qᵢ-m)/T) et Pᵢ = aᵢ / Σ aⱼ. On tire u dans [0,1[, puis on parcourt les candidats par ordre croissant en ajoutant Pᵢ au cumul ; l’objet choisi est celui dont le cumul devient strictement supérieur à u. À cause des arrondis, le cumul affiché peut rester légèrement inférieur à 1 ou ne pas dépasser u en fin de liste ; on retombe alors sur le dernier candidat comme sécurité.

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


### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---:|---:|
| Uniforme | … | … |
| Glouton par densité (T = 0) | … | … |
| T = 0,05 | … | … |
| T = 0,15 | … | … |
| T = 0,30 | … | … |
| T = 0,70 | … | … |
| T = 2 | … | … |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](chemin/vers/notre_courbe.png)

**Meilleur réglage essayé :** …

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

…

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

…

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

…

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| Kiady | ChatGPT (GPT-6) |  Expliquer les notions de tirage uniforme et de Softmax, aider au débogage et à la vérification des résultats | Partie 2 : « Du score au tirage » — fonctions  tentative_ponderee(), probabilites_softmax(),tentative_uniforme(),  normaliser(),premier_controle(), analyse_qualite_6(), question_5(), question_6(), mesures_qualite_6(), mesures_compromis_10()ecrire_csv() ; questions 4, 5 , 6 , 7 et 8 |
| RANDRIAMAMPANDRY Roberson | Claude (Anthropic), via claude.ai| Comprendre l'énoncé, coder, déboguer, vérifier les resultats | src/partie1.py (valider, choisir, tentative, solveur_budget). |
| Kiady | ChatGPT (GPT-6) |  Expliquer les notions de tirage uniforme et de Softmax, aider au débogage et à la vérification des résultats | Partie 2 : « Du score au tirage » — fonctions  tentative_ponderee(), probabilites_softmax(),tentative_uniforme(),  normaliser(),premier_controle(), analyse_qualite_6(), question_5(), question_6(), mesures_qualite_6(), mesures_compromis_10()ecrire_csv() ; questions 4, 5 ,6 |
|---|---|---|---|
|---|---|---|---|
### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. …
2. Randriamampadry Roberson Nandrianina (https://claude.ai/share/1dfc9ac4-7d96-443d-b19b-b04a637acf85)
1. Kiady , https://chatgpt.com/c/6b114f18-330c-83ea-9f06-f54431fc43df
2. …

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Partie 1 : code (src/partie1.py) et README | Les fonctions valider, choisir, tentative, solveur_budget, taux_succes ; les tableaux et calculs (602/900, 188/206/208) | Chemin des instances corrigé après une FileNotFoundError ; commentaires reformulés pour mieux les comprendre ; phrases du README raccourcies et reformulées avec nos mots, surtout l'explication de INCONNU | Version avec chemin relatif instances/cours_3.json (elle plantait quand on lançait depuis src/) ; mention de la programmation dynamique (trop éloignée de ce que nous avons fait) |
| Kiady | Les formules de calcul des scores par valeur et densité, ainsi que le principe de sélection Softmax. | Les réponses ont été ajustées et intégrées à notre programme Python afin de répondre aux exigences de l’exercice. Nous avons également réalisé des tests pour vérifier le fonctionnement du programme et comparer les différentes stratégies| Nous n’avons pas rejeté de réponse, car les suggestions reçues nous ont servi de base pour avancer dans notre travail|
| … | … | … | … |
| … | … | … | … |

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

…

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| RANDRIAMAMPANDRY Roberson Nandrianina | Partie 1 : src/partie1.py (valider, choisir, tentative, solveur_budget, taux_succes) ; |
| Kiady | Resolution de la partie 2 de l'exercice et développement des fonctions tentative_ponderee(), probabilites_softmax(), tentative_uniforme() et normaliser(). Réalisation des tests des questions 4, 5 et 6, comparaison des stratégies et analyse des résultats sur les instances qualite_6 et compromis_10.
| … | … |
| … | … |

---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| … | … |
| … | … |
| … | … |
