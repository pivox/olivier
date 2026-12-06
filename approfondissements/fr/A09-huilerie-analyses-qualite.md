# A09 — Piloter une huilerie, interpréter les analyses et préserver la qualité

[Accueil](../../README.md) · [بالتونسي](../tn/A09-huilerie-analyses-qualite.md) · [Données et notice](../../donnees/A09-NOTICE.md)

## Objectif, prérequis et livrable

Après les modules 21 à 24, tu sais nommer les opérations et distinguer rendement, récupération, qualité et authenticité. Ici, tu construis un **dossier technique de lot** : état de la matière première, bilan des flux, essai de réglage, interprétation d'analyses, suivi sensoriel et décision de stockage. Prévois plusieurs séances, un tableur et une visite encadrée de moulin. Le livrable est un rapport avec calculs reproductibles et une conclusion limitée à ce que les preuves permettent.

Tous les chiffres d'exploitation et d'analyse ci-dessous sont **synthétiques**. Ils ne décrivent ni une huilerie tunisienne réelle ni les performances attendues du projet de 120 ha. Les référentiels sont distingués des exemples ; les valeurs d'essai ne sont pas des prescriptions constructeur.

## 1. Comprendre pourquoi un réglage produit un effet

Le broyage ouvre les tissus, mais toute l'huile libérée ne forme pas immédiatement une phase facile à séparer. Une partie reste en petites gouttes, associée à des fragments ou entraînée dans une émulsion. Le malaxage favorise leur regroupement, appelé **coalescence**. La viscosité, l'humidité, la structure de la pâte et le temps de contact influencent ensuite la séparation. Un essai expérimental de coalescence ne donne donc pas une durée optimale universelle [S1].

La température et la durée agissent également sur des transformations enzymatiques et sur l'exposition à l'oxygène. Chercher seulement la masse d'huile extraite ignore les conséquences possibles sur les composés aromatiques et la stabilité. Un bénéfice observé sur une variété, une maturité ou une installation doit être confirmé dans le contexte cible. On compare un système **matière première–machine–conduite**, pas un bouton isolé.

Dans un décanteur, le bol impose une accélération centrifuge et la vis évacue les solides. Le débit, la différence de vitesse entre bol et vis, les niveaux internes et les caractéristiques de la pâte interagissent. Des essais industriels montrent précisément l'intérêt de mesurer simultanément la séparation et l'énergie, au lieu de supposer qu'un débit plus faible améliore tout [S2]. La vitesse différentielle ne se transpose pas d'un modèle de machine à l'autre.

Prépare une fiche d'équipement avec modèle, plage autorisée, capteurs, points de prélèvement, consigne affichée et valeur réellement mesurée. Note la température **de la pâte**, son emplacement et l'heure ; celle de l'eau de la double enveloppe ne répond pas à la même question. Pour une opération continue, renseigne le temps de séjour et les volumes morts. Avant intervention, le responsable applique les règles de consignation et de sécurité de l'installation.

## 2. Diagnostiquer dans le bon ordre

Un rendement industriel faible peut provenir d'olives pauvres en huile, d'une récupération insuffisante ou d'une erreur de comptage. Le diagnostic commence donc par quatre vérifications : poids net reçu, représentativité du prélèvement, teneur en huile sur une base explicite et quantité effectivement livrée en cuve.

Ensuite, examine les résidus. Beaucoup d'huile dans le grignon oriente vers la préparation de pâte et la séparation ; beaucoup dans la phase aqueuse oriente vers une autre sortie et ses conditions. Mais un prélèvement ponctuel au démarrage peut décrire une transition, pas le régime stabilisé. Relie chaque prélèvement à la période de production et conserve les stocks de début et fin. Le guide COI des moulins fournit un cadre de traçabilité et de maîtrise des opérations [S3].

Une matrice de diagnostic utile contient « observation », « hypothèses concurrentes », « mesure discriminante » et « décision ». Exemple : huile trouble ne signifie pas automatiquement défaut de décanteur ; eau résiduelle, particules, conditions de clarification et prélèvement peuvent intervenir. La mesure discriminante doit séparer ces hypothèses avant de modifier la ligne.

## 3. Cas résolu : fermer la masse ne ferme pas le bilan d'huile

