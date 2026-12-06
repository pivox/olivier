# A12 — Expérimenter, nettoyer les données et décider avec une incertitude

[Accueil](../../README.md) · [بالتونسي](../tn/A12-experimentation-donnees.md) · [Données et dictionnaire](../../donnees/A12-NOTICE.md) · [Calculateur Python](../../calculs/essai.py)

## Objectif et prérequis

Les modules 28 et 29 expliquaient pourquoi une observation ne démontre pas une cause. Ici, tu réalises toute la chaîne : question, plan, unité expérimentale, données brutes, corrections, estimation d'effet, intervalle et décision économique. Tu travailles sur des **données synthétiques**, jamais présentées comme des résultats tunisiens mesurés. Les conclusions n'autorisent aucune nouvelle conduite d'irrigation.

Prévois un tableur ou Python 3, puis un échange avec un agronome et, pour une étude confirmatoire, un statisticien. Le livrable est un rapport reproductible : une autre personne doit comprendre ce qui a été fait, refaire les calculs et identifier les limites sans te demander de reconstituer l'histoire.

## 1. Poser une question que le plan peut traiter

Dans le cas fictif, A représente la conduite actuelle, B un pilotage différent. La question principale est : « Quelle différence de rendement d'olives observe-t-on entre B et A dans ces conditions ? » La consommation d'eau d'irrigation et la marge sont des critères secondaires annoncés. Il ne faut pas sélectionner après les résultats le seul indicateur favorable et le présenter comme l'objectif initial.

Avant la campagne, écris les modalités, les conditions d'arrêt, la date de mesure, les surfaces, la variable principale et l'effet jugé utile. Un programme réel de pilotage se définit avec les contraintes agronomiques et hydrauliques ; « utiliser une sonde » ne décrit pas une intervention reproductible. Il faut notamment préciser qui lit l'information et comment elle transforme une décision.

Si la vraie question est « économiser de l'eau sans perdre plus qu'une quantité acceptable », elle demande un raisonnement de **non-infériorité** avec une marge acceptable fixée avant l'essai. Ne transforme pas après coup une absence de différence significative en preuve d'équivalence.

## 2. Choisir l'unité expérimentale et bloquer l'hétérogénéité

Le plan fictif comprend huit blocs. Chaque bloc réunit deux parcelles comparables ; l'une reçoit A, l'autre B par tirage au sort. Chaque unité possède une surface mesurée de **0,1 ha**, avec vingt arbres suivis dans ce cas. Le traitement doit pouvoir être appliqué séparément ; si une seule vanne commande toutes les parcelles B, l'indépendance du dispositif serait à revoir.

Les blocs sont définis avant les résultats, par exemple selon un gradient de sol ou de position. Comparer A et B à l'intérieur de chaque bloc limite la confusion avec cette hétérogénéité. La randomisation évite de placer systématiquement B dans la position que l'on juge meilleure. Les plans en blocs sont décrits par le NIST [S1]. Le journal fournit une affectation fictive reproductible, pas une preuve d'exécution sur terrain.

Trois prélèvements de fruits dans une parcelle sont des **sous-échantillons**, pas trois nouvelles parcelles indépendantes. Les seize parcelles et leurs quarante-huit sous-échantillons ne donnent pas quarante-huit répétitions du traitement. Pour l'analyse appariée retenue, on calcule **huit différences**, une par bloc. C'est l'erreur de pseudoréplication à éviter.

Prévois des bordures, une distribution d'eau indépendante et des règles de récolte cohérentes. Si les racines, l'eau ou une intervention traversent les limites, note le risque d'interférence. Répéter une mesure plusieurs fois réduit parfois une erreur de mesure ; cela n'augmente pas automatiquement la diversité des situations testées.

## 3. Organiser la donnée avant la mesure

Un dictionnaire décrit chaque colonne : identifiant, unité, méthode, fréquence, valeurs possibles et sens d'une cellule vide. Sépare la donnée brute, le journal de corrections et le fichier destiné au calcul. Conserve le brut même lorsque l'erreur paraît évidente ; une personne doit pouvoir retrouver ce qui a changé et pourquoi.

L'identifiant de parcelle est différent de l'identifiant de saisie. Une copie peut recevoir un nouvel identifiant tout en représentant la même parcelle. La clé « bloc + traitement » doit donc être unique dans ce plan. Les dates, opérateurs, étalonnages, incidents et écarts au protocole appartiennent au dossier, même s'ils ne deviennent pas tous des colonnes du petit exemple.

