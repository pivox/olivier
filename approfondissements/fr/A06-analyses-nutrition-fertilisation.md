# A06 — Des analyses sol–eau–feuilles à un budget de fertilisation révisable

[بالتونسي](../tn/A06-analyses-nutrition-fertilisation.md) · [Nutrition](../../formation/fr/12-nutrition.md) · [Fertilisation](../../formation/fr/13-fertilisation.md)

## Objectif, prérequis et statut du cas

Ce dossier enseigne à préparer des prélèvements comparables, lire un bulletin avec ses méthodes, construire un budget à partir de flux de matière et décider ce qui reste à vérifier avant un apport. Il suppose les bases de nutrition, les conversions masse sèche/masse fraîche et la lecture d’un pourcentage. **Tous les résultats de laboratoire, biomasses et coefficients ci-dessous sont fictifs.** Ils ne proviennent d’aucun prélèvement réel et ne recommandent aucune dose pour une exploitation.

Le cas représente une unité de gestion de 2 ha en Tunisie, dont les calculs sont exprimés **par hectare**. Il vise le maintien des réserves de l’arbre tout en comptabilisant une croissance permanente supposée. Un budget de nutriments est une comptabilité conditionnelle : un résultat arithmétique positif n’établit pas à lui seul un besoin d’engrais. Les réponses agronomiques et la capacité d’absorption restent à démontrer.

## 1. Choisir la question avant le prélèvement

Trois questions appellent trois dispositifs différents : « quel est l’état moyen de cette unité ? », « pourquoi cette zone jaunit-elle ? » et « l’apport a-t-il eu un effet ? ». Pour la première, répartissez des prises dans une unité homogène. Pour la deuxième, séparez zones atteinte et témoin comparable. Pour la troisième, conservez des modalités comparables, des répétitions et un état initial. Mélanger arbres sains et dépérissants dans le même sachet efface précisément l’information recherchée.

Préparez une fiche : parcelle, variété, âge, irrigation, charge, apports et pulvérisations récents, coordonnées, stade, organe, profondeur, méthode demandée et question diagnostique. Contactez le laboratoire avant de prélever : il précise quantité, conditionnement, délai et éventuel lavage. La méthode et le moment doivent correspondre au référentiel d’interprétation [S1]. Une feuille lavée chez vous avec une eau contaminée ou un échantillon resté chaud ne devient pas fiable parce que le bulletin comporte trois décimales.

### Un plan de prélèvement enseigné

Pour ce travail pédagogique, choisissez vingt stations réparties dans une zone homogène, et deux couches distinctes, 0–30 et 30–60 cm. Ce nombre et ces profondeurs sont un **plan d’exercice**, à adapter à la variabilité et au système racinaire. Prélevez à position comparable vis-à-vis du goutteur ; faites un échantillon composite par couche, sans mélanger les horizons. Une zone anormale reçoit ses propres échantillons. Consignez séparément les éléments grossiers et la masse volumique : le sachet de terre fine ne mesure pas leur proportion dans le terrain. Le principe d’un échantillonnage par unités et profondeurs est développé par la référence universitaire [S2].

Pour les feuilles, fixez avec le laboratoire un protocole local et un stade. À titre de comparaison documentée, le protocole californien du CDFA utilise en juillet des feuilles adultes du milieu de pousses de l’année non fructifères, réparties sur les arbres ; il indique 80–100 feuilles [S3]. On ne transforme pas « juillet en Californie » en date obligatoire en Tunisie. Dans l’exercice, les feuilles sont déclarées conformes à ce protocole pour permettre la comparaison critique ; aucune pulvérisation foliaire contaminante n’est supposée. En pratique, mentionnez les traitements et suivez la procédure du laboratoire.

L’eau doit représenter celle qui alimente réellement le verger : source, date, pompage stabilisé, mélange éventuel et emplacement avant ou après injection doivent être identifiés. Prélevez l’eau source pour le budget nutritif de base ; un prélèvement pendant fertigation répond à une autre question. Une concentration unique ne décrit pas forcément toute une saison.