Dans [A09-bilan-matiere.csv](../../donnees/A09-bilan-matiere.csv), une période délimitée reçoit 5 000 kg d'olives et 300 kg d'eau. On suppose une variation nette de stock nulle. Les sorties mesurées sont : 960 kg d'huile clarifiée, 3 900 kg de grignon humide, 420 kg de phase aqueuse et 20 kg de rejets.

**Masse totale :** 5 000 + 300 = 960 + 3 900 + 420 + 20 = **5 300 kg**. L'égalité arithmétique ne prouve pas l'absence d'erreurs compensatrices.

L'huile des olives représente 22 % de leur matière fraîche : 5 000 × 0,22 = **1 100 kg**. Le rendement industriel est 960 / 5 000 = **19,2 %** ; la récupération apparente est 960 / 1 100 = **87,27 %**. Les deux pourcentages ont des dénominateurs différents.

Les résidus contiennent respectivement 3,2 %, 0,8 % et 3 % d'huile sur matière fraîche. L'huile retrouvée hors produit vaut 3 900 × 0,032 + 420 × 0,008 + 20 × 0,03 = **128,76 kg**. Le total expliqué est 960 + 128,76 = **1 088,76 kg**. Il reste **11,24 kg**, soit environ 1,02 % de l'huile entrante, à expliquer par les prélèvements, les mesures, les stocks ou un flux omis. Les 140 kg non récupérés ne sont donc pas tous une « perte inconnue ».

Le grignon contient 62 % d'eau. Sa matière sèche est 3 900 × 0,38 = **1 482 kg** ; ses 124,8 kg d'huile correspondent à **8,42 % sur matière sèche**. Comparer directement 3,2 % humide à 8,42 % sec serait une erreur. La caractérisation des olives exige la même vigilance sur la base de calcul [S4].

## 4. Concevoir un essai de ligne interprétable

Une question praticable est : « Sur ce lot et cette ligne, quel effet ont deux modalités de durée et deux modalités de température sur la récupération, à débit fixé ? » Dans [A09-essais-ligne.csv](../../donnees/A09-essais-ligne.csv), les modalités fictives sont A = 24 °C/25 min, B = 24 °C/35 min, C = 26 °C/25 min et D = 26 °C/35 min. Le débit vaut 2 000 kg/h ; chaque passage couvre 1 000 kg.

Les quatre combinaisons forment un petit **plan factoriel** : chaque température est testée à chaque durée. Deux blocs représentent deux séquences de matière comparable. Dans la vraie préparation, répartis la matière et tire l'ordre au sort avant production ; le CSV fournit déjà l'ordre retenu. Définis avec l'opérateur la stabilisation et l'évacuation de la transition, sans les confondre avec l'échantillon d'essai. Conserve broyage, eau ajoutée et autres paramètres, ou documente chaque différence.

Les moyennes d'huile récupérée sont A **185**, B **190,5**, C **189,5** et D **194,5 kg/t**. À température fixée, l'effet de dix minutes supplémentaires vaut 5,5 kg/t à 24 °C et 5 kg/t à 26 °C. Leur moyenne est **5,25 kg/t**. L'effet moyen des deux degrés vaut **4,25 kg/t**. Ce sont des effets descriptifs de huit passages synthétiques, pas une preuve de généralisation.

Avant de choisir D, il manque les analyses, le jury, l'énergie, le débit réel soutenable et les coûts. Un passage demandant davantage de temps peut saturer les malaxeurs et augmenter l'attente des fruits. Si un gain de 9,5 kg/t vaut fictivement 190 DT/t mais entraîne une perte de valeur de 250 DT/t sur l'huile vendue, la modification détruit 60 DT/t avant les autres coûts. L'essai doit produire une décision multicritère.

## 5. Écrire un cahier d'analyse, puis lire le rapport

Le cahier précise l'identité du lot, son homogénéité, l'échantillonnage, le conditionnement, la date, la question et le marché visé. Demander « une analyse complète » sans périmètre laisse chacun imaginer autre chose. Distingue quatre questions : qualité/catégorie, authenticité/pureté, contaminants et stabilité.

