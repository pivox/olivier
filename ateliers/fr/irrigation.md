# Atelier irrigation — Mesurer, calculer, vérifier

[Version tounsi](../tn/irrigation.md) · [A05](../../approfondissements/fr/A05-irrigation-bilan-hydraulique.md)

Édition du 11 décembre 2026. Tous les cas et jeux chiffrés sont fictifs. Cet atelier accompagne A05 ; les résultats ne pilotent aucune installation.

## Dire de quelle eau on parle

Commence par le périmètre : verger entier, secteur, arbre ou surface mouillée. Un millimètre sur un hectare correspond à 10 m³. Pour 8 mm sur 2 ha, le volume net est 160 m³. Cette lame rapportée au verger entier ne doit pas être multipliée encore par le pourcentage de surface mouillée.

Le net désigne ici ce qui entre utilement dans le réservoir du modèle. Avec une efficacité globale supposée de 0,80, le brut vaut 160 / 0,80 = 200 m³. Écris toujours ce que cette efficacité inclut. Si elle intègre déjà la non-uniformité, diviser encore par DU compte deux fois le même effet.

Le compteur renseigne le volume passé à son emplacement. Une purge de filtre, une fuite après compteur ou un secteur ouvert en parallèle changent le rapprochement avec le volume reçu par les racines. Trace les points de mesure sur le plan avant de comparer deux nombres.

**À faire :** Dessine les frontières : compteur, secteur, réservoir racinaire. Pour chaque volume, note unité, surface et pertes déjà incluses.

Références : A05

## ET0, ETc et décision d’apport

ET0 décrit une demande climatique de référence. Dans le modèle standard, ETc = Kc × ET0. À ET0 = 5 mm/j et Kc fourni = 0,60, ETc vaut 1 mm/j. Ce résultat ne dit pas, à lui seul, quand ouvrir l’eau : il manque l’état du réservoir et les autres entrées.

Une estimation d’ETc en conditions standard n’est pas une mesure de la consommation réelle d’un arbre stressé. Couvert, évaporation du sol, stade et conduite influencent l’interprétation du coefficient. Un jeune verger ne reprend pas automatiquement les paramètres du verger adulte voisin.

Dans A05, Kc = 0,65 est une hypothèse globale fictive. Pour l’auditer, conserve sa provenance avec la station météo, les unités et les jours manquants. Si une sonde contredit le bilan, commence par vérifier emplacement, mesure et entrées ; modifier Kc pour faire disparaître l’écart masquerait le problème.

**À faire :** Pour une journée, distingue une météo mesurée, un coefficient supposé, une ET calculée et une décision encore à vérifier.

Références : FAO6, A05

## Stock, déficit et capacité du sol

Le dossier A05 utilise TAW = 81 mm, RAW = 36,45 mm et un déficit initial D = 25 mm. Le stock disponible initial vaut donc 81 − 25 = 56 mm. Quand D augmente, le stock diminue. RAW est une limite du modèle sans stress, pas le stock présent dans le sol.

Le calcul de réserve dépend de la profondeur réellement explorée et des teneurs en eau. Le dossier précise si ces teneurs décrivent la terre fine ou le volume total : appliquer deux fois une correction pour cailloux fausse la réserve. Les horizons effectivement explorés se calculent séparément avant addition.

Un sol uniforme est une simplification. Une poche humide près d’un goutteur ne représente pas les zones intermédiaires ni les couches profondes. Documente la position des capteurs et confronte plusieurs points avant d’utiliser un seuil unique. La troisième décimale du calcul ne compense pas une profondeur racinaire inconnue.

**À faire :** Avec TAW = 81 et D = 25, dessine 56 mm disponibles et 25 mm manquants. Liste deux observations qui pourraient invalider ce réservoir homogène.

Références : A05, FAO8

## Fermer le bilan, puis tester ses limites

La convention A05 applique d’abord la pluie infiltrée, évacue le surplus au-delà de la capacité au champ, décide l’irrigation puis ajoute ETc au déficit. Remontée capillaire et flux latéraux sont absents. Une pluie infiltrée ne doit pas être confondue avec une pluie efficace déjà nette de drainage.

Au jour 10, D initial = 31,315 mm et 50 mm de pluie donnent 40 mm infiltrés selon l’hypothèse 80 %. Le drainage vaut 40 − 31,315 = 8,685 mm. Après ETc = 2,600 mm, D final = 2,600 mm. Avec seulement 20 mm de pluie, D final devient 17,915 mm, sans drainage. Il faut recalculer la suite entière.

Le contrôle global vérifie : variation du stock = pluie infiltrée + irrigation nette − ET − drainage. Si la capacité du réseau ne permet plus de rester sous RAW, le simulateur s’arrête au premier jour hors domaine. Continuer avec la même ET standard donnerait une précision trompeuse. Cette alerte n’est pas un diagnostic de stress observé.

**À faire :** Dans le laboratoire, remplace la pluie J10 par 20 mm puis limite la capacité à 1 mm/j. Explique pourquoi le second scénario s’arrête.

Références : A05, FAO8

