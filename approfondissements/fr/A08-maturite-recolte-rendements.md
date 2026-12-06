# A08 — Mesurer la maturité, choisir le chantier et réconcilier les rendements

[بالتونسي](../tn/A08-maturite-recolte-rendements.md) · [Productivité](../../formation/fr/18-productivite.md) · [Récolte](../../formation/fr/19-recolte.md) · [Rendements](../../formation/fr/20-rendement-huile.md)

## Objectif et conventions du dossier

Vous allez établir un protocole de maturité reproductible, comparer des dates avec plusieurs indicateurs, calculer l’huile récupérable par hectare et préparer un chantier compatible avec le transport et le moulin. Prérequis : pourcentages, moyenne pondérée, matière fraîche et matière sèche. **Tous les comptages, analyses, coûts, prix et performances ci-dessous sont fictifs.** Les trois dates sont D1, D2 et D3, espacées de sept jours, sans calendrier régional implicite.

Le cas porte sur un verger tunisien hypothétique de 4 ha. Le prix de 16 DT/kg d’huile, les coûts et les capacités servent uniquement à apprendre les calculs ; ce ne sont ni cours de marché ni devis. Les rendements ne sont pas garantis. La date qui maximise le pourcentage d’huile dans le fruit n’est pas nécessairement celle qui maximise l’huile récupérée, la qualité visée ou le résultat économique.

## 1. Définir le produit recherché et l’unité de décision

Décidez d’abord de la destination : huile avec un profil recherché, olives de table répondant à un cahier des charges, ou lots séparés. Une évolution de couleur ne donne ni aptitude universelle à la confiserie ni catégorie commerciale d’huile. Les critères de table incluent notamment état de l’épiderme, fermeté, calibre et comportement au procédé ; notre cas chiffré concerne **l’huile**.

Divisez les parcelles en unités homogènes selon variété, charge, irrigation, sol et exposition. Une moyenne unique entre deux unités évoluant différemment peut n’être appropriée à aucune. Préparez pour chacune une série temporelle : indice colorimétrique, masse des fruits, humidité, teneur totale en huile, résultat d’extraction d’essai, état sanitaire et disponibilité logistique. Le COI relie l’étude de la maturité à cet ensemble de paramètres, pas à la seule couleur [S1].

Fixez aussi la frontière du rendement : kilogrammes d’olives sur les arbres, récoltés, livrés, réellement triturés, ou kilogrammes d’huile clarifiée. Les feuilles, terre, fruits rejetés et eau ajoutée au moulin ne doivent pas entrer discrètement dans le mauvais dénominateur.

## 2. Un protocole de prélèvement qu’on peut répéter

Le plan suivant est pédagogique et doit être adapté à la variabilité réelle. Repérez trente arbres dans une unité comparable, distribués dans les secteurs et non uniquement au bord du chemin. Répartissez-les en trois groupes de dix arbres, chaque groupe couvrant la diversité spatiale. Reprenez les mêmes groupes aux dates suivantes ; marquez les remplacements éventuels et leur raison.

Prélevez sans sélectionner la couleur préférée et répartissez les prises autour de l’arbre. Une hauteur accessible constante réduit les variations de méthode, mais ne représente pas forcément le haut du couvert : faites un contrôle de cette limite lorsque les différences verticales sont importantes. Ne travaillez pas en hauteur sans moyens appropriés. Le guide COI recommande de privilégier la représentativité sur un grand nombre d’arbres et une procédure répétable [S1].

Pour l’exercice, quarante fruits par arbre donnent 1 200 fruits, soit environ 3,6 kg à D1. Chaque groupe fournit un composite de 400 fruits. Après enregistrement de l’état sanitaire, choisissez aléatoirement 100 fruits classables dans la fraction destinée au moulin pour l’indice ; gardez les fruits non classables et refusés dans un relevé distinct. Le reste sert aux mesures ou au laboratoire. **Vérifiez préalablement la masse exigée** : si elle est supérieure, augmentez uniformément les prises ou prévoyez un prélèvement analytique associé, sans choisir davantage de gros fruits. Les prélèvements successifs doivent rester négligeables devant la charge des arbres suivis.

