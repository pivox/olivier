[نسخة بالتونسي](../tn/A02-diagnostic-sol-climat-conception.md) · [Approfondissements](../README.md) · [Accueil](../../README.md)

# A02 — Du diagnostic sol–climat à deux implantations calculées

## Objectif, prérequis et statut du cas

Vous devez pouvoir constituer un dossier de terrain, calculer une réserve par horizon, expliquer un bilan hydrique et dessiner une implantation dont les surfaces, rangs et arbres concordent. Les cours [04](../../formation/fr/04-climat.md) à [07](../../formation/fr/07-systemes-plantation.md) constituent les prérequis. Une carte, un tableur et la maîtrise des conversions m²/ha et mm/m³ sont nécessaires.

**Le domaine de 120 ha présenté ici est fictif, situé pédagogiquement dans le contexte de Mahdia.** Aucune coordonnée, pluie, analyse ou disponibilité d'eau ne décrit une exploitation réelle. Les choix d'écartement ne sont pas des recommandations régionales. Le cas enseigne une procédure de décision, y compris le refus d'un déploiement que les ressources ne permettent pas de justifier.

Les fichiers [profils](../../donnees/A02-profils.csv), [climat](../../donnees/A02-climat-synthetique.csv), [bilan](../../donnees/A02-bilan-mensuel.csv) et [notice bilingue](../../donnees/A02-NOTICE.md) permettent de refaire les calculs.

## 1. Définir la décision avant les prélèvements

Le projet vise une production d'huile avec circulation mécanisée. Les questions sont : où les racines peuvent-elles fonctionner, quelle eau peut réellement être livrée, quels volumes de couronne et passages resteraient compatibles, et quelle surface engager avant validation ? L'évaluation d'une terre dépend de l'usage envisagé : une qualité de sol abstraite ne suffit pas à choisir un système. [S1]

Constituer un fond de plan avec limites vérifiées, servitudes, relief, écoulements, accès, lignes et ouvrages. Séparer document cadastral, levé topographique et esquisse de travail. Photographier les points bas après pluie si possible. Rechercher aussi l'historique : cultures, terrassements, zones remblayées, passages lourds et anciens dépérissements. Une couleur différente sur une image mérite une vérification ; elle n'identifie pas automatiquement une maladie ou un type de sol.

Dans le cas, le rectangle mesure **1 200 m d'ouest en est et 1 000 m du sud au nord**, soit 1 200 000 m² = 120 ha. La pente générale fictive est de 0,3 % vers l'est. Il n'y a pas d'oued traversant le rectangle ; cette absence est une donnée du cas, à vérifier sur un terrain réel. Les coordonnées sont locales, avec l'origine au coin sud-ouest.

## 2. Observer les horizons et organiser l'échantillonnage

### Un profil est une succession de milieux

La profondeur d'une fosse n'est pas nécessairement la profondeur accessible aux racines. Décrire chaque changement d'horizon : limites, texture, structure, cailloux, compacité, racines, fissures, carbonates et signes d'engorgement. Les recommandations FAO de description du sol fournissent un vocabulaire reproductible ; elles ne transforment pas une observation isolée en carte complète. [S2]

Un horizon compact peut limiter l'exploration, une discontinuité de texture modifier les transferts, et une zone saturée priver les racines d'oxygène. À l'inverse, une couche claire ou calcaire n'est pas automatiquement imperméable. Vérifier la continuité et la fissuration. Un pénétromètre dépend fortement de l'humidité au moment du passage : comparer des mesures faites dans des états très différents peut attribuer au sol une différence due à l'eau.

### Plan de reconnaissance proposé pour ce cas

Le premier découpage distingue S1, S2 et S3. Prévoir **quatre profils par unité**, positionnés après reconnaissance, et **36 sondages à la tarière** sur des transects traversant les limites supposées. Ce sont des effectifs pédagogiques de départ, à augmenter si les résultats divergent. Les ouvertures profondes relèvent d'une équipe équipée ; l'apprenant observe depuis une position sécurisée, sans entrer dans une fosse non protégée.