## Du goutteur au tour d’eau

Le débit s’obtient par volume divisé par durée : 0,75 L recueilli en 15 minutes correspond à 3 L/h. Multiplie ensuite par le nombre de goutteurs du secteur et convertis les litres en mètres cubes. Pour déterminer une durée, utilise le volume brut et le débit effectif au même périmètre.

La DU du quart inférieur compare la moyenne des 25 % de débits les plus faibles à la moyenne générale. Les 16 valeurs A05 donnent 7,6 L/h en moyenne, 6,4 L/h pour les quatre plus faibles, donc 84,21 %. Doubler la durée double les volumes partout et conserve ce rapport.

Une mesure basse oriente l’enquête, elle ne prouve pas seule un colmatage. Compare pression, position, modèle d’émetteur et protocole. Pour deux secteurs fonctionnant successivement, additionne les durées ; avec 6,944 h chacun, le total est 13,889 h. Une fenêtre disponible de 12 h rend ce plan inexécutable tel quel.

**À faire :** Compare les jeux avant/après simulés. Sépare volume moyen, uniformité et temps disponible dans trois conclusions distinctes.

Références : A05, UC

## Contrôler l’eau, le sol et la preuve

Organise le relevé par secteur : date, compteur, pluie, emplacement des mesures, durée de collecte et volumes. Pour chaque donnée, marque mesurée, estimée ou manquante. Garde les valeurs brutes ; une moyenne seule efface les zones les moins alimentées.

ECw désigne la conductivité de l’eau ; ECe concerne un extrait de sol selon une méthode définie. On ne remplace pas l’une par l’autre. Avant de discuter un lessivage, vérifie analyse, profil de sels, drainage et profondeur de nappe. Ajouter un volume fixe à un sol déjà saturé ne résout pas nécessairement la salinité.

Le résultat attendu est un dossier révisable, avec une décision provisoire et la mesure qui la confirmera. La fiche du site conserve ta déclaration, sans certifier une compétence pratique. Les relevés se font sur installation autorisée, sans ouverture sous pression, intervention électrique ou traitement chimique.

**À faire :** Prépare une fiche pour un secteur : données brutes, hypothèses, incohérences, décision à discuter et date du prochain contrôle.

Références : A05, FAO29

## Données du laboratoire

Le bilan suit la convention quotidienne détaillée dans A05. Les scénarios modifient seulement la pluie J10 (50 ou 20 mm) ou la capacité nette maximale (8 ou 1 mm/j). Arrêt au premier dépassement de RAW ; aucun résultat après stress n’est extrapolé.

[CSV météo](../../donnees/A05-meteo.csv) · [CSV bilan de référence](../../donnees/A05-bilan.csv) · [CSV goutteurs](../../donnees/A05-goutteurs.csv)

## Douze cas avec corrections

### Convertir une lame

Données fictives : 12 mm nets sur 2,5 ha de verger entier. Quel volume net en m³ ?

Réponse en m³.

<details><summary>Correction</summary>

12 × 2,5 × 10 = 300 m³. C’est le net ; sans efficacité définie, on ne peut pas annoncer le brut.

</details>

### Passer au volume brut

Besoin net fictif : 18 mm sur 1 ha. Efficacité globale supposée : 0,80. Quel volume brut en m³ ?

Réponse en m³.

<details><summary>Correction</summary>

18 × 10 / 0,80 = 225 m³. Multiplier par 0,80 donnerait moins d’eau brute que nette ; le sens est inversé.

</details>

### Calculer ETc

ET0 = 5 mm/j ; Kc fictif fourni = 0,60. Calcule ETc standard, en mm/j.

Réponse en mm/j.

<details><summary>Correction</summary>

5 × 0,60 = 1 mm/j. Ce n’est ni une mesure d’ET réelle sous stress, ni une instruction d’irriguer 3 mm.

</details>

### Ne pas inverser stock et déficit

Dans A05 : TAW = 81 mm, déficit D = 25 mm. Quel stock d’eau disponible reste-t-il dans le modèle ?

Réponse en mm.

<details><summary>Correction</summary>

Le stock disponible vaut TAW − D = 56 mm. RAW = 36,45 mm est une autre notion : limite de déficit du modèle sans stress.

</details>

### Suivre la forte pluie J10

A05 J10 : déficit initial 31,315 mm ; 40 mm infiltrés. Avant ET, combien de millimètres dépassent la capacité au champ ?

Réponse en mm.

<details><summary>Correction</summary>

40 − 31,315 = 8,685 mm de drainage dans ce réservoir. L’ET de 2,600 mm intervient ensuite ; elle ne se soustrait pas une deuxième fois au drainage.

</details>

### Mesurer un débit

Un récipient contient 0,75 L après 15 minutes sous un goutteur. Quel débit en L/h ?

Réponse en L/h.

<details><summary>Correction</summary>

15 minutes = 0,25 h ; 0,75 / 0,25 = 3 L/h. Diviser par 15 sans conversion donne des litres par minute.

</details>

### Calculer la DU