La liste COI relie chaque famille de paramètres à des méthodes précises : acidité, peroxydes, UV, stérols, composition en acides gras, esters éthyliques, entre autres [S5]. Une acidité basse ne démontre ni l'absence d'adultération ni l'absence de contaminants. Une anomalie de stérols ou d'acides gras demande une interprétation spécialisée, avec la méthode, les règles applicables et le contexte variétal ; elle ne se résout pas par une moyenne avec l'acidité.

Sur le rapport, vérifie que l'échantillon analysé est celui du lot, que les unités sont cohérentes et que les méthodes et leur portée figurent. Demande le statut de la compétence du laboratoire pour **ces essais**, pas seulement un logo. Une valeur « non détectée » n'est pas zéro : la limite de détection ou de quantification et la liste des substances recherchées comptent.

## 6. Référentiel daté et trois dossiers fictifs

**Périmètre du tableau :** sélection des critères de qualité « huile d'olive vierge extra », annexe I, tableau A du règlement UE 2022/2104, consolidation du **24 octobre 2026**, vérifiée le **6 décembre 2026** [S6]. Les critères de pureté du tableau B, les contaminants, l'étiquetage et les autres obligations ne sont pas reproduits. Ce tableau ne constitue donc ni un référentiel tunisien complet ni une autorisation de commercialiser.

| Paramètre | Critère UE retenu pour l'exercice | V01 | V02 | V03 |
|---|---:|---:|---:|---:|
| Acidité, g d'acide oléique/100 g | ≤ 0,80 | 0,28 | 0,42 | 0,78 |
| Peroxydes, meq O₂/kg | ≤ 20,0 | 7,2 | 12 | 18 |
| K232 | ≤ 2,50 | 1,65 | 2,05 | 2,46 |
| K268 ou K270, selon méthode | ≤ 0,22 | 0,13 | 0,18 | 0,21 |
| ΔK | ≤ 0,01 | 0,003 | 0,005 | 0,009 |
| Esters éthyliques, mg/kg | ≤ 35 | 12 | 18 | 34 |
| Médiane du défaut Md | = 0,0 | 0 | 1,2 | 0 |
| Médiane du fruité Mf | > 0,0 | 4,0 | 3,5 | 2,1 |

**V01 :** les valeurs présentées sont compatibles avec les critères sélectionnés. La conclusion ne s'étend pas aux analyses absentes. Le rapport final doit identifier les résultats disponibles, les contrôles complémentaires nécessaires et la personne habilitée à libérer le lot.

**V02 :** les résultats chimiques sélectionnés passent, mais Md = 1,2 ne satisfait pas le critère extra-vierge. Un bon chiffre d'acidité ne corrige pas ce défaut. Pour proposer une autre catégorie, il faut son ensemble de critères et les procédures applicables ; ce dossier ne les établit pas.

**V03 :** les valeurs centrales sont proches de plusieurs limites. Pour l'acidité, le CSV fournit 0,78 ± 0,06 avec une incertitude élargie fictive à k = 2, soit [0,72 ; 0,84]. Cette plage n'est pas une distribution uniforme des valeurs possibles. Le sens de k et la couverture dépendent du modèle d'incertitude [S7]. On n'ajoute ni ne retranche arbitrairement l'incertitude pour obtenir la réponse souhaitée.

Une **règle de décision** définit comment traiter l'incertitude dans la déclaration de conformité ; elle doit correspondre au cadre applicable et être documentée [S8]. Les contrôles officiels UE et les méthodes sont organisés par 2022/2105, consolidation du 11 novembre 2024 [S9]. Un acheteur peut aussi fixer une marge contractuelle plus exigeante, clairement séparée du classement légal. Pour V03, on demande la règle applicable et une revue compétente ; on ne fabrique pas une conformité à partir de la seule borne basse.

## 7. Construire un entraînement sensoriel mesurable

Le jury est un instrument collectif dont les dégustateurs, les conditions et le fonctionnement doivent être maîtrisés. La méthode COI ne remplace pas ses médianes par la moyenne d'avis de consommateurs [S10]. Un atelier personnel développe des compétences, mais ne délivre pas un résultat officiel de jury.