Pour chaque profil : identifiant, coordonnées locales, date, état d'humidité, photographie avec échelle, profondeurs haut/bas, description et échantillons distincts par horizon. Les profils représentatifs fournis dans le CSV sont synthétiques ; ils ne prétendent pas être la moyenne de douze fosses réellement ouvertes.

Pour la chimie de surface, créer trois sous-zones dans chaque unité et un composite de dix prélèvements de **0–20 cm** par sous-zone, soit neuf composites. Cette profondeur est choisie pour la question comparative du cas. Les prélèvements profonds restent séparés par horizon ; ne pas mélanger 0–20 cm et 40–70 cm pour « représenter toute la racine ». Prélever séparément une tache anormale. Nettoyer les outils entre unités et suivre les contenants, conservation et délais demandés par le laboratoire.

La fiche de transmission précise analyses, méthodes et unités : texture de la terre fine, carbone ou matière organique avec méthode, pH avec milieu d'extraction, carbonates totaux et éventuellement actifs, conductivité avec type d'extrait, paramètres nutritifs utiles à la décision. Demander la **CE de l'extrait de pâte saturée, ECe**, si c'est elle que l'interprétation emploie. Une conductivité mesurée sur un extrait 1:5 ne s'interprète pas comme la même valeur d'ECe.

### Mini-essai d'infiltration, sans surinterprétation

Sur au moins trois positions comparables par unité, noter humidité initiale, état de surface et végétation. Un anneau de diamètre intérieur mesuré **150 mm** reçoit une lame de 10 mm : volume = π × 0,075² × 0,010 = 0,0001767 m³, soit **177 mL** environ. Enfoncer l'anneau avec précaution, protéger la surface pendant le remplissage puis mesurer le temps après libération. Répéter trois apports identiques et conserver tous les temps.

Ce mini-essai original compare des situations ; il n'est pas une mesure certifiée de conductivité hydraulique saturée. L'infiltration latérale, l'enfoncement de l'anneau et l'humidité initiale influencent la valeur. Les méthodes NRCS soulignent la nécessité d'un protocole et de répétitions cohérentes. [S3] Une surface qui absorbe vite n'exclut pas un horizon profond freinant le drainage.

## 3. Calculer une réserve par horizon

La réserve utile simplifiée représente l'eau comprise entre la teneur à capacité au champ et celle au point de flétrissement, sur le volume accessible. Texture, fragments grossiers et profondeur limitante modifient cette réserve. Une argile peut retenir beaucoup d'eau sans rendre toute cette eau accessible. [S4]

Dans ce cas, les teneurs sont **volumiques dans la terre fine**, les cailloux sont supposés ne pas fournir d'eau disponible et l'intégralité des horizons indiqués est supposée exploitable :

**RUᵢ (mm) = (θCC − θPF) × épaisseur (m) × 1 000 × (1 − fraction volumique de cailloux).**

| Unité | Horizon, m | θCC | θPF | Cailloux | RU de l'horizon, mm |
|---|---|---:|---:|---:|---:|
| S1 | 0–0,30 | 0,30 | 0,15 | 10 % | 40,50 |
| S1 | 0,30–0,70 | 0,28 | 0,14 | 15 % | 47,60 |
| S1 | 0,70–1,20 | 0,25 | 0,13 | 20 % | 48,00 |
| S2 | 0–0,25 | 0,20 | 0,08 | 5 % | 28,50 |
| S2 | 0,25–0,65 | 0,17 | 0,07 | 10 % | 36,00 |
| S2 | 0,65–1,00 | 0,16 | 0,07 | 15 % | 26,775 |
| S3 | 0–0,20 | 0,28 | 0,16 | 20 % | 19,20 |
| S3 | 0,20–0,45 | 0,26 | 0,15 | 40 % | 16,50 |

Ainsi **RU S1 = 136,10 mm ; S2 = 91,275 mm ; S3 = 35,70 mm**. Pour S1, deuxième horizon : (0,28 − 0,14) × 0,40 × 1 000 × 0,85 = 47,60 mm. Dans S3, la couche limitante située à 0,45 m réduit le volume retenu dans le calcul ; cela ne signifie pas que tous les oliviers s'arrêtent à cette profondeur.