Définis aussi le dénominateur. Une récolte de 400 kg mesurée sur 0,1 ha donne 4 000 kg/ha. Diviser par toute la surface traitée si seule une partie a été récoltée fausserait le résultat. Des arbres manquants ne se corrigent pas en changeant silencieusement le nombre d'arbres après l'essai.

## 4. Nettoyer avec une preuve, pas avec une préférence

Le [fichier brut](../../donnees/A12-essai-brut.csv) contient dix-sept lignes pour seize unités, avec quatre situations pédagogiques :

| Situation | Traitement documenté | Ce qu'il ne faut pas faire |
|---|---|---|
| r05 indique 3 800 kg ; la pièce fictive P03A indique 380 | Corriger 3 800 en 380 dans le journal | Diviser toute valeur élevée par dix sans preuve |
| r08 indique 554 000 **g** | Convertir en 554 kg en conservant la trace | Lire la valeur comme des kilogrammes |
| r10 n'a pas d'eau ; la fiche fictive C05B donne 155 m³ | Récupérer cette donnée documentée | Remplacer une absence par zéro ou par la moyenne |
| r17 copie techniquement r14 | Exclure la copie après comparaison | Supprimer une parcelle réelle parce qu'elle ressemble à une autre |

Les pièces du cas sont représentées dans la notice ; aucune pièce terrain réelle n'existe. En situation réelle, si la source manque, l'information reste inconnue. Une erreur de saisie corrigée n'est pas la même chose qu'une **imputation**, qui estime une valeur absente selon un modèle et ajoute des hypothèses.

Le rendement de B est inférieur à A dans les blocs 3 et 6. Ces résultats restent dans l'analyse. Une valeur négative pour l'effet recherché n'est pas une erreur. Les valeurs atypiques déclenchent une investigation ; elles ne sont pas supprimées pour réduire la variance ou obtenir un test favorable.

Le script contrôle les anciennes valeurs du journal, les unités, les surfaces positives, les doublons et les blocs complets. Sans corrections, il s'arrête sur l'information manquante. Pour un vrai jeu partiellement incomplet, une analyse spécifique peut conserver certaines variables disponibles ; l'outil fourni exige ici un dossier complet pour calculer ensemble rendement, eau et marge.

## 5. Reconstituer les effets par bloc

Après nettoyage, on divise récolte et eau de chaque parcelle par sa surface. On calcule (d_i = rendement_{B,i}-rendement_{A,i}), puis l'économie d'irrigation (e_i = eau_{A,i}-eau_{B,i}). Les signes positifs représentent respectivement plus de récolte et moins d'eau distribuée.

| Bloc | A, kg d'olives/ha | B, kg d'olives/ha | Différence B − A | Économie d'irrigation, m³/ha |
|---|---:|---:|---:|---:|
| 1 | 4 000 | 4 180 | 180 | 300 |
| 2 | 4 600 | 4 860 | 260 | 200 |
| 3 | 3 800 | 3 720 | −80 | 350 |
| 4 | 5 200 | 5 540 | 340 | 250 |
| 5 | 4 300 | 4 420 | 120 | 300 |
| 6 | 4 900 | 4 740 | −160 | 400 |
| 7 | 4 100 | 4 520 | 420 | 200 |
| 8 | 4 700 | 4 740 | 40 | 400 |

Les moyennes de rendement sont **4 450** et **4 590 kg/ha**. La différence moyenne vaut **140 kg/ha**, soit 3,15 % de la moyenne A. Ce pourcentage n'est pas la moyenne des huit pourcentages calculés séparément ; les dénominateurs diffèrent.

Trace d'abord les deux valeurs de chaque paire, puis les huit différences avec une ligne à zéro. Un simple histogramme de deux moyennes cacherait les blocs négatifs et la dispersion. Examine la position, les incidents et la cohérence des unités avant de demander au logiciel un test statistique.

## 6. Distinguer dispersion et précision de la moyenne

Pour les différences, le NIST présente les statistiques appariées suivantes [S2] :

$$\bar d=\frac{\sum d_i}{n},\qquad s_d=\sqrt{\frac{\sum(d_i-\bar d)^2}{n-1}},\qquad SE=\frac{s_d}{\sqrt n}$$