Jeu A05 avant correction simulée : moyenne totale 7,6 L/h ; moyenne des 4 plus faibles 6,4 L/h. Calcule DU en %.

Réponse en %.

<details><summary>Correction</summary>

100 × 6,4 / 7,6 ≈ 84,21 %. Il faut trier les débits, pas prendre arbitrairement les quatre premiers points du plan.

</details>

### Allonger le temps suffit-il ?

Tous les débits restent constants. Tu doubles la durée d’arrosage. Quel effet sur la DU du quart inférieur ?

1. Elle double.
2. Elle reste identique ; les volumes doublent partout.
3. Elle atteint automatiquement 100 %.

<details><summary>Correction</summary>

Le rapport quart bas / moyenne reste identique. Un temps plus long ne corrige pas la répartition des débits ; il peut apporter trop aux zones les mieux servies.

</details>

### Nouvelle pluie, nouveau bilan

Transfert : A05 J10 reçoit 20 mm de pluie au lieu de 50. Fraction infiltrée 0,80 ; déficit initial 31,315 ; ETc 2,600 ; aucune irrigation. Quel déficit final ?

Réponse en mm.

<details><summary>Correction</summary>

20 × 0,80 = 16 mm infiltrés ; pas de surplus. D final = 31,315 − 16 + 2,600 = 17,915 mm. Recalculer les jours suivants.

</details>

### Le réseau peut-il exécuter le plan ?

Deux secteurs fonctionnent successivement 6,944 h chacun. La ressource est disponible 12 h/j. Quelle conclusion ?

1. Le plan tient, car chaque secteur reste sous 12 h.
2. Ouvrir les deux ensemble sans vérifier la capacité.
3. 13,889 h sont nécessaires : revoir l’organisation et les hypothèses.

<details><summary>Correction</summary>

Les temps successifs s’additionnent. Le déficit de temps ne disparaît pas dans une moyenne. Un fonctionnement simultané exige de vérifier débit disponible, pression et hydraulique.

</details>

### Éviter une double correction

Une efficacité globale de 0,80 est définie comme incluant déjà les pertes et la non-uniformité. On propose de diviser le net par 0,80, puis encore par DU.

1. Refuser cette double correction ; expliciter les périmètres avant calcul.
2. Toujours appliquer les deux pour être prudent.
3. Multiplier les deux coefficients par le besoin net.

<details><summary>Correction</summary>

Le même effet serait compté deux fois. Une approche explicite du quart bas est possible, mais exige une autre décomposition des pertes ; on ne l’ajoute pas sans revoir le modèle.

</details>

### Eau salée et sol humide

Une analyse indique ECw élevée, la surface est humide et le drainage est inconnu. Quelle prochaine étape est justifiée ?

1. Ajouter systématiquement 30 % d’eau.
2. Vérifier profil de sol, sels, nappe et drainage avant de définir une stratégie.
3. Considérer ECw comme la mesure directe ECe du sol.

<details><summary>Correction</summary>

Une ECw ne remplace pas une analyse de sol. Un lessivage suppose un drainage approprié ; le supplément nécessaire ne se déduit pas de cette seule information.

</details>

## Fiche de terrain

Date ; secteur ; provenance des données (mesurée/estimée/manquante) ; relevés bruts ; objectif ; hypothèses ; décision provisoire ; contrôles manquants ; références des preuves ; relecture par une personne compétente ; prochain contrôle. Lecture, calcul juste et pratique validée restent distincts.

## Sources et limites

- [Olivier — Dossier A05 et jeux de données pédagogiques](https://github.com/pivox/olivier/blob/fc9b29f482bee499df4e1f5c3ca515a5763a3515/approfondissements/fr/A05-irrigation-bilan-hydraulique.md) — Dossier du dépôt : conventions de calcul, hypothèses de sol, réseau et données fictives. Les simulateurs reproduisent ce cas, sans décrire une exploitation observée.
- [FAO56 — Chapitre 6, coefficient cultural simple (édition 1998)](https://www.fao.org/4/X0490E/x0490e0b.htm) — Définition ETc = Kc × ET0 en conditions standard. Les coefficients fournis ici sont fictifs ; aucun tableau ancien n’est présenté comme un coefficient local actuel.
- [FAO56 — Chapitre 8, réserve et bilan hydrique (édition 1998)](https://www.fao.org/4/X0490E/x0490e0e.htm) — TAW, RAW, stress et conservation de l’eau. Le modèle A05 ne représente ni la nappe, ni les transferts latéraux, ni la variabilité spatiale du bulbe humide.
- [UC ANR — What Does the Professional Evaluation Information Mean?](https://www.ucanr.edu/site/maintenance-microirrigation-systems/what-does-professional-evaluation-information-mean) — Mesure des débits et interprétation de l’uniformité de distribution. Le jeu de 16 valeurs est un exercice, pas une certification du réseau.
- [FAO — Water quality for agriculture, §2.4](https://www.fao.org/4/T0234e/T0234E03.htm) — Salinité, lessivage et nécessité du drainage. Aucun volume de lessivage ni traitement de nettoyage n’est prescrit dans cet atelier.
