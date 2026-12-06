# A05 — Construire le bilan hydrique et vérifier le réseau d’irrigation

[بالتونسي](../tn/A05-irrigation-bilan-hydraulique.md) · [Cours initial : irrigation](../../formation/fr/11-irrigation.md)

## Ce que vous allez savoir faire

Vous allez transformer des mesures de sol et de météo en un calendrier révisable, vérifier si le réseau peut réellement l’exécuter, puis interpréter une analyse d’eau sans confondre salinité et infiltration. Prérequis : hectares, mètres cubes, pourcentages, distinction entre réserve d’eau et débit. Les données de ce dossier sont **entièrement fictives et pédagogiques**. Elles ne décrivent aucune exploitation tunisienne observée et ne constituent ni un dimensionnement de chantier ni un conseil d’irrigation.

L’exercice suppose un verger adulte de 4 ha, composé de deux secteurs de 2 ha. Il représente la zone racinaire par un réservoir homogène. Un sol stratifié, un bulbe très localisé, une nappe proche ou des racines réparties irrégulièrement exigent un modèle et des mesures complémentaires. L’évaluation professionnelle porte sur les hypothèses autant que sur les résultats.

## 1. Construire les entrées avant de calculer

Dessinez le verger : secteurs, altitudes, textures, zones basses, source d’eau et compteur. Séparez les unités dont le sol ou le fonctionnement hydraulique diffère. Pour chacune, documentez profondeur des horizons, éléments grossiers, obstacle à l’enracinement et position des goutteurs. La profondeur d’une fosse n’est pas automatiquement la profondeur exploitée par les racines.

Le bilan réclame une réserve initiale, pas seulement la pluie depuis janvier. On peut estimer cette réserve avec des mesures d’humidité volumique interprétées par horizon. Une sonde doit être installée dans une zone représentative, comparée à une méthode de référence et accompagnée d’une description de sa position par rapport au goutteur. Un point humide sous l’émetteur ne représente pas tout l’interrang. Deux profondeurs aident à distinguer recharge superficielle et passage d’eau sous les racines.

L’évapotranspiration de référence, **ET0**, décrit la demande climatique d’une surface de référence ; elle ne mesure pas directement la consommation de votre olivier. Vérifiez la station, les unités, les jours manquants et l’exposition. L’ET du verger dépend ensuite du couvert, du sol mouillé et du stress. La distinction entre évaporation du sol et transpiration conduit aux coefficients doubles ; un coefficient global reste une simplification à vérifier [S1]. Dans notre calcul, **ETc = 0,65 × ET0** ; 0,65 est une hypothèse globale fictive intégrant le couvert. On ne la multiplie donc pas une seconde fois par un coefficient de couverture.

Toutes les lames d’eau sont exprimées en millimètres **par hectare de verger entier** : 1 mm sur 1 ha = 10 m³. Une lame exprimée sur la seule surface mouillée ne se compare pas directement à ces valeurs. La pluie enregistrée au pluviomètre, la pluie ayant traversé le feuillage et la pluie effectivement infiltrée sont trois quantités différentes. Pour l’exercice, 80 % de la pluie entre dans le réservoir ; ce coefficient constant sert à rendre les calculs reproductibles, pas à caractériser les pluies tunisiennes.

## 2. Réserve utilisable, déficit et déclenchement

La capacité au champ correspond à l’état après diminution du drainage gravitaire ; le point de flétrissement fournit une borne conventionnelle inférieure. Leur différence, multipliée par la profondeur racinaire, définit l’eau disponible, **TAW**, aussi appelée réserve utile. La part consommable avant le seuil de stress du modèle est **RAW = p × TAW** [S1]. Le paramètre `p` dépend du contexte ; ce n’est pas une constante universelle de l’olivier.

Supposons que les teneurs volumiques décrivent ici la **terre fine**, que les cailloux ne stockent pas d’eau utilisable et que leurs volumes s’additionnent :

| Paramètre fictif | Valeur | Sens |
|---|---:|---|
| Humidité à la capacité au champ | 0,28 m³/m³ | Terre fine |
| Humidité au point de flétrissement | 0,13 m³/m³ | Même méthode et même matériau |
| Profondeur racinaire effective | 0,60 m | Hypothèse à vérifier au profil |
| Fraction volumique de cailloux | 0,10 | Non déjà intégrée aux humidités |
| Fraction `p` | 0,45 | Choix pédagogique |
| Déficit initial `D` | 25 mm | Eau manquante pour revenir à la capacité au champ |