Pesez rapidement, sans tare oubliée, puis identifiez unité, groupe, date, heure, conditions et opérateur. Protégez les échantillons de l’échauffement, de l’écrasement et de la dessiccation jusqu’aux analyses selon les instructions du laboratoire. Une perte d’eau pendant le transport modifierait précisément deux variables que vous voulez mesurer. Le suivi sanitaire et la réduction du délai vers la transformation participent à la qualité [S2].

Dans nos données, la distribution de couleur décrit les fruits classables ; les refus sanitaires sont suivis séparément en **fraction de masse**. La masse moyenne des 100 fruits, utilisée pour extrapoler la charge, est supposée représentative de tous les fruits encore sur l’arbre. Si fruits acceptés et refusés ont des masses différentes, pesez ces fractions plutôt que de convertir naïvement un pourcentage en nombre en pourcentage de masse.

## 3. Apprendre l’indice de maturité sans en faire un verdict

Le classement décrit une progression de la coloration externe puis interne. La version anglaise du guide COI précise utilement la distinction des dernières classes [S3] :

| Classe | Critère de classement reformulé |
|---|---|
| 0 | Épiderme vert soutenu |
| 1 | Vert passant au jaune |
| 2 | Début de coloration rougeâtre, sous la moitié de la surface |
| 3 | Coloration rouge/violette sur plus de la moitié de la surface |
| 4 | Épiderme noir, chair encore claire |
| 5 | Épiderme noir, coloration violette limitée à moins de la moitié de l’épaisseur de chair |
| 6 | Coloration interne plus avancée, encore incomplète jusqu’au noyau |
| 7 | Chair colorée jusqu’au noyau |

Observez sous une lumière constante et coupez les fruits sombres pour examiner la chair. Entraînez deux observateurs sur les mêmes fruits, discutez les frontières et documentez une convention pour les cas exactement à mi-surface ; ne changez pas cette convention entre dates. Une classe ne se choisit pas parce que le fruit paraît « prêt ».

`Indice = somme(classe × nombre de fruits de cette classe) / nombre total classé`.

Dans le groupe B de D2, les effectifs 0 à 7 sont `2, 8, 18, 27, 25, 12, 6, 2`. Leur somme vaut 100. Le numérateur est `0+8+36+81+100+60+36+14 = 335` : indice **3,35**. Il ne faut pas prendre la moyenne des huit classes sans pondération.

Les [neuf comptages](../../donnees/A08-maturite.csv) donnent :

| Date | Groupe A | Groupe B | Groupe C | Moyenne |
|---|---:|---:|---:|---:|
| D1 | 2,08 | 2,20 | 2,32 | 2,20 |
| D2 | 3,23 | 3,35 | 3,47 | 3,35 |
| D3 | 4,36 | 4,48 | 4,60 | 4,48 |

L’écart-type entre groupes vaut ici 0,12 à chaque date, par construction du jeu. Ce n’est ni une précision garantie de la méthode ni un intervalle de confiance du verger. Gardez aussi les histogrammes de classes : deux lots peuvent avoir le même indice avec des distributions très différentes. Trois dates suffisent à notre comparaison pédagogique, pas à prouver un optimum biologique annuel ; le suivi réel doit commencer assez tôt et continuer selon l’évolution et les risques.

## 4. Séparer croissance de l’huile et concentration par perte d’eau

Notons `H` la fraction d’eau, `G_MS` la fraction d’huile dans la matière sèche et `G_MF` la fraction d’huile dans la matière fraîche. Sur une même base d’échantillon :

`G_MF = G_MS × (1 − H)`.

À D2, humidité = 55 %, huile sur MS = 44 %. Donc `G_MF = 0,44 × 0,45 = 0,198`, soit **19,8 % de la masse fraîche**. Pour 1 000 kg d’olives comparables : 550 kg d’eau, 450 kg de MS, dont 198 kg d’huile et 252 kg de matière sèche non huileuse.