## 2. Lire le bulletin de sol sans inventer des seuils

Les valeurs de [A06-sol.csv](../../donnees/A06-sol.csv) sont exprimées sur terre fine sèche, sauf indication différente. pH mesuré dans l’eau ; ECe sur extrait de pâte saturée ; P par Olsen ; K échangeable selon la méthode à préciser avec le laboratoire. Ces intitulés doivent accompagner toute comparaison ultérieure.

| Paramètre fictif | 0–30 cm | 30–60 cm | Première lecture justifiée |
|---|---:|---:|---|
| pH eau | 8,1 | 8,2 | Milieu alcalin ; ne donne pas une dose acidifiante |
| ECe, dS/m | 1,8 | 2,2 | Méthode identique, gradient à suivre ; pas EC de l’eau |
| Carbone organique, g/kg | 7,0 | 4,0 | Stock/état à suivre, pas flux annuel d’azote |
| Calcaire total, % | 18 | 20 | Ne remplace pas calcaire actif et diagnostic de chlorose |
| P Olsen, mg P/kg | 12 | 8 | À confronter à un étalonnage approprié ; pas de classe inventée |
| K échangeable, cmolc/kg | 0,40 | 0,32 | Ce n’est ni K total ni K disponible intégralement cette année |
| Nitrate exprimé en NO3-N, mg N/kg | 8 | 4 | Stock minéral calculable, mobile et daté |
| Masse volumique de terre fine, t/m³ | 1,35 | 1,40 | Convention nécessaire au calcul de stock |
| Fraction volumique de cailloux | 0,10 | 0,10 | Non déjà intégrée aux masses volumiques données |

Le pH et le calcaire rendent certaines hypothèses de disponibilité plausibles ; ils ne diagnostiquent pas seuls une carence en fer. Une chlorose des jeunes feuilles exige notamment examen des racines, de l’eau et du motif des symptômes. L’absence de grille locale compatible pour P Olsen ou K échangeable conduit à écrire **« interprétation quantitative à obtenir »**, pas à emprunter la classe d’une autre culture.

Pour suivre ECe, reproduisez profondeur et position dans le bulbe humide : les sels se répartissent spatialement. Un résultat sur extrait 1:5 ne doit pas rejoindre directement cette série. Demandez aussi la méthode du carbone et la correction des carbonates ; n’inférez pas automatiquement une matière organique exacte avec un facteur unique.

### Calculer le stock de nitrate

Dans 1 ha, la couche de 0,30 m représente 3 000 m³. Sous notre convention de terre fine, sa masse est `3 000 × 1,35 × 1 000 × 0,90 = 3 645 000 kg`. À 8 mg N/kg, elle contient `3 645 000 × 8 / 1 000 000 = 29,16 kg N/ha`. La deuxième couche donne `3 000 × 1,40 × 1 000 × 0,90 × 4 / 1 000 000 = 15,12 kg N/ha`. Total : **44,28 kg NO3-N/ha**.

Ce stock n’est pas automatiquement absorbable : position des racines, eau, pertes et dynamique temporelle interviennent. Un profil de terre entière mesuré directement ne doit pas recevoir à nouveau la correction de cailloux. Enfin, si le laboratoire indiquait NO3 et non NO3-N, il faudrait convertir avant de faire cette multiplication.

## 3. Croiser l’analyse d’eau avec celle du sol

Le [bulletin pédagogique eau–feuilles](../../donnees/A06-eau-feuilles.csv) indique : pH 7,7 ; ECw 1,5 dS/m ; Na 8, Ca 4, Mg 2, Cl 5, HCO3 6 et SO4 2,8 meq/L ; nitrate **NO3 = 12,4 mg/L** ; bore 0,35 mg/L. Les cations totalisent 14 meq/L ; les anions aussi, puisque 12,4 mg/L de NO3 représentent 0,2 meq/L. Ce contrôle de cohérence ne certifie pas l’analyse ; il aide à repérer une confusion d’unité ou un ion majeur oublié.