Ici, (n=8), (ar d=140), (s_d=201,14) kg/ha et (SE=71,11) kg/ha. L'écart-type décrit la dispersion des différences entre blocs ; l'erreur-type décrit la précision estimée de leur moyenne dans le modèle. Ce ne sont pas deux noms pour la même quantité.

L'intervalle bilatéral de Student à 95 % est :

$$IC_{95\%}=\bar d\pm t_{0,975;n-1}\times SE$$

Avec sept degrés de liberté, le quantile arrondi du NIST vaut **2,365** [S3]. On obtient **[−28,18 ; 308,18] kg/ha**. Le calcul de (t=140/71,11) donne **1,969**, inférieur à 2,365 en valeur absolue. Dans le modèle retenu, le test bilatéral au seuil de 5 % ne rejette donc pas l'effet moyen nul.

Cela ne prouve ni l'absence d'effet ni l'égalité des deux pratiques. Les données restent compatibles, selon ce modèle, avec une petite baisse comme avec une hausse utile. La moyenne favorable ne suffit pas à affirmer une augmentation démontrée.

## 7. Interpréter les limites avant la décision

L'intervalle suppose des différences indépendantes entre blocs, une attribution pertinente et une distribution des erreurs compatible avec l'analyse. Avec huit blocs, une distribution très asymétrique ou une valeur extrême mérite une revue ; un test automatique de normalité ne répare pas un mauvais dispositif. Le plan, les graphiques et la connaissance du terrain priment.

Dans l'interprétation fréquentiste, 95 % caractérise la couverture de la procédure sur des répétitions du plan sous ses hypothèses. Cela ne signifie pas que 95 % des arbres auront un effet dans l'intervalle. Ce n'est pas non plus un intervalle de prédiction pour une nouvelle exploitation. Les différences entre saisons, variétés et sites ne sont pas couvertes par magie.

Une p-valeur ne donne ni la taille utile de l'effet ni la probabilité que l'hypothèse soit vraie ; l'ASA insiste sur ces distinctions [S4]. Tester vingt indicateurs puis n'annoncer que celui qui « passe » augmente le risque de conclusions trompeuses. Ici, rendement principal et résultats secondaires doivent être présentés ensemble, avec leur statut exploratoire.

Si les mêmes parcelles sont suivies plusieurs années, les observations répétées ne sont pas indépendantes. Il faut un modèle qui représente cette structure, par exemple des effets de parcelle et de campagne, au lieu de déclarer artificiellement vingt-quatre nouveaux blocs indépendants.

## 8. Eau et marge : calculer la décision au bon niveau

L'eau d'irrigation moyenne passe de **1 850 à 1 550 m³/ha**, soit une économie moyenne de **300 m³/ha**, ou 16,22 % relativement à A. Son intervalle dans le même cadre apparié vaut **[232,96 ; 367,04] m³/ha**. Il s'agit d'eau distribuée selon les compteurs fictifs, pas d'une mesure directe d'évapotranspiration ni d'économie à l'échelle d'un bassin.

Hypothèses économiques synthétiques : prix des olives 1,20 DT/kg, coût marginal de récolte 0,20 DT/kg, coût marginal d'eau 0,50 DT/m³ et coût annuel additionnel de pilotage 80 DT/ha. Pour chaque bloc :

$$\Delta M_i=d_i(1,20-0,20)+e_i\times0,50-80$$

Les marges supplémentaires par bloc sont **250 ; 280 ; 15 ; 385 ; 190 ; −40 ; 440 ; 160 DT/ha**. La moyenne vaut **210 DT/ha** et l'intervalle **[71,00 ; 349,00]**. On a calculé la marge de chaque paire avant son intervalle, ce qui conserve la relation observée entre rendement et eau. Additionner des intervalles indépendants sans examiner cette relation serait une autre analyse.

Cet intervalle est **conditionnel aux prix et coûts fixés**. Il n'inclut ni les variations futures du marché ni les erreurs systématiques des compteurs. Avec un coût marginal d'eau de 0,10 au lieu de 0,50, la marge moyenne tombe à **90 DT/ha**, avec intervalle **[−72,21 ; 252,21]**. Une facture d'eau majoritairement fixe ne se transforme pas entièrement en économie quand le volume baisse.

La conclusion raisonnable est de poursuivre une vérification ciblée de B, avec une marge de décision définie et un coût de mesure acceptable. Le cas ne démontre pas un gain généralisable à toutes les oliveraies.