La teneur totale analytique ne prédit pas directement ce que récupérera le moulin. Demandez méthode, préparation, répétitions et validation de l’appareil. Une analyse par proche infrarouge dépend notamment de son étalonnage ; une extraction de laboratoire et une extraction industrielle ont des frontières différentes. Les analyses chimiques avec solvants sont réalisées par un laboratoire équipé, pas comme manipulation domestique.

Pour éviter l’illusion du pourcentage, suivez aussi l’huile par fruit. Nos masses moyennes sont 3,0, 2,8 et 2,6 g ; l’huile correspondante est 0,504, 0,5544 et 0,5785 g par fruit. Malgré cette hausse moyenne, une perte de fruits et des refus sanitaires peuvent faire baisser l’huile commercialisable par hectare. Un fruit plus léger ne démontre pas à lui seul un moindre remplissage en huile ; eau, matière sèche et nombre de fruits doivent être distingués.

## 5. Cas complet : comparer trois dates sur une base commune

Les [entrées](../../donnees/A08-dates.csv) supposent les populations encore présentes sur arbre. Les quantités tombées auparavant sont donc déjà exclues : ne les retranchez pas une seconde fois. L’efficacité de collecte de 0,96 représente les fruits effectivement récupérés dans les contenants ; les refus sanitaires sont ensuite retirés une seule fois.

| Variable fictive | D1 | D2 | D3 |
|---|---:|---:|---:|
| Fruits restant sur arbre, nombre/ha | 3 000 000 | 2 940 000 | 2 700 000 |
| Masse de 100 fruits, g | 300 | 280 | 260 |
| Humidité, % MF | 60 | 55 | 50 |
| Huile, % MS | 42 | 44 | 44,5 |
| Huile, % MF calculée | 16,80 | 19,80 | 22,25 |
| Collecte, fraction | 0,96 | 0,96 | 0,96 |
| Refus sanitaires, fraction massique collectée | 0,01 | 0,02 | 0,08 |
| Récupération d’extraction, fraction de l’huile contenue | 0,82 | 0,86 | 0,87 |

Le nombre de fruits par hectare est une estimation fictive donnée, pas quelque chose que l’indice de maturité mesure. Pour l’estimer réellement, combinez effectif d’arbres productifs, échantillonnage stratifié de charge et pesées de récolte sur arbres de référence. Une extrapolation de quelques branches doit être calibrée sur des arbres entiers ; une photo ou un comptage non validé ne fournit pas une charge précise. Les fruits prélevés ou déjà récoltés doivent rester dans la comptabilité de campagne.

À D2 : masse sur arbre = `2 940 000 × 2,8/1 000 = 8 232 kg/ha`. Collecte = 7 902,72 kg ; refus = 158,0544 kg ; masse triturée = **7 744,6656 kg/ha**. Huile contenue = `7 744,6656 × 0,198 = 1 533,4438 kg`. Huile récupérée = `1 533,4438 × 0,86 = 1 318,7617 kg/ha`.

| Résultat calculé | D1 | D2 | D3 |
|---|---:|---:|---:|
| Olives sur arbre, kg/ha | 9 000,00 | 8 232,00 | 7 020,00 |
| Olives triturées, kg/ha | 8 553,60 | 7 744,67 | 6 200,06 |
| Huile contenue dans les olives triturées, kg/ha | 1 437,00 | 1 533,44 | 1 379,51 |
| **Huile récupérée, kg/ha** | **1 178,34** | **1 318,76** | **1 200,18** |

D3 donne le plus haut pourcentage sur matière fraîche, mais D2 fournit le plus d’huile récupérée par hectare dans ce scénario. L’huile récupérée à D2 dépasse D1 d’environ 11,92 %. Cette différence dépend des hypothèses : une pluie modifiant l’humidité, un changement sanitaire ou une autre extraction imposent de refaire la comparaison. Les [résultats détaillés](../../donnees/A08-resultats.csv) conservent six décimales pour la reproductibilité, sans prétendre à cette précision agricole.

## 6. Comparer les méthodes de récolte par leurs effets mesurés