SAR = `8 / √((4+2)/2) = 4,62`. EC et SAR s’interprètent conjointement pour l’infiltration ; ECw et ECe ne sont pas interchangeables [S4]. Bore et chlorure nécessitent une appréciation adaptée au sol, à la variété, à la voie d’irrigation et aux observations. On n’ajoute pas du bore simplement parce qu’il intervient dans la reproduction : l’eau et les autres apports en fournissent déjà une quantité à comptabiliser.

Pour l’azote, la fraction massique de N dans NO3 est `14/62`. Donc `12,4 × 14/62 = 2,8 mg N/L`. La distinction entre nitrate et nitrate-N est fondamentale [S5]. Avec 2 000 m³/ha d’irrigation annuelle, l’entrée est `2,8 × 2 000 / 1 000 = 5,60 kg N/ha`. Nous créditerons fictivement 80 % de cette entrée, soit **4,48 kg N/ha**, pour tenir compte de la part effectivement utilisable ; ce 80 % est une hypothèse du scénario, pas une constante. Du nitrate entraîné au-delà des racines ne nourrit pas automatiquement l’arbre.

## 4. Interpréter les feuilles et les désaccords de référence

Les résultats sont N 1,35 %, P 0,12 %, K 0,65 % de matière sèche, B 24 mg/kg de matière sèche. Le prélèvement conforme est une condition préalable ; si les organes ou le stade diffèrent, les comparaisons ci-dessous perdent leur portée.

Le tableau CDFA pour les feuilles de juillet classe N inférieur à 1,4 % comme déficient et 1,5–2,0 % comme suffisant ; il donne P suffisant à 0,1–0,3 %, K déficient sous 0,4 % et suffisant au-dessus de 0,8 %, et B suffisant à 19–150 mg/kg [S3]. **Ces plages appartiennent à ce référentiel californien.** Elles ne définissent pas des objectifs universels de conduite.

Un autre texte universitaire, consacré à l’olivier en Californie, présente approximativement 1,3–1,7 % pour N et discute les conséquences d’un excès [S6]. À 1,35 %, les deux lectures ne concordent donc pas entièrement. Le bon raisonnement n’est pas de choisir le seuil qui justifie l’achat souhaité : documentez le référentiel, le contexte de production, la charge, la vigueur, l’historique et l’incertitude analytique, puis demandez une interprétation locale cohérente.

Pour notre cas : P 0,12 % ne justifie pas à lui seul un apport correctif ; K 0,65 % se trouve entre les deux repères cités, donc ne mérite pas une étiquette « carence certaine ». B 24 se trouve dans la plage citée ; aucune correction automatique n’en découle. N 1,35 % appelle une vérification, particulièrement si l’erreur analytique et l’échantillonnage peuvent déplacer le résultat. Une valeur faible associée à des racines asphyxiées conduirait d’abord à résoudre la contrainte racinaire ; une valeur faible répétée dans des arbres correctement alimentés en eau soutiendrait davantage l’hypothèse nutritive.

## 5. Construire la demande avec des masses explicites

Notre budget comptable cherche à remplacer les sorties et à financer l’accroissement permanent supposé, sans variation nette désirée des réserves. Les chiffres de [A06-biomasse.csv](../../donnees/A06-biomasse.csv) sont **des hypothèses originales**, pas des coefficients d’exportation publiés pour un cultivar.

| Flux annuel par hectare | Masse fraîche kg | Fraction sèche | N/P/K, % de MS | N/P/K résultants, kg |
|---|---:|---:|---|---|
| Fruits exportés | 6 000 | 0,50 | 0,60 / 0,10 / 1,20 | 18 / 3 / 36 |
| Accroissement permanent conservé | 4 000 | 0,50 | 0,80 / 0,10 / 0,50 | 16 / 2 / 10 |
| Taille exportée hors parcelle | 2 000 | 0,50 | 0,80 / 0,10 / 0,50 | 8 / 1 / 5 |
| **Demande comptable** | — | — | — | **42 / 6 / 51** |