## 9. Préparer la taille du prochain essai

Le nombre de répétitions dépend de l'effet utile, de la variabilité et des risques d'erreur acceptés. Une approximation normale pour un test bilatéral utilise [S5] :

$$n\approx\left(\frac{(1,96+0,84)\sigma_d}{\delta}\right)^2$$

Si l'on veut repérer un effet de **150 kg/ha**, avec une puissance indicative de 80 %, un seuil de 5 % et une dispersion supposée de 201,14, on obtient **14,10**, soit au moins quinze paires par cette approximation. Ce n'est pas le dimensionnement final : l'estimation de dispersion est incertaine, les petits échantillons demandent un calcul adapté à Student, et des pertes de parcelles doivent être anticipées.

La puissance ne se lit pas en comptant les arbres : ajouter cent fruits à chaque prélèvement n'ajoute pas cent unités indépendantes. Un meilleur blocage, une mesure plus précise ou davantage de blocs peuvent répondre à des limites différentes. Le prochain essai doit choisir le levier correspondant à la source réelle d'incertitude.

## 10. Cas capteur : une correction doit être validée ailleurs

Le [CSV capteurs](../../donnees/A12-capteurs.csv) est indépendant de l'essai. Il compare une humidité volumique de référence et une sonde, en m³/m³. Quatre points servent à estimer un biais moyen : 0,02 ; 0,03 ; 0,02 ; 0,03, soit **+0,025 m³/m³**, c'est-à-dire 2,5 points de pourcentage volumique. Une correction additive soustrait donc 0,025.

Sur les deux points réservés à la validation, les erreurs brutes sont 0,02 et 0,04. La racine de l'erreur quadratique moyenne, ou RMSE, vaut :

$$RMSE=\sqrt{\frac{\sum erreur_i^2}{n}}$$

Elle passe de **0,03162** avant correction à **0,01118 m³/m³** après correction, avec erreurs −0,005 et +0,015. Cette amélioration pédagogique ne valide pas commercialement une sonde : deux points sont insuffisants, et ils sont même au-delà de la plage de référence utilisée pour ajuster le biais. Il faut couvrir la plage réelle, les sols, les températures et les conditions pertinentes, tout en quantifiant la référence elle-même.

Le NIST décrit l'étalonnage comme une comparaison à une référence et rappelle que dérive ou variation de comportement peuvent invalider une correction [S6–S7]. Un biais corrigé ne supprime pas la dispersion ni les changements dans le temps. Évaluer uniquement les points utilisés pour calculer la correction donnerait une impression de performance trop favorable.

## 11. Relier capteurs, cartes et modèles à une décision

Une couche satellite estime une variable définie à une résolution et une période données. WaPOR propose notamment des couches d'évapotranspiration et de productivité avec des métadonnées et niveaux de résolution distincts [S8]. Une estimation d'évapotranspiration n'est pas le relevé d'un compteur d'irrigation : pluie, réserve du sol et autres flux interviennent.

Pour un pixel hypothétique de 100 m × 100 m, la surface représente **1 ha**, dix fois la surface mesurée de notre parcelle de 0,1 ha. Le pixel peut mélanger A, B et un voisin. Il ne fournit pas dix répétitions et ne remplace pas la récolte pesée. Vérifie projection, contour, résolution, date, facteur d'échelle, qualité et valeurs manquantes avant d'interpréter une carte.

Pour un modèle d'image ou d'alerte, sépare les ensembles d'apprentissage et de validation par unités réellement indépendantes. Des images différentes du même arbre réparties entre les deux ensembles peuvent laisser passer la même information. Une validation dans une autre campagne ou un autre site répond à une question plus exigeante. Mesure ensuite faux positifs, faux négatifs, coût de vérification et décision effectivement changée ; un pourcentage d'exactitude global ne suffit pas.

## 12. Exercices corrigés

### Exercice 1 — Retrouver les dénominateurs

Recalcule le rendement de r08 et le nombre de différences indépendantes utilisées dans l'analyse.

<details><summary>Corrigé argumenté</summary>

554 000 g = 554 kg ; 554 / 0,1 = **5 540 kg/ha**. Il existe seize unités réparties dans huit blocs, donc **huit différences** B − A pour cette analyse. La conversion d'unité et les sous-échantillons n'ajoutent aucune répétition.

</details>