Trois vérifications précèdent l'usage opérationnel. Les teneurs massiques nécessitent une conversion avec masse volumique ; elles ne s'insèrent pas directement dans cette formule. Une teneur déjà rapportée au sol entier ne doit pas recevoir une seconde correction des cailloux. Enfin, racines présentes, eau chimiquement accessible et volume effectivement mouillé ne sont pas automatiquement identiques. Une réserve théorique ne fixe donc pas seule la dose ou l'intervalle d'irrigation.

## 4. Lire une série climatique et ses limites

L'INM propose notamment des normales mensuelles 1981–2010 : une normale décrit une période et ne remplace ni une série récente ni les extrêmes d'un site. [S5] Pour un vrai projet, demander station, coordonnées, altitude, période, pas de temps, lacunes, changement d'instrument et traitement des manques. Examiner pluie événementielle, températures extrêmes, vent et séquences sèches en plus des moyennes.

Voici **une année synthétique**, sans prétention de représentativité :

| Mois | P, mm | ET0, mm | Mois | P, mm | ET0, mm |
|---|---:|---:|---|---:|---:|
| Janvier | 45 | 50 | Juillet | 1 | 190 |
| Février | 35 | 65 | Août | 3 | 170 |
| Mars | 30 | 95 | Septembre | 20 | 130 |
| Avril | 25 | 120 | Octobre | 45 | 95 |
| Mai | 12 | 155 | Novembre | 50 | 65 |
| Juin | 4 | 175 | Décembre | 40 | 45 |
| **Total annuel** | **310** | **1 355** | | | |

ET0 exprime une demande atmosphérique de référence ; elle n'est pas l'eau consommée directement par n'importe quelle oliveraie. La méthode FAO distingue ET0 et ETc via des coefficients et conditions culturales. [S6] Une série de températures seule ne donne pas automatiquement l'ET0 de référence utilisée ici. On conserve les valeurs fournies pour apprendre le bilan.

### Un modèle mensuel explicite

On suppose, uniquement pour l'exercice, pluie infiltrante = 0,85 P et ETc = 0,35 ET0. Le coefficient 0,35 est constant et hypothétique, **sans validation pour le peuplement ni pour les jeunes plants**. Le stock initial vaut RU. On maintient dans le modèle un plancher de 40 % de RU ; ce choix pédagogique n'est pas un seuil physiologique garanti.

À chaque mois : stock provisoire = stock précédent + pluie infiltrante − ETc ; drainage = excès positif au-dessus de RU ; irrigation nette = déficit positif sous 0,4 RU ; stock final = stock provisoire − drainage + irrigation nette. Le même flux n'est jamais soustrait deux fois. L'ordre des événements à l'intérieur du mois n'est pas connu : ce modèle ne dimensionne pas seul un tour d'eau journalier.

Pour S1, janvier donne 136,10 + 38,25 − 17,50 = 156,85 mm : 20,75 mm drainent et le stock revient à 136,10 mm. En juin, le stock commence à 63,55 mm ; 63,55 + 3,40 − 61,25 = 5,70 mm. Le plancher est 54,44 mm, donc l'apport net simulé vaut **48,74 mm**.

| Unité | Apport net annuel, mm | Drainage, mm | Stock fin, mm | Variation de stock, mm |
|---|---:|---:|---:|---:|
| S1 | 199,840 | 27,750 | 97,440 | −38,660 |
| S2 | 226,735 | 27,750 | 79,510 | −11,765 |
| S3 | 260,080 | 49,330 | 35,700 | 0 |

Vérification S1 : 263,50 + 199,84 − 474,25 − 27,75 = **−38,66 mm**. Le besoin annuel n'est donc pas simplement ETc − pluie infiltrante : la variation du stock et le drainage comptent.

## 5. Deux implantations entièrement comptées

![Plan synthétique de 120 ha, unités de sol et pilote](../../assets/diagrammes/A02-plan-120ha.svg)