`TAW = 1 000 × (0,28 − 0,13) × 0,60 × (1 − 0,10) = 81 mm`.

`RAW = 0,45 × 81 = 36,45 mm`.

Si les humidités avaient déjà été rapportées au volume total incluant les cailloux, appliquer encore 0,90 compterait deux fois leur effet. Sur un profil à plusieurs horizons, calculez la contribution de chacun puis additionnez seulement les couches effectivement exploitées. Une erreur de profondeur de 0,20 m modifierait ici TAW de 27 mm : cette incertitude mérite plus d’attention que la troisième décimale du résultat.

La réserve disponible initiale vaut `81 − 25 = 56 mm`. Plus le déficit augmente, plus le réservoir se vide. Ne confondez donc pas « déficit de 30 mm » et « stock de 30 mm ».

## 3. Faire un vrai bilan quotidien

La conservation de l’eau s’écrit, pour notre réservoir :

`variation du stock = pluie infiltrée + irrigation infiltrée − ET réelle − drainage profond`.

Nous négligeons remontée capillaire et mouvements latéraux. Le ruissellement a déjà été retranché pour obtenir la pluie infiltrée. Le drainage est soustrait **une seule fois**. Un bilan plus complet doit expliciter les flux supplémentaires ; les ajouter discrètement à un coefficient « efficace » rendrait le contrôle impossible.

Voici l’ordre de calcul adopté, identique dans le fichier et le corrigé :

1. Partir du déficit de fin de la veille.
2. Introduire la pluie infiltrée. Le surplus au-delà de la capacité au champ devient drainage ; le déficit ne peut être négatif.
3. Calculer ETc du jour. Si le déficit après pluie augmenté d’ETc dépasserait 36,45 mm, programmer une irrigation.
4. Cette irrigation vise un déficit de 20 mm, mais ne dépasse jamais 8 mm nets par jour. Prendre le minimum entre 8 et la quantité nécessaire pour atteindre 20.
5. Soustraire l’irrigation du déficit, ajouter ETc et vérifier le déficit final.

L’ordre est une convention de calcul journalier, pas l’affirmation que toute pluie arrive avant l’aube. Une pluie tardive ou un très long tour d’eau demande un pas horaire. Une prévision de pluie incertaine ne doit pas être inscrite comme une observation certaine. Ici, les données sont connues pour résoudre l’exercice et aucun déficit final ne dépasse RAW ; cela ne prouve pas l’absence de stress à toute heure sur une vraie parcelle.

### Cas résolu : quatorze jours

Les entrées complètes sont dans [A05-meteo.csv](../../donnees/A05-meteo.csv) ; le [bilan détaillé](../../donnees/A05-bilan.csv) conserve les décimales.

| Jour | ET0 mm | Pluie mm | ETc mm | Irrigation nette mm | Drainage mm | Déficit final mm |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5,0 | 0 | 3,250 | 0 | 0 | 28,250 |
| 2 | 5,2 | 0 | 3,380 | 0 | 0 | 31,630 |
| 3 | 5,5 | 0 | 3,575 | 0 | 0 | 35,205 |
| 4 | 6,0 | 0 | 3,900 | 8 | 0 | 31,105 |
| 5 | 5,0 | 12 | 3,250 | 0 | 0 | 24,755 |
| 6 | 4,8 | 0 | 3,120 | 0 | 0 | 27,875 |
| 7 | 5,6 | 0 | 3,640 | 0 | 0 | 31,515 |
| 8 | 5,8 | 0 | 3,770 | 0 | 0 | 35,285 |
| 9 | 6,2 | 0 | 4,030 | 8 | 0 | 31,315 |
| 10 | 4,0 | 50 | 2,600 | 0 | 8,685 | 2,600 |
| 11 | 5,2 | 0 | 3,380 | 0 | 0 | 5,980 |
| 12 | 5,5 | 0 | 3,575 | 0 | 0 | 9,555 |
| 13 | 6,0 | 0 | 3,900 | 0 | 0 | 13,455 |
| 14 | 6,4 | 0 | 4,160 | 0 | 0 | 17,615 |

Au jour 4, `35,205 + 3,900 = 39,105 mm` dépasse RAW. Revenir exactement à 20 mm avant ET demanderait 15,205 mm ; la capacité journalière limite l’apport à 8. Le résultat est `35,205 − 8 + 3,900 = 31,105 mm`.