Avant de louer une machine, examinez architecture, accessibilité, pente, portance, blessures possibles et adaptation du dispositif. Les travaux expérimentaux montrent que l’efficacité mécanique dépend de la méthode et de l’arbre ; un résultat de recherche sur un autre système ne prédit pas automatiquement votre verger [S4].

Un essai comparatif doit mesurer au minimum : masse en contenants, fruits restant sur arbre, fruits tombés hors collecte, temps de déplacement, temps utile, arrêts, effectif, blessures des fruits et dommages à l’arbre. Une collecte élevée obtenue au prix de fortes blessures peut être inappropriée, notamment pour la table. Relevez les blessures à un moment standardisé et gardez un témoin : leur visibilité peut évoluer après la récolte [S5].

Les [trois chantiers fictifs](../../donnees/A08-chantiers.csv) travaillent huit heures par jour. Le débit est exprimé en **fruits propres destinés au moulin**. Il inclut ici les opérations de collecte et de tri ; les coûts quotidiens sont facturés pour une journée entière.

| Méthode du scénario | Personnes | Débit propre kg/j | Collecte | Fruits blessés simulés | Main-d’œuvre + matériel DT/j |
|---|---:|---:|---:|---:|---:|
| Manuel | 10 | 4 000 | 98 % | 2 % | 800 + 180 = 980 |
| Peignes | 8 | 8 000 | 96 % | 4 % | 640 + 400 = 1 040 |
| Vibreur | 6 | 12 000 | 93 % | 8 % | 480 + 900 = 1 380 |

Les productivités sont respectivement 50, 125 et 250 kg par **heure-personne**, distinctes des kg par heure d’équipe. Les taux de blessure ne sont pas des propriétés universelles des techniques. Ils ne sont pas convertis ici en décote ni en perte supplémentaire d’huile ; avant une vraie décision, il faudrait mesurer cet effet plutôt que l’inventer.

## 7. Organiser la chaîne entière et calculer un résultat partiel

Supposons un transport limité à 10 000 kg/j et un moulin à 9 000 kg/j. Le débit journalier possible est le minimum entre récolte, transport et réception. À D2, le chantier aux peignes apporte 30 978,6624 kg propres sur 4 ha ; il lui faut quatre jours, avec trois journées de 8 000 kg et une de 6 978,6624 kg. Ce programme suppose les caractéristiques de D2 maintenues pendant le chantier ; il faut contrôler cette approximation chaque jour.

Le vibreur ne transforme pas la capacité du moulin en 12 000 kg/j : le système est limité à 9 000. Le manuel exige huit jours pour son volume propre. Si la fenêtre sanitaire est de cinq jours, sa faisabilité est remise en cause avant même la comparaison de prix. Pour limiter attente et échauffement, réservez réception, transport, contenants et identification des lots. Le suivi du poids et de l’identité à l’admission relève de la gestion qualité du moulin [S6].

Ajoutons fictivement transport à 0,08 DT/kg propre et trituration à 0,18 DT/kg. À D2, toujours à 16 DT/kg d’huile :

| Méthode | Olives propres kg/ha | Huile récupérée kg/ha | Débit limitant kg/j | Jours pour 4 ha | Coût chantier DT/ha | Résultat partiel DT/ha |
|---|---:|---:|---:|---:|---:|---:|
| Manuel | 7 906,01 | 1 346,24 | 4 000 | 8 | 1 960 | 17 524,21 |
| Peignes | 7 744,67 | 1 318,76 | 8 000 | 4 | 1 040 | 18 046,57 |
| Vibreur | 7 502,64 | 1 277,55 | 9 000 | 4 | 1 380 | 17 110,12 |

Formule : `huile × 16 − coût journalier × jours / 4 − olives propres × (0,08 + 0,18)`. C’est un résultat **partiel après récolte, transport et trituration** : entretien annuel, stockage, analyses, emballage, financement et fiscalité ne sont pas inclus. Le coût quotidien entier pénalise le matériel qui attend le moulin ; diviser simplement 1 380 par 12 000 aurait masqué ce point.