Par exemple, N des fruits = `6 000 × 0,50 × 0,006 = 18 kg/ha`. Les 4 000 kg d’accroissement sont une augmentation **conservée après taille**, distincte de la matière retirée : les additionner ne compte pas deux fois la même croissance. Une vraie estimation réclamerait des données de biomasse et de concentration représentatives ; dans un verger adulte à volume stable, cette hypothèse de croissance conservée pourrait être inadaptée et devrait être réduite.

Les feuilles tombées et les bois broyés laissés sur place sont des transferts internes, pas des exportations immédiates. Ils peuvent cependant immobiliser puis restituer des éléments. Ne soustrayez pas leur totalité comme crédit disponible instantané. Le rôle de la charge, des réserves et de la taille explique pourquoi exportation par les fruits et dose d’engrais ne sont pas synonymes [S6].

## 6. Calculer les crédits et le solde d’azote

Le compost supposé est apporté à 2 000 kg frais/ha, contient 60 % de matière sèche, N total 1,5 %, P 0,3 % et K 1,0 % de MS. Il apporte donc **18 kg N, 3,6 kg P et 12 kg K/ha au total**. Un azote organique total n’est pas un azote disponible immédiatement. La qualité du compost, son état de stabilisation, sa composition et les conditions du sol déterminent sa fourniture ; un C/N ne prouve pas à lui seul la maturité [S7]. Nous retenons ici 5 % du N total comme crédit net annuel fictif : 0,90 kg N/ha.

| Crédit N du scénario | Construction | kg N/ha |
|---|---|---:|
| Nitrate présent dans le sol | 44,28 × fraction accessible supposée 0,25 | 11,07 |
| Minéralisation nette supplémentaire du sol | Hypothèse indépendante du stock initial | 6,00 |
| Eau d’irrigation | 5,60 × fraction utilisable supposée 0,80 | 4,48 |
| Compost | 18 × fraction nette supposée 0,05 | 0,90 |
| **Total des crédits** | — | **22,45** |

La minéralisation supplémentaire exclut le nitrate déjà mesuré et la contribution du compost : sans cette séparation, on doublerait des crédits. Le coefficient de 25 % ne transforme pas une méthode de laboratoire en vérité biologique ; il représente l’accès et les pertes supposés du cas. Ces hypothèses doivent être confrontées à un suivi et à une analyse de sensibilité.

Solde à absorber = `42 − 22,45 = 19,55 kg N/ha`. Si la récupération de l’azote fertilisant apporté est supposée égale à 0,65, le budget conditionnel est `19,55 / 0,65 = 30,0769 kg N/ha`. Un produit **fictif** titrant 20 % de N correspondrait à 150,3846 kg/ha, ou 300,7692 kg sur les 2 ha. Il n’est pas sélectionné comme produit à utiliser. Le nombre raisonnable à discuter serait environ 30 kg N/ha, pas une précision au gramme.

### Ce qu’on peut décider pour P et K

Les 6 kg P et 51 kg K comptabilisés ne sont pas des doses. Le compost apporte déjà 3,6 kg P et 12 kg K totaux ; les disponibilités effectives et la fourniture du sol restent à évaluer. Un P Olsen ou un K échangeable est un indice extrait par une méthode, pas un portefeuille dont tout le montant peut être prélevé cette année.

La décision provisoire est donc : **pas de correction P automatique**, puisque l’analyse foliaire ne l’établit pas ; **diagnostic K à compléter**, avec contrôle du prélèvement, charge, eau et répétition interprétée localement. Écrire « dose K indéterminée » est ici le résultat professionnel correct. Pour une recommandation future exprimée en oxydes, `P2O5 ≈ P × 2,2919` et `K2O ≈ K × 1,2046` ; ces conversions chimiques ne rendent aucun élément plus disponible [S8]. Les équivalents de notre comptabilité seraient 13,7514 kg P2O5 et 61,4346 kg K2O, toujours **sans devenir des doses prescrites**.

## 7. Transformer le budget en décisions conditionnelles