La bande de services ouest occupe x = 0 à 100 m, soit **10 ha**. Deux tournières de 20 m occupent le nord et le sud entre x = 100 et 1 200 m : 1 100 × 40 = 44 000 m², soit **4,4 ha**. Elles ne chevauchent pas la bande de services dans ce calcul. Le rectangle utile, x = 100–1 200 et y = 20–980, représente **105,6 ha**.

S1 s'étend de x = 100 à 450 : 33,6 ha. S2 de 450 à 800 : 33,6 ha. S3 de 800 à 1 200 : 38,4 ha. L'alimentation principale peut suivre la tournière ; aucun ouvrage extérieur à la bande de services n'est ajouté discrètement. Si une étude hydraulique impose un autre bassin ou fossé, il faudra retrancher sa surface et recompter.

**Option P, espacement 10 × 10 m.** Les rangs sont nord–sud. Les abscisses sont 105, 115, …, 1 195 m : 110 rangs. Les arbres se placent à y = 25, 35, …, 975 m : 96 par rang. Total **10 560 arbres**, dont 3 360 en S1, 3 360 en S2 et 3 840 en S3. La densité nette est 100 arbres/ha ; rapportée à la propriété entière, elle est 88 arbres/ha.

L'option fournit plus d'espace par arbre et de latitude pour les passages. Elle constitue ici un candidat à conduite majoritairement pluviale, à confronter à des références locales de croissance et de production. Elle ne démontre ni l'absence de concurrence hydrique ni la viabilité sur S3. Un grand espacement ne crée pas une réserve de sol supplémentaire par mètre carré.

**Option I, espacement 8 × 5 m.** Les abscisses sont 104, 112, …, 1 192 m : 137 rangs. Les ordonnées 22,5, 27,5, …, 977,5 m donnent 192 arbres par rang. Total **26 304 arbres** : 8 448 en S1, 8 256 en S2 et 9 600 en S3. La densité géométrique théorique est 250 arbres/ha ; le comptage réel donne 249,09 par hectare utile et 219,2 par hectare brut.

I réduit l'espace disponible par couronne et augmente les besoins de maîtrise de l'architecture et d'accès à l'eau. Le choix du cultivar et du mode de récolte doit être compatible avec le volume adulte recherché. Les principes de conception d'un verger demandent cette cohérence entre matériel végétal, système et mécanisation. [S7] Ici, l'orientation nord–sud est une hypothèse sur terrain faiblement pentu ; des contraintes d'érosion ou de circulation pourraient la modifier.

Le matériel fictif exige une enveloppe de retournement de 12 m : les 20 m réservés la contiennent géométriquement. Ce contrôle ne remplace pas un essai du matériel réel avec outil et charge. Vérifier largeur en travail, déport, rayon de braquage, pente et zones de croisement.

## 6. Arbitrage de l'eau : pourquoi le plan dense intégral est écarté

Le cas accorde **80 000 m³/an disponibles à la parcelle**, une provision indépendante de 5 000 m³ pour aléas et un rendement d'application hypothétique de 0,85. Ce volume n'est ni un droit d'eau réel ni une garantie de qualité. Une analyse de l'eau doit examiner notamment conductivité, composition ionique et sodium avec leur relation au sol et au drainage. [S8]

Pour les 105,6 ha, la pondération des trois unités donne **286 118 m³ bruts environ** dans l'année de base : somme des besoins nets en mm × surfaces en ha × 10 / 0,85. C'est déjà très supérieur au volume disponible. L'option I intégrale est écartée dans les hypothèses du cas ; un puits au débit momentané élevé ne répare pas un déficit de volume annuel.

Le scénario sec multiplie P par 0,7 et ET0 par 1,1. Sur S1, il demande 274,29 mm nets la première année, avec un stock final de 65,64 mm. Une seconde année identique commence **à 65,64, pas à 136,10 mm** : le besoin passe à **337,225 mm**. Remettre le stock à plein chaque janvier inventerait une ressource.

Un pilote de 20 ha semblerait tenir la première année sèche : 64 539 m³ environ, plus 5 000 m³ de provision. Mais la deuxième année sèche demanderait 79 347 m³, plus la provision, soit **84 347 m³**. Il dépasse le plafond.