Avec les peignes, les résultats partiels par date sont 15 329,57 DT/ha à D1, 18 046,57 à D2 et 16 550,82 à D3, à prix identique et respectivement cinq, quatre et quatre jours de chantier. Le choix conditionnel est **D2 avec peignes**, sous réserve de faisabilité, qualité et conditions réelles. Un meilleur prix contractuel pour D1 peut renverser ce classement ; aucune couleur ne fixe à elle seule une valeur commerciale.

## 8. Réconcilier le ticket du moulin, les kg, les litres et les pertes

Imaginons un lot réceptionné à 1 130 kg avec contenants, dont 120 kg de tare et 10 kg de matières étrangères : la base d’olives propres est **1 000 kg**. Vérifiez la balance et les déductions, et demandez ce que représente chaque masse. L’eau ajoutée pendant le procédé n’augmente pas la masse d’olives du dénominateur.

À la composition D2, ce lot contient 198 kg d’huile totale. Avec récupération de 86 %, l’huile clarifiée pesée est 170,28 kg. Le **rendement industriel massique** est `170,28/1 000 × 100 = 17,028 %`. Le **taux de récupération de l’huile contenue** est `170,28/198 × 100 = 86 %`. Ces deux pourcentages ne mesurent pas la même chose.

Si une masse volumique **supposée pour l’exercice** de 0,915 kg/L à une température de référence fixée est retenue, le volume correspondant est `170,28/0,915 = 186,10 L`. Cela donne 18,610 L pour 100 kg d’olives, ce qui n’est pas 18,610 % massique. Pour une transaction réelle, utilisez une mesure volumique maîtrisée ou une masse volumique justifiée à la température considérée ; l’hypothèse 0,915 ne vaut pas certificat de conversion.

Supposons enfin 750 kg de grignons humides, contenant 65 % d’eau et 4 % d’huile sur MS. Ils emportent `750 × 0,35 × 0,04 = 10,50 kg d’huile`. Le reliquat à expliquer vaut `198 − 170,28 − 10,50 = 17,22 kg`. Il peut relever d’autres flux, des retenues de ligne ou d’erreurs de mesure et d’échantillonnage. Sans leurs mesures, le bilan d’huile reste incomplet : on ne peut attribuer tout le reliquat à un seul défaut du moulin. Un pourcentage d’huile résiduelle isolé, sans masse et humidité du coproduit, ne suffit pas à comparer deux extractions.

La catégorie d’huile et son profil exigent leurs analyses propres. Ni couleur du fruit, ni rendement, ni acidité seule ne remplacent une évaluation complète. L’analyse sensorielle de référence repose sur un jury sélectionné, entraîné et contrôlé [S7]. Les prix fictifs du dossier ne présument aucune catégorie obtenue.

## 9. Exercices et corrigés

**Exercice 1.** Les 1 000 kg d’olives de D2 perdent 100 kg d’eau, sans perdre ni fabriquer d’huile. Calculez la nouvelle teneur sur matière fraîche et expliquez le piège.

<details><summary>Corrigé détaillé</summary>

Il reste 900 kg, dont 198 kg d’huile : teneur = 198/900 = 22 %. La MS reste 450 kg, donc la teneur sur MS reste 44 %. À récupération inchangée, on obtient toujours 170,28 kg d’huile, même si le rendement rapporté à la nouvelle masse d’olives augmente. Un pourcentage plus élevé n’a créé aucun kilogramme d’huile.

</details>

**Exercice 2.** Pour D2, la récupération d’extraction réelle est 0,80 au lieu de 0,86. Que devient l’huile par hectare avec les peignes ?

<details><summary>Corrigé détaillé</summary>

La masse d’olives triturée et sa teneur restent identiques. Huile = 1 533,4437888 × 0,80 = 1 226,7550 kg/ha, soit environ 92,01 kg/ha de moins. À 16 DT/kg, la différence de recette est environ 1 472,11 DT/ha. Il faut rechercher origine de l’écart et comparabilité des mesures ; cela ne prouve pas automatiquement une mauvaise conduite du moulin.

</details>