Commencez par résoudre le désaccord de diagnostic, puis faites valider ou modifier le budget. S’il est retenu, répartissez les apports selon activité des racines, disponibilité en eau et évolution de la charge ; ne copiez pas des mois de calendrier étrangers. Évitez un apport dans un sol saturé ou avant une période favorisant son transfert hors de la zone racinaire. En fertigation, débit réel, compatibilité du produit et de l’eau, dispositif anti-retour, homogénéité, durée d’injection et rinçage adapté doivent être validés avec l’installation. Ce dossier ne fournit aucun mélange chimique.

Pour enseigner la révision, supposons **conditionnellement** qu’un responsable ait validé un premier apport de 12 kg N/ha. Il reste initialement 18,0769 kg N/ha au budget. Après une estimation de charge révisée, la récolte attendue passe à 4 000 kg frais/ha. Les autres hypothèses restent fixées pour isoler cet effet : N des fruits passe de 18 à 12 ; demande totale de 42 à 36. Le nouveau budget devient `(36 − 22,45)/0,65 = 20,8462 kg N/ha`, dont **8,8462 restent** après les 12 déjà apportés. Une baisse de récolte n’autorise donc pas à exécuter aveuglément le programme initial.

La sensibilité est forte : si le crédit du stock varie de 15 à 40 %, la minéralisation de 2 à 10 kg et le crédit du compost de 0 à 10 % du N total, les combinaisons extrêmes donnent **12,32 à 44,43 kg N/ha**, à récupération identique. Ce ne sont pas des bornes d’intervalle de confiance ; ce sont des scénarios. Ils montrent quelles mesures amélioreraient la décision : état racinaire, historique des apports, suivi du nitrate et comparaison de bandes à apports différenciés.

## 8. Exercices avec corrigés

**Exercice 1.** Une personne lit 12,4 mg/L comme du NO3-N et calcule le budget de l’eau. Quelle erreur commet-elle ?

<details><summary>Corrigé détaillé</summary>

Elle calcule 12,4 × 2 000/1 000 = 24,8 kg N/ha au lieu de 5,6. Elle surestime l’entrée d’un facteur 62/14 ≈ 4,43. Au crédit de 80 %, cela donne 19,84 au lieu de 4,48 kg N/ha, soit 15,36 kg de faux crédit. Cela peut masquer un besoin conditionnel. La correction commence par l’intitulé du laboratoire ; on ne corrige pas au hasard le coefficient d’utilisation.

</details>

**Exercice 2.** Les bois de taille restent finalement dans la parcelle, avec la même production de biomasse et les mêmes réserves de l’arbre. Peut-on retirer leurs 8 kg N/ha de la demande annuelle puis ajouter immédiatement 8 kg de crédit de minéralisation ?

<details><summary>Corrigé détaillé</summary>

Non. La sortie externe diminue bien de 8 kg N/ha, mais l’arbre a dû absorber cet azote pour produire les bois. À production de biomasse et réserves inchangées, la **demande annuelle d’absorption reste 42 kg N/ha**. Les bois conservés deviennent un stock organique interne ; leur azote total n’est pas un crédit disponible immédiatement. Tant qu’aucune contribution nette des résidus n’est estimée et que les autres hypothèses restent fixes, les crédits restent 22,45 kg N/ha et le budget conditionnel reste **`(42 − 22,45)/0,65 = 30,0769 kg N/ha`**. Une restitution ultérieure ou une immobilisation doit être évaluée séparément, sans recompter une contribution déjà incluse dans la minéralisation du sol. Un bilan externe sur plusieurs années peut intégrer la réduction des exportations ; il ne remplace pas ce bilan annuel d’absorption.

</details>

**Exercice 3.** Un apport futur validé demande 20 kg K/ha et le produit fictif titre 40 % K2O. Quelle masse correspondante ? Pourquoi ce calcul ne complète-t-il pas le diagnostic K actuel ?

<details><summary>Corrigé détaillé</summary>