**Décision résolue du cas : réserver un pilote de 18 ha dans S1**, x = 100–300 m, y = 20–920 m. Il comporte 25 rangs espacés de 8 m et 180 plants espacés de 5 m, soit **4 500 plants**. Les besoins simulés de la deuxième année sèche valent 337,225 × 18 × 10 / 0,85 = **71 412 m³**, soit **76 412 m³ avec provision**. Le reste reste disponible pour observation et conception ; on ne promet pas que toute la surface restante pourra ensuite recevoir la même grille. Les raccordements et dégagements de l'extension devront être redessinés.

Cette décision est un **dimensionnement de phase pilote sous hypothèses**, pas une validation du besoin réel de jeunes arbres. Le modèle a volontairement testé une demande uniforme de scénario. Mesures du couvert, bilan quotidien, débit à la pression de service, qualité d'eau, suivi racinaire et rendement d'application restent des conditions de passage à l'exécution. En cas de rendement réel de 0,75, le même pilote dépasserait le budget : il faudrait réduire la surface ou modifier le projet sur preuve. L'option P demeure une alternative à évaluer avec des références pluviales ; la rentabilité n'est pas établie par ce dossier physique.

## 7. Exercices corrigés

### Exercice 1 — Une couche oubliée

Dans S1, un opérateur utilise 0,15 m³/m³ sur 1,20 m sans correction de cailloux. Quel résultat obtient-il ? Comparez au calcul par horizons et expliquez deux erreurs.

<details><summary>Corrigé argumenté</summary>

Il obtient 0,15 × 1,20 × 1 000 = **180 mm**, contre **136,10 mm**. L'écart est 43,90 mm, soit environ 32,26 % de la réserve calculée correctement pour le cas. Il généralise la différence θCC−θPF du premier horizon aux autres et ignore les fragments grossiers. Une autre erreur possible serait de supposer 1,20 m accessible sans observation : ici cette profondeur est une donnée du cas, pas une constante de l'espèce.

</details>

### Exercice 2 — Densité et limites de parcelle

Pourquoi 105,6 × 250 = 26 400 ne donne-t-il pas le nombre exact d'arbres d'I ? Combien de plants et d'hectares représente le pilote ?

<details><summary>Corrigé argumenté</summary>

Le calcul de densité ne tient pas compte du nombre entier de rangs compatible avec les marges. La grille décrite contient 137 × 192 = **26 304 arbres**, soit 96 de moins. Le pilote de 200 × 900 m représente **18 ha** ; 25 × 180 = **4 500 plants**. Il est inclus dans S1, donc sa surface ne s'ajoute ni à 33,6 ha ni à 105,6 ha.

</details>

### Exercice 3 — Eau, rendement et marge de décision

Avec 337,225 mm nets, 80 000 m³ disponibles, une provision de 5 000 m³ et un rendement réel de 0,75, quelle surface maximale donne le calcul ? Est-ce une surface à planter automatiquement ?

<details><summary>Corrigé argumenté</summary>

La surface maximale arithmétique vaut (80 000 − 5 000) × 0,75 / (337,225 × 10) = **16,68 ha environ**. À 18 ha, le besoin brut plus provision vaut 85 934 m³. Le calcul ne valide ni les pointes journalières, ni la qualité de l'eau, ni l'homogénéité du sol. Une phase arrondie à 16 ha laisserait une marge géométrique et hydrique à réévaluer ; elle ne devient pas automatiquement la recommandation finale.

</details>

### Exercice 4 — Une infiltration rapide suffit-elle ?

La lame de 10 mm disparaît en cinq minutes dans l'anneau de 150 mm. Calculez la vitesse apparente, puis expliquez pourquoi elle ne prouve pas l'absence d'engorgement profond.

<details><summary>Corrigé argumenté</summary>

10/5 = 2 mm/min, soit **120 mm/h**. Le volume versé est environ 177 mL. Il s'agit d'une vitesse apparente de ce petit essai, affectée par les écoulements latéraux et l'état initial. Un horizon profond peu perméable peut retenir ensuite l'eau infiltrée. Le profil, les répétitions et l'observation après pluie répondent à une autre échelle que l'anneau.