### Exercice 2 — Expliquer un résultat non significatif

Un collègue affirme : « L'intervalle contient zéro, donc A et B sont identiques ». Réponds avec les chiffres.

<details><summary>Corrigé argumenté</summary>

L'effet estimé est **+140 kg/ha** et l'intervalle **[−28,18 ; 308,18]**. La procédure ne permet pas de rejeter l'effet nul au seuil retenu, mais elle laisse aussi compatibles des effets non nuls. Démontrer une équivalence demanderait des marges et un plan prévus pour cette question.

</details>

### Exercice 3 — Calculer une marge négative

Dans le bloc 6, B produit 160 kg/ha de moins et économise 400 m³/ha. Retrouve la marge aux hypothèses de base.

<details><summary>Corrigé argumenté</summary>

−160 × (1,20 −0,20) + 400 × 0,50 −80 = **−40 DT/ha**. L'économie d'eau ne compense pas entièrement la perte de contribution des olives et le coût de pilotage. Conserver ce bloc montre la variabilité que la moyenne seule cacherait.

</details>

### Exercice 4 — Une correction suspecte

Sans la pièce fictive P03A, aurait-on le droit de remplacer 3 800 par 380 parce que les autres récoltes sont plus faibles ?

<details><summary>Corrigé argumenté</summary>

Non. La valeur déclenche une recherche sur la surface, l'unité, le ticket et la saisie. Sans justification, on marque l'incertitude et on prépare une analyse adaptée ; on ne reconstruit pas un chiffre avantageux. Le journal fourni rend la correction possible dans cet exercice précisément parce que son information de source est définie.

</details>

### Exercice 5 — Un capteur « précis à 1 % »

La RMSE de validation vaut 0,01118 m³/m³. Peut-on annoncer « précision 1 % sur tous les sols » ?

<details><summary>Corrigé argumenté</summary>

Non : l'unité correspond à environ **1,118 point de pourcentage volumique**, pas à une erreur relative universelle de 1 %. La statistique repose sur deux valeurs synthétiques et un domaine limité. Elle ne démontre ni stabilité temporelle ni transfert entre sols.

</details>

## 13. Travail pratique et critères de réussite

Exécute le script, reproduis la conversion de r08, la moyenne de huit différences et un intervalle. Lance ensuite `--cout-eau 0.10` et explique ce qui change. Le script ne modifie pas les fichiers, n'impute pas une donnée absente et n'exclut pas les différences défavorables.

Prépare sur un plan de parcelle un futur essai avec un professionnel : unité d'application, blocs, randomisation, bordures, mesure, critères et analyse prévue. Le dossier réussit si le brut reste intact, chaque correction possède une justification, le nombre de répétitions est correct et le rapport sépare effet, incertitude, utilité économique et portée. La reproductibilité du calcul est nécessaire ; elle ne remplace pas la validité du dispositif.

## Sources primaires et portée

Vérifiées le 6 décembre 2026 ; aucun tableau de résultats n'est repris des sources.

- **[S1]** NIST, plans en blocs randomisés : [Méthode](https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm).
- **[S2]** NIST, observations appariées : [Formules et test](https://www.itl.nist.gov/div898/handbook/prc/section3/prc311.htm).
- **[S3]** NIST, quantiles de Student : [Table](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm).
- **[S4]** American Statistical Association, déclaration sur les p-valeurs, 2016 : [PDF officiel](https://www.amstat.org/asa/files/pdfs/P-ValueStatement.pdf).
- **[S5]** NIST, taille d'échantillon et puissance : [Méthode et limites](https://itl.nist.gov/div898/handbook/prc/section2/prc222.htm).
- **[S6]** NIST, principes d'étalonnage : [Documentation](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc31.htm).
- **[S7]** NIST, limites et dérives d'étalonnage : [Documentation](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc364.htm).
- **[S8]** FAO, données et métadonnées WaPOR : [Portail officiel](https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en).

## Niveau atteint et validation encore nécessaire

Tu peux nettoyer un jeu documenté, respecter l'unité expérimentale, calculer une différence et son intervalle, puis formuler une décision conditionnelle. Il reste à démontrer l'exécution correcte d'un essai réel, choisir un modèle adapté aux données et vérifier la reproductibilité sur plusieurs campagnes et sites. Une conclusion professionnelle demande autant de rigueur dans le terrain et la mesure que dans le logiciel.