Au jour 10, 40 mm de pluie s’infiltrent. Il ne manque que 31,315 mm au réservoir : 8,685 mm drainent. Après l’ET, le déficit vaut 2,600 mm. Qualifier les 40 mm de pluie « utile » puis retrancher une seconde perte incorporée dans ce mot fausserait le bilan.

Contrôle global : pluie infiltrée 49,600 mm, irrigation nette 16,000 mm, ET 49,530 mm et drainage 8,685 mm. Le stock augmente de `49,600 + 16 − 49,530 − 8,685 = 7,385 mm`, ce qui égale `25 − 17,615`. La clôture du bilan vérifie l’arithmétique, pas la justesse agronomique des coefficients.

## 4. Passer des millimètres au tour d’eau

Chaque secteur de 2 ha contient fictivement 400 arbres, chacun équipé de huit goutteurs de 8 L/h. Son débit nominal vaut `400 × 8 × 8 / 1 000 = 25,6 m³/h`. Un seul secteur fonctionne à la fois. Le débit par hectare est 12,8 m³/h, soit 1,28 mm/h.

Prenons une efficience globale de transfert au réservoir de 0,90, **hypothèse après remise en état et contrôle du réseau**. Pour 8 mm nets, la lame brute est `8 / 0,90 = 8,889 mm`. Un secteur reçoit `8,889 × 20 = 177,778 m³`, pendant `177,778 / 25,6 = 6,944 h`. Les deux secteurs nécessitent 13,889 h, compatibles avec une fenêtre fictive de 16 h. Pour les deux irrigations sur 4 ha, le compteur doit enregistrer environ **711,111 m³**, hors eau de maintenance comptabilisée séparément.

Le débit indiqué sur le goutteur ne remplace jamais le débit réel. Si la ressource permet seulement 18 m³/h, cette organisation ne s’exécute plus dans la même fenêtre. Il faut revoir secteurs, durée disponible ou objectif, puis recalculer la capacité. Prolonger le temps sans regarder les zones saturées peut augmenter le drainage au lieu de résoudre le déficit des zones mal servies.

## 5. Contrôler pression et uniformité

Préparez un plan de points couvrant têtes, milieux, extrémités, hauts et bas du terrain. Relevez pression et débit au même endroit, avec le secteur dans son fonctionnement habituel. Identifiez l’état avant maintenance, puis répétez après correction. La méthode universitaire relie précisément la répartition des mesures à la localisation des problèmes [S2]. Collecter 130 mL en 60 secondes donne `130 × 60 / 1 000 = 7,8 L/h`.

La **DU du quart inférieur** est le débit moyen des 25 % d’émetteurs les moins débitants, divisé par le débit moyen de tous les émetteurs [S3]. Dans nos [16 valeurs fictives](../../donnees/A05-goutteurs.csv), la moyenne avant correction vaut 7,6 L/h et celle du quart bas 6,4 : `DU = 6,4 / 7,6 = 84,21 %`. Après une correction simulée, les moyennes sont 8 et 7,8 : DU = 97,50 %.

Ce changement n’est pas un résultat observé de nettoyage. Il illustre le critère à recontrôler. Une pression décroissante dans le sens d’écoulement suggère des pertes de charge ; des faibles débits dispersés à pression comparable orientent vers les émetteurs ou leur colmatage. Vérifiez aussi modèle, usure et erreurs de mesure avant de conclure.

Ne divisez pas automatiquement la dose par 0,90 **puis** par DU : si l’efficience globale inclut déjà la non-uniformité, vous compteriez la perte deux fois. Si vous choisissez un pilotage explicite sur le quart bas, définissez séparément les pertes de transport et la compensation de distribution ; contrôlez alors le supplément reçu par le reste du verger. Notre bilan homogène ne représente pas les déficits individuels des goutteurs du premier jeu.

## 6. Dimensionner la hauteur demandée à la pompe

Une pompe se vérifie au couple **débit–hauteur**, pas par sa seule puissance. La hauteur manométrique totale, HMT, inclut dénivelé, pression requise et pertes sur le chemin hydraulique critique. Les courbes pompe et réseau permettent d’apprécier le fonctionnement [S4]. Il faut encore contrôler débit durable du forage, niveau dynamique, rendement, protections et conditions d’aspiration.

Pour un secteur à 25,6 m³/h, supposons une conduite principale de longueur 400 m et de diamètre **intérieur** 0,090 m. Avec `Q = 25,6 / 3 600 = 0,007111 m³/s`, la vitesse est `v = Q / (πD²/4) = 1,1178 m/s`. Le facteur de frottement de Darcy `f = 0,025` est donné pour l’exercice ; un projet réel le détermine à partir du régime et de la rugosité.