</details>

## 8. Épreuve de terrain et contrôle qualité

Produire une carte d'unités provisoires, deux profils décrits sous encadrement, un registre de prélèvements, un bordereau de laboratoire complet et une implantation de petite surface piquetée. Le correcteur doit pouvoir retrouver les points, lire les profondeurs et recalculer une RU sans demander les unités. Sur le piquetage, contrôler diagonales, marges et nombre entier de positions ; une formule de densité seule ne valide pas le travail.

Pour le dossier de décision, remettre les données brutes, hypothèses, deux plans, calculs d'eau et liste des conditions d'exécution. La validation pédagogique exige conservation de la masse d'eau, aucune double soustraction, aucune surface comptée deux fois et une analyse de scénario qui conserve le stock d'une année à l'autre. Le choix doit changer si une hypothèse décisive change.

Erreurs fréquentes : assimiler profondeur de forage et profondeur racinaire ; mélanger horizons ou méthodes d'extraction ; lire la moyenne annuelle comme une sécurité estivale ; confondre débit et volume ; calculer tous les arbres sur la surface brute ; transformer une réserve théorique en fréquence de goutte-à-goutte ; oublier les incertitudes de qualité et de mesure.

## Sources et portée

Les géométries, données, budgets, mini-essai et décisions sont des constructions pédagogiques originales. Les sources étayent les cadres scientifiques, sans fournir les nombres du cas.

- **[S1] FAO**, *A Framework for Land Evaluation* : [cadre d'évaluation des terres](https://www.fao.org/4/x5310e/x5310e00.htm).
- **[S2] FAO**, *Guidelines for Soil Description*, 2006 : [manuel de description](https://www.fao.org/4/a0541e/a0541e.pdf). Utilisé pour la description, sans prétendre à une classification WRB à jour.
- **[S3] USDA NRCS**, *Soil Infiltration* : [fiche méthodologique](https://www.nrcs.usda.gov/sites/default/files/2022-10/Soil%20Infiltration.pdf). Le mini-essai de ce dossier est explicitement adapté et non normalisé.
- **[S4] USDA NRCS**, *Available Water Capacity* : [fiche sur réserve et facteurs limitants](https://www.nrcs.usda.gov/sites/default/files/2022-10/nrcs142p2_051590.pdf).
- **[S5] Institut National de la Météorologie, Tunisie**, [données climatiques et période des normales](https://www.meteo.tn/fr/donnees-climatiques).
- **[S6] FAO**, Allen et collaborateurs, *Crop Evapotranspiration*, bulletin 56 : [ET0, ETc et bilan](https://www.fao.org/4/x0490e/x0490e00.htm).
- **[S7] Conseil oléicole international**, *Production Techniques in Olive Growing*, 2007 : [ouvrage technique](https://www.internationaloliveoil.org/wp-content/uploads/2019/12/Olivicultura_eng.pdf), conception des plantations. Les espacements du cas ne sont pas extraits comme recommandations de cet ouvrage.
- **[S8] FAO**, Ayers et Westcot, *Water Quality for Agriculture*, bulletin 29 : [qualité de l'eau et contexte sol–drainage](https://www.fao.org/4/t0234e/t0234e00.htm).

## Niveau atteint par ce dossier et validation encore nécessaire

| Compétence | Niveau accessible avec ce dossier | Validation encore nécessaire |
|---|---|---|
| Décrire et échantillonner une unité | Plan et fiches préparés, limites comprises | Reconnaissance réelle, encadrement des profils, contrôle du laboratoire |
| Calculer RU et bilan | Calculs complets, scénarios reproductibles | Mesures du volume exploité, paramètres du couvert et suivi quotidien |
| Dessiner une implantation | Surfaces, marges, rangs et arbres cohérents | Levé réel, matériel, écoulements, ouvrages et piquetage contrôlés |
| Choisir une phase de projet | Arbitrage explicite selon les contraintes du cas | Eau mobilisable, qualité, essais agronomiques et étude économique |

Ni le diagnostic d'une parcelle réelle, ni sa capacité de production, ni un droit d'eau n'ont été validés par cet exercice.