Avec un formateur compétent, constitue une bibliothèque d'échantillons de référence identifiés et conservés selon leur usage. Le premier cycle travaille la reconnaissance ; le suivant, l'intensité ; puis viennent des répétitions cachées et des échantillons nouveaux. Utilise des codes aléatoires, des fiches individuelles et une discussion après remise des notes. Le guide de qualification et celui de contrôle interne organisent ces dimensions [S11–S12].

Exemple pédagogique : sur quatre répétitions cachées d'un même attribut, les écarts absolus entre deux notes d'une personne sont 0,2 ; 0,5 ; 1,4 ; 0,3. Leur moyenne vaut **0,6 unité**. Cela sert à repérer une répétition à reprendre ; ce n'est pas un seuil COI de qualification. Compare aussi la reconnaissance du défaut et la stabilité entre séances. Un dégustateur peut être répétable et néanmoins identifier systématiquement le mauvais attribut.

Le dossier de progression conserve les références, les conditions, les codes, les réponses avant discussion et les décisions du formateur. Évite de modifier rétrospectivement une note pour ressembler au groupe : tu effacerais l'information nécessaire pour progresser.

## 8. Suivre le stockage jusqu'à la destination

Le stockage maîtrise l'exposition à l'oxygène, à la lumière, à la chaleur et aux résidus ; les transferts et le conditionnement appartiennent au même système [S13]. Une filtration se décide avec son procédé et ses contrôles : elle ne transforme pas une huile déjà défectueuse en huile extra-vierge.

Le fichier [A09-stockage.csv](../../donnees/A09-stockage.csv) compare un lot fictif à 20 °C et sous contrainte à 30 °C. À six mois, la référence présente peroxydes 14, K270 0,18 et Md 0 ; la condition contrainte atteint 24, 0,29 et 1,8. Dès trois mois, son Md de 0,5 signale déjà un problème pour l'extra-vierge, alors que les deux indicateurs chimiques ne dépassent pas encore les limites présentées.

On ne déduit pas de ces six lignes une durée de conservation de toutes les huiles. Pour établir une durée annoncée, définis lots représentatifs, emballages, conditions réalistes, fréquence, répétitions, critères et suivi jusqu'au terme. Les conditions accélérées nécessitent un modèle validé avant extrapolation. Conserve des témoins, examine les tendances et révise la décision après incident de transport. Les résultats d'un seul lot restent des résultats d'un seul lot.

## 9. Exercices corrigés

### Exercice 1 — Une unité trompeuse

Un autre grignon contient 55 % d'eau et 7 % d'huile sur matière sèche. On en mesure 2 000 kg. Combien d'huile transporte-t-il ?

<details><summary>Corrigé argumenté</summary>

La matière sèche vaut 2 000 × 0,45 = 900 kg. L'huile vaut 900 × 0,07 = **63 kg**, soit 3,15 % sur matière fraîche. Multiplier directement 2 000 par 7 % donnerait 140 kg et surestimerait la sortie. Il faut conserver la base analytique dans le fichier, pas seulement le nombre.

</details>

### Exercice 2 — Choisir un réglage

Dans le plan factoriel, calcule le gain D − A et explique pourquoi huit passages ne suffisent pas à recommander D à toutes les huileries.

<details><summary>Corrigé argumenté</summary>

194,5 − 185 = **9,5 kg/t**, soit 9,5 / 185 = **5,14 %** d'huile extraite en plus relativement à A. Cela ne représente pas 9,5 points de rendement : le rendement passe de 18,5 % à 19,45 %, soit **0,95 point**. Il manque la qualité et les coûts, et l'essai ne représente que deux blocs d'une situation synthétique. Il faut confirmer sur plusieurs lots et dans la plage constructeur.

</details>

### Exercice 3 — Répondre à un acheteur

L'acheteur dit : « V02 a une acidité de 0,42 ; écrivez extra-vierge. Pour V03, retenez la borne basse. » Rédige une réponse technique courte.

<details><summary>Corrigé argumenté</summary>

« L'acidité ne suffit pas au classement. Le résultat sensoriel présenté pour V02 ne satisfait pas le critère extra-vierge. V03 doit être évalué selon la règle de décision applicable, avec ses incertitudes ; choisir une borne favorable n'est pas une méthode. Nous transmettons les rapports identifiés et faisons vérifier les autres critères avant la conclusion de conformité. » Cette réponse relie une objection précise à une preuve, sans accuser l'acheteur.