**Exercice 3.** Dans le groupe B de D2, dix fruits notés classe 3 doivent être reclassés en classe 4. Quel est le nouvel indice ?

<details><summary>Corrigé détaillé</summary>

Le numérateur augmente de `10 × (4−3) = 10`. Le dénominateur reste 100 : indice = 3,45. L’erreur d’un observateur peut déplacer le résultat sans aucune modification des fruits. Il faut conserver les comptages et la convention, pas seulement la moyenne finale.

</details>

**Exercice 4.** Un contrat fictif paierait l’huile D1 à 19 DT/kg si ses caractéristiques convenaient, contre 16 pour D2. À coûts identiques à ceux calculés, D2 reste-t-elle première ?

<details><summary>Corrigé détaillé</summary>

D1 gagne `3 × 1 178,343936 = 3 535,031808 DT/ha` supplémentaires. Son résultat partiel devient 18 864,60 DT/ha, supérieur aux 18 046,57 de D2. Le classement change avec la valeur du produit. Le contrat et l’aptitude réelle à ses critères sont donc des données de décision ; un bonus supposé ne doit pas être inscrit comme vente acquise.

</details>

## 10. Pratique et critères de validation

Sur une unité autorisée, préparez un plan de suivi avec groupes, effectifs, protocole de couleur et formulaire de masse. Faites une séance de classement en double, puis calculez indice, humidité et huile uniquement à partir d’analyses disponibles ou des données simulées clairement étiquetées. Organisez un micro-chantier supervisé ou une simulation avec transport et moulin ; ne manipulez pas une machine sans formation.

Le dossier est validable si les résultats sont reproductibles, tous les dénominateurs sont nommés, les refus et pertes ne sont pas comptés deux fois, les temps comprennent les arrêts, la capacité journalière est compatible et la décision précise ce qui pourrait la renverser. Une estimation de maturité sans contrôle de représentativité reste une estimation du sachet, pas une expertise du verger.

## Sources primaires et données

- **[S1] COI**, Guide pour la détermination des caractéristiques des olives à huile, 2011 : https://www.internationaloliveoil.org/wp-content/uploads/2019/11/COI-OH-Doc.-1-2011-Fr.pdf
- **[S2] UC Davis**, Olive Oil Quality : https://ucfoodquality.ucdavis.edu/olive-oil/olive-oil-quality
- **[S3] COI**, version anglaise du même guide, classes de maturité : https://www.internationaloliveoil.org/wp-content/uploads/2022/10/COI-OH-Doc.-1-2011-Eng.pdf
- **[S4] Homayouni et al.**, recherche originale sur la récolte mécanique d’olives de table, Horticulturae 2023 : https://doi.org/10.3390/horticulturae9060640 — les performances de cet article ne sont pas celles de notre jeu fictif.
- **[S5] Goldental-Cohen et al.**, Green Olive Browning Differ Between Cultivars, recherche originale sur les blessures et leur expression, 2019 : https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2019.01260/full
- **[S6] COI**, guide qualité des moulins, 2006 : https://www.internationaloliveoil.org/wp-content/uploads/2019/11/T33-Doc.-2-4-2006-Fr.pdf
- **[S7] COI**, sélection, entraînement et contrôle des dégustateurs, révision 9, 2024 : https://www.internationaloliveoil.org/wp-content/uploads/2024/12/COI-T.20-Doc-14-REV-9-FR.pdf

[Notice bilingue et formules de reproduction](../../donnees/A08-LIRE.md). Les méthodes d’analyse et références commerciales applicables doivent être vérifiées dans leur version en vigueur ; les guides historiques servent ici à enseigner les principes et la mesure.

## Niveau atteint et validation encore nécessaire

Vous pouvez comparer des dates et chantiers sur une base physique cohérente, reconstruire le passage des olives à l’huile et expliquer pourquoi un rendement peut monter sans gain de production. Il reste à valider représentativité, analyses, extraction d’essai, comportement du matériel, qualité finale et conditions contractuelles sur des campagnes réelles. Le choix D2–peignes appartient exclusivement au scénario fictif, pas à une recommandation générale de récolte en Tunisie.