`h_f = f × L/D × v²/(2g) = 7,076 m`, avec `g = 9,81 m/s²`.

| Composante pédagogique | Hauteur m |
|---|---:|
| Niveau dynamique de l’eau sous la référence de départ | 25,000 |
| Élévation du point critique au-dessus de cette référence | 8,000 |
| Pression terminale requise, donnée constructeur fictive | 12,000 |
| Filtration au débit étudié | 5,000 |
| Collecteur et latérales sur le trajet critique, calcul séparé supposé | 3,000 |
| Conduite principale | 7,076 |
| Singularités de la principale, somme K = 3 | 0,191 |
| **HMT** | **60,267** |

Les singularités valent `K v²/(2g)`. Les 3 m des latérales sont une entrée à justifier par leurs débits décroissants ; ne leur appliquez pas partout le débit total de 25,6 m³/h. Avec un rendement global pompe-moteur supposé de 0,62, la puissance électrique estimée est `ρgQH/η = 6,781 kW`. Puissance en kW et consommation en kWh sont distinctes : 6,781 kW pendant 13,889 h donnent environ 94,18 kWh [S5].

Une courbe fictive `H_pompe = 80 − 0,03 Q²`, Q en m³/h, donne 60,339 m à 25,6 m³/h : elle est proche du besoin calculé à ce point. Cela ne sélectionne aucun matériel. Un filtre encrassé, un rabattement supplémentaire ou un autre secteur déplaceraient les conditions ; il manque notamment la vraie courbe de rendement et la vérification d’aspiration. Ne remplacez pas ce travail par une marge arbitraire de puissance.

## 7. Lire EC, SAR et drainage ensemble

Le bulletin fictif indique ECw = 1,5 dS/m à 25 °C, Na = 8, Ca = 4 et Mg = 2 **meq/L**. Le rapport d’adsorption du sodium est `SAR = Na / √((Ca + Mg)/2) = 8/√3 = 4,62`. Les concentrations massiques en mg/L ne s’insèrent pas directement dans cette formule [S6]. Les facteurs approximatifs sont 23 mg par meq de Na, 20,04 de Ca et 12,15 de Mg : 184 mg/L de Na correspondent donc ici à 8 meq/L.

La grille générale FAO situe 1,5 dS/m dans sa plage de restriction de salinité faible à modérée, 0,7–3,0 dS/m. Pour SAR entre 3 et 6, ECw au-dessus de 1,2 dS/m se trouve dans sa classe sans restriction d’infiltration associée à ce couple. Ce sont deux lectures différentes d’une **grille générale**, pas une promesse de rendement pour une variété tunisienne [S7]. La salinité du sol, ECe de l’extrait de pâte saturée, n’est pas ECw ; une mesure sur extrait 1:5 n’est pas interchangeable sans relation validée.

Le lessivage utile exige que l’eau traverse la zone concernée et que les sels puissent être évacués. Les 8,685 mm drainés dans notre modèle ne prouvent ni un lessivage uniforme ni une baisse mesurée d’ECe. Avant de prévoir une fraction de lessivage, documentez distribution des sels, drainage, profondeur de nappe, qualité et disponibilité de l’eau, puis faites valider la stratégie. Sur un sol saturé, « ajouter pour laver » peut aggraver l’asphyxie. Aucun acide, amendement ou volume de lessivage n’est prescrit par ce cas.

## 8. Exercices et corrigés

**Exercice 1.** Refaites le jour 10 si la pluie est 20 mm au lieu de 50, toutes les autres entrées identiques. Que devient le drainage ?

<details><summary>Corrigé raisonné</summary>

Pluie infiltrée = 16 mm. Le déficit de départ reste 31,315 ; après pluie il vaut 15,315. Aucun surplus ne franchit la capacité au champ : drainage nul. Ajouter ETc 2,600 donne 17,915 mm. Ce résultat étant inférieur à RAW, aucune irrigation n’est déclenchée. Il faut ensuite recalculer les jours suivants : on ne change pas seulement la cellule de pluie tout en conservant les anciens déficits.

</details>

**Exercice 2.** Le débit moyen est 7,6 L/h au lieu de 8. Combien d’heures faut-il pour appliquer le même volume brut aux deux secteurs ? Cela suffit-il à résoudre la DU ?

<details><summary>Corrigé raisonné</summary>