</details>

### Exercice 4 — Une date injustifiée

Un conditionneur propose vingt-quatre mois parce que la référence est encore satisfaisante à six mois. Quelle preuve manque ?

<details><summary>Corrigé argumenté</summary>

Le suivi ne couvre ni vingt-quatre mois ni un modèle d'extrapolation validé. Il manque la variabilité des lots, les emballages commerciaux, les conditions de distribution et l'ensemble des critères jusqu'au terme. On prépare un protocole de stabilité ; on ne multiplie pas simplement six mois par quatre.

</details>

## 10. Travail pratique et critères de réussite

Sur un moulin partenaire, observe un lot avec autorisation et sans intervenir sur une machine. Dessine les flux, identifie les bases humide/sèche, reproduis un bilan et prépare une fiche d'essai que l'opérateur peut examiner. Puis interprète un rapport anonymisé avec un laboratoire ou responsable qualité et une séance sensorielle avec formateur.

Le dossier réussit si les masses se réconcilient avec leurs incertitudes, si aucun réglage n'est proposé hors plage autorisée, si les paramètres absents sont visibles et si la conclusion ne dépasse pas le périmètre analysé. Les erreurs à éliminer sont la confusion kg/L, humide/sec, rendement/récupération, qualité/authenticité et mesure centrale/conformité.

## Sources primaires et portée

Consultées le 6 décembre 2026. Les recherches appuient les mécanismes et la démarche, pas les valeurs synthétiques.

- **[S1]** Étude expérimentale de coalescence et extractibilité : [Journal of Food Engineering, 2017](https://www.sciencedirect.com/science/article/pii/S0260877416303612).
- **[S2]** Bianchi et al., essais industriels de décanteur : [Journal of Agricultural Engineering, 2013](https://www.agroengineering.org/jae/article/view/jae.2013.s2.e56).
- **[S3]** COI, guide qualité des moulins, 2006 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2019/11/T33-Doc.-2-4-2006-Fr.pdf).
- **[S4]** COI, caractérisation des olives à huile, 2011 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2019/11/COI-OH-Doc.-1-2011-Fr.pdf).
- **[S5]** COI, méthodes, versions et guides : [Répertoire officiel](https://www.internationaloliveoil.org/what-we-do/chemistry-standardisation-unit/standards-and-methods/).
- **[S6]** UE, 2022/2104, consolidation du 24/10/2026 : [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A02022R2104-20261024), à rapprocher des actes authentiques indiqués dans le texte.
- **[S7]** NIST, incertitude élargie et couverture : [Documentation](https://physics.nist.gov/cuu/Uncertainty/coverage.html).
- **[S8]** ILAC G8:09/2019, règles de décision : [Répertoire officiel](https://ilac.org/publications-and-resources/ilac-guidance-series/).
- **[S9]** UE, 2022/2105, consolidation du 11/11/2024 : [EUR-Lex](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX%3A02022R2105-20241111).
- **[S10]** COI, méthode sensorielle Doc. 15, rév. 11/2024 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2024/07/COI-T20-Doc.-15-REV-11-2024-FR-1.pdf).
- **[S11]** COI, qualification des dégustateurs, rév. 9/2024 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2024/12/COI-T.20-Doc-14-REV-9-FR.pdf).
- **[S12]** COI, contrôle qualité interne, rév. 3/2026 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2026/07/COI-T.20-Doc.17-REV-3_INTERNAL-QUALITY-CONTROL-GUIDELINES-_FR.pdf).
- **[S13]** COI, bonnes pratiques de stockage, 2018 : [PDF](https://www.internationaloliveoil.org/wp-content/uploads/2019/11/COI-BPS-Doc.-No-1-2018-Eng.pdf).

## Niveau atteint et validation encore nécessaire

Tu peux préparer et discuter un bilan, un essai de ligne et une lecture critique de dossier qualité. L'autonomie de conduite exige encore une pratique encadrée sur la machine concernée ; la déclaration de conformité exige le dossier applicable et les compétences habilitées ; l'analyse sensorielle professionnelle exige une formation et un contrôle de performance au sein d'un jury. La maîtrise se démontre sur plusieurs lots et situations, avec des décisions vérifiables.