20 kg K équivalent à 20 × 1,2046 = 24,092 kg K2O. La masse de produit est 24,092/0,40 = 60,23 kg/ha. Le besoin de 20 kg a été posé dans l’énoncé ; il n’a pas été déduit de K foliaire 0,65 %. Une conversion correcte répond à une question de quantité, pas à la question agronomique « faut-il apporter ? ».

</details>

## 9. Pratique, contrôle et erreurs fréquentes

Préparez un plan de prélèvement réel sans apporter d’engrais, ou travaillez sur des bulletins anonymisés autorisés. Produisez quatre documents : carte d’échantillonnage, tableau des méthodes et unités, budget de matière séparant faits et hypothèses, note de décision avec informations encore nécessaires. Au moins une discordance doit être discutée : sol riche mais feuille faible, eau azotée, stade non comparable ou produit organique à disponibilité incertaine.

Validation : le lecteur peut refaire les calculs, distinguer stock et flux, retrouver la source de chaque plage et comprendre pourquoi un apport est différé. Pour évaluer une correction, comparez des modalités pertinentes et prévoyez à l’avance indicateurs, calendrier et critères ; un simple verdissement après pluie ne prouve pas l’efficacité de l’engrais.

Erreurs à exclure : diagnostiquer sur la couleur seule ; appliquer une plage sans son organe et son stade ; confondre mg/kg et kg/ha ; déduire N annuel d’un carbone organique isolé ; créditer un compost à 100 % ; compter une taille restituée comme exportée ; mélanger P avec P2O5 ; diviser tous les crédits une deuxième fois par le rendement de récupération ; maintenir le budget d’une forte récolte après une mauvaise nouaison.

## Sources primaires et données

- **[S1] CDFA / University of California**, Plant Tissue Sampling in Orchards and Vineyards : https://www.cdfa.ca.gov/is/ffldrs/frep/FertilizationGuidelines/pdf/Orchard_Tissue_Sampling.pdf
- **[S2] CDFA / University of California**, Soil Sampling in Orchards : https://www.cdfa.ca.gov/is/ffldrs/frep/FertilizationGuidelines/pdf/Soil_Sampling_Orchards.pdf
- **[S3] CDFA**, California Fertilization Guidelines, Olives, prélèvement et tableau foliaire : https://www.cdfa.ca.gov/is/ffldrs/frep/FertilizationGuidelines/Olives.html
- **[S4] FAO**, Water quality for agriculture, interprétation de l’eau : https://www.fao.org/4/T0234E/T0234E01.htm
- **[S5] University of California**, Nitrogen in Irrigation Water : https://www.ucanr.edu/site/solution-center-nutrient-management/nitrogen-irrigation-water
- **[S6] University of California**, Fertilizing Olives, 2021, références N et construction d’un budget : https://ucanr.edu/blog/topics-subtropics/article/fertilizing-olives
- **[S7] Oregon State University**, Interpreting compost analyses, EM 9217 : https://extension.oregonstate.edu/catalog/em-9217-interpreting-compost-analyses
- **[S8] University of Minnesota**, Manure sampling and nutrient analysis, conversions P/K : https://extension.umn.edu/agriculture/animals-and-livestock/livestock-operations/manure-sampling-and-nutrient-analysis

[Notice bilingue](../../donnees/A06-LIRE.md) · [Calculateur](../../calculs/nutrition.py). Commandes : `python3 calculs/nutrition.py` puis `python3 calculs/nutrition.py --recolte-kg-ha 4000`. Le programme calcule le scénario annoncé ; il ne choisit aucun seuil ni traitement.

## Niveau atteint et validation encore nécessaire

Vous pouvez auditer des bulletins, repérer un référentiel incompatible et construire un budget transparent avec révision de charge. Il reste à valider localement les protocoles, l’interprétation foliaire, la fourniture du sol, les coefficients de disponibilité et la réponse réelle aux apports. La dose N conditionnelle de cet exercice et l’indétermination de K ne doivent pas être recopiées dans un ordre de travaux sans ce diagnostic.