Un secteur débite 24,32 m³/h. Il faut 177,778/24,32 = 7,310 h par secteur, soit 14,620 h au total. La fenêtre de 16 h suffit au volume moyen. Mais la proportion entre émetteurs reste la même : la DU ne s’améliore pas en allongeant le temps. Les zones les mieux alimentées reçoivent davantage aussi ; pression et répartition doivent être corrigées ou explicitement intégrées au pilotage.

</details>

**Exercice 3.** Le niveau dynamique descend de 7 m ; les autres termes restent identiques. Quelle est la nouvelle HMT ? Peut-on garder le débit annoncé par le seul calcul électrique ?

<details><summary>Corrigé raisonné</summary>

À débit inchangé, HMT = 67,267 m et puissance théorique avec le même rendement ≈ 7,569 kW. La courbe fictive de pompe ne fournit que 60,339 m à 25,6 m³/h ; ce point demandé n’est donc plus assuré. Le débit réel et le rendement doivent être recherchés sur les courbes et mesurés. Augmenter une valeur de puissance dans un tableur ne modifie pas la pompe.

</details>

## 9. Pratique et preuves à fournir

Sur un réseau autorisé, à l’eau claire, produisez une carte des secteurs et des mesures de pression et de débit, une estimation argumentée de la réserve, puis un bilan de sept jours avec compteur et pluviomètre. Consignez chaque donnée comme **mesurée**, **estimée** ou **manquante**. Aucun travail électrique, ouverture sous pression ou traitement de nettoyage ne fait partie de cet exercice.

Le dossier est recevable si les unités sont cohérentes, la masse d’eau se conserve, le tour d’eau tient dans la disponibilité, les valeurs aberrantes sont expliquées et la dose proposée reste provisoire tant que les hypothèses de sol ne sont pas validées. Une donnée absente clairement signalée vaut mieux qu’une précision inventée. Recalculez après pluie, panne, changement de pression ou divergence entre sonde et bilan ; recherchez l’origine de la divergence avant d’ajuster arbitrairement Kc.

Erreurs à éliminer : utiliser le diamètre extérieur pour les pertes de charge ; prendre la hauteur statique à la place du niveau dynamique ; multiplier deux fois par la surface mouillée ; créditer toute la pluie ; déduire deux fois le drainage ; assimiler DU à rendement énergétique ; confondre m³/h et m³ par jour ; compter un rinçage de filtre comme eau reçue par les arbres.

## Sources primaires et outils

- **[S1] FAO**, Irrigation and Drainage Paper 56, chapitre 8, réserve, stress et bilan : https://www.fao.org/4/x0490e/x0490e0e.htm
- **[S2] University of California**, protocole de mesure des émetteurs et pressions : https://ucanr.edu/site/maintenance-microirrigation-systems/emitter-evaluations
- **[S3] University of California**, uniformité du goutte-à-goutte : https://ucanr.edu/site/maintenance-microirrigation-systems/surface-drip-tubing-distribution-uniformity-measures
- **[S4] USDA NRCS**, National Engineering Handbook, Part 623, chapitre 8, 2016, sections pertes de charge, HMT et courbes : https://directives.nrcs.usda.gov/sites/default/files2/1720457430/Chapter%208%20-%20Irrigation%20Pumping%20Plants.pdf
- **[S5] FAO**, Water lifting devices, travail, puissance et énergie : https://www.fao.org/4/ah810e/ah810e04.htm
- **[S6] FAO**, Water quality for agriculture, chapitre 3, SAR et infiltration : https://www.fao.org/4/T0234E/T0234E04.htm
- **[S7] FAO**, même ouvrage, chapitre 1, tableau 1 et conditions d’interprétation : https://www.fao.org/4/T0234E/T0234E01.htm

[Calculateur Python](../../calculs/irrigation.py) · [Notice bilingue des données](../../donnees/A05-LIRE.md). Depuis la racine du dépôt : `python3 calculs/irrigation.py`. Aucun logiciel extérieur n’est requis ; le programme refuse des entrées incohérentes et un bilan dépassant le domaine sans stress de cet exercice.

## Niveau atteint et validation encore nécessaire

Vous pouvez construire et auditer ce bilan, expliquer son déclenchement, contrôler une DU et calculer un point hydraulique simplifié. Pour piloter un vrai verger, il reste à faire valider enracinement, réserve et coefficients par des mesures locales, à vérifier le réseau complet et le fonctionnement de la pompe, et à observer la réponse du sol et des arbres. La simulation ne valide ni une stratégie de déficit contrôlé, ni un projet de drainage, ni le choix commercial d’une pompe.
