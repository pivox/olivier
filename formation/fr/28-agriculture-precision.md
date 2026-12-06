# Module 28 — Agriculture de précision et données utiles

[Sommaire](../README.md) · [بالتونسي](../tn/28-agriculture-precision.md)

## Objectifs et prérequis

Tu vas choisir un outil à partir d'une décision agronomique, évaluer la qualité de ses données et calculer un intérêt économique simple. Les modules 11, 17 et 26 sont nécessaires. Aucun achat n'est requis pour les exercices : une feuille de calcul et des données fictives suffisent. Le but est de savoir quand une mesure supplémentaire améliore réellement une décision.

## 1. Commencer par la décision

« Installer des capteurs » n'est pas encore un objectif. « Détecter un défaut de distribution avant qu'une parcelle reste insuffisamment irriguée » décrit une décision et un bénéfice possible. Pour chaque projet, écris la question, l'action envisagée, le délai utile et le niveau de fiabilité nécessaire.

Les outils peuvent mesurer la météo, le débit, l'humidité du sol ou fournir des images. Ils n'observent pas tous la même chose. Une sonde décrit son environnement immédiat ; une image agrège une surface ; un modèle calcule une estimation à partir d'entrées et d'hypothèses. Confondre mesure et estimation conduit à donner aux chiffres une précision qu'ils n'ont pas.

Le suivi de l'irrigation exige notamment de connaître la distribution réelle de l'eau et les conditions du verger [S1]. Avant d'automatiser, vérifie que le réseau et les informations de base sont corrects. Automatiser une mauvaise donnée peut accélérer une mauvaise décision.

## 2. Définir un minimum de données fiables

Chaque observation doit porter un identifiant de parcelle ou d'appareil, une date, une unité, une méthode et un statut de qualité. Conserve la donnée brute, même si tu calcules ensuite une moyenne. Note les changements de sonde, les étalonnages, les déplacements et les interruptions.

Exemple de structure : `parcelle, date_heure, variable, valeur, unite, appareil, statut`. Le statut peut distinguer validé, suspect, manquant ou estimé. Une absence de mesure n'est pas une valeur zéro. Le choix du fuseau horaire et des périodes d'agrégation doit rester cohérent lorsque l'on compare météo, irrigation et interventions.

La vérification au terrain donne un point de comparaison : débit mesuré, observation du sol ou instrument de référence approprié. Il faut vérifier aussi la position du capteur. Un appareil fonctionnel placé dans une zone atypique peut produire une série précise mais peu représentative de la parcelle.

## 3. Comprendre les images et la télédétection

Une image peut aider à repérer des différences entre zones. Elle ne démontre pas automatiquement leur cause. Une variation peut être associée à la végétation, au sol visible, à l'ombre, à l'humidité ou aux conditions de prise de vue. L'observation au sol sert à départager les hypothèses.

La FAO propose WaPOR pour explorer des données relatives à l'eau et à la productivité, avec des résolutions et fréquences différentes selon les couches et les zones [S2]. Vérifie la couverture de ta parcelle, le pas de temps et la version du produit. Une donnée disponible au niveau régional ne décrit pas nécessairement chaque arbre.

La taille du pixel est essentielle dans une oliveraie espacée : le signal peut combiner arbres, interrangs et sol. Comparer deux dates nécessite aussi des conditions et traitements cohérents. Les versions des produits peuvent être révisées ; la FAO signale par exemple les mises à jour de ses données et méthodes [S3]. Enregistre donc la version utilisée dans ton analyse.

## 4. Évaluer une alerte ou une intelligence artificielle

Un système de détection doit être évalué sur des situations différentes de celles qui ont servi à le construire. Il faut compter les vrais problèmes détectés, les alertes injustifiées et les problèmes manqués. Un pourcentage global de réussite peut cacher un système peu utile lorsque le problème recherché est rare.

**Cas fictif :** sur 100 observations, 10 correspondent à un problème confirmé. Un outil émet 20 alertes, dont 8 correctes. Sa précision parmi les alertes est 8 / 20 = 40 %. Il retrouve 8 / 10 = 80 % des problèmes. Il a aussi manqué 2 problèmes et généré 12 fausses alertes. Le choix dépend du coût de ces erreurs et de la capacité à vérifier les alertes.

Pour une maladie, une image peut aider à orienter une visite ; elle ne remplace pas automatiquement un diagnostic. Pour l'irrigation, définis ce qui doit se passer lorsque le capteur devient muet ou incohérent. Un mode manuel et une procédure de contrôle permettent de continuer à décider sans inventer des mesures.

## 5. Calculer l'intérêt économique

Évalue investissement, abonnement, maintenance, connectivité, remplacement, formation et temps de lecture des données. En face, mesure les gains réellement attribuables à l'outil : économie vérifiée, panne évitée ou amélioration documentée. Une démonstration commerciale dans une autre exploitation ne suffit pas à chiffrer ton gain.

**Exemple fictif :** investissement de 8 500 DT, bénéfices annuels mesurés de 5 000 DT et coûts récurrents de 1 600 DT. Le gain annuel simple est 3 400 DT ; le délai de retour simple est 8 500 / 3 400 = 2,5 ans. Ce calcul ne tient pas compte de l'actualisation, de la fiscalité ni des variations futures. Teste aussi un scénario de gain plus faible.

Enfin, vérifie export des données, sauvegarde, accès des utilisateurs et fonctionnement après fin d'abonnement. Un historique agronomique doit rester exploitable lorsque le fournisseur ou le matériel change.

## Exercices

### Exercice 1 — Une mesure suspecte

Un compteur annonce 4 m³ alors qu'une vérification appropriée indique 3 m³ pour la même opération. Quelle surestimation relative obtient-on par rapport à la référence ?

<details>
<summary>Corrigé</summary>

(4 − 3) / 3 × 100 ≈ 33,3 %. Avant de corriger les historiques, vérifier la référence, les unités, la période et le fonctionnement du compteur. Un seul écart appelle une investigation ; il ne suffit pas à définir toutes les erreurs passées.

</details>

### Exercice 2 — Comprendre les alertes

Reprends le cas de 100 observations. Combien d'alertes doivent être vérifiées sans correspondre à un problème confirmé ? Quelle information manque pour décider d'acheter l'outil ?

<details>
<summary>Corrigé</summary>

12 alertes sont fausses dans ce cas. Il manque le coût de vérification, le coût des problèmes manqués, la représentativité de l'évaluation, les délais et les coûts complets de l'outil. Un taux de détection seul ne suffit pas.

</details>

### Exercice 3 — Rentabilité d'un essai

Investissement fictif : 6 000 DT. Gain annuel brut : 2 400 DT. Coûts annuels : 900 DT. Calcule gain net simple et délai de retour simple.

<details>
<summary>Corrigé</summary>

Gain simple : 1 500 DT/an. Délai : 6 000 / 1 500 = 4 ans. Il faut encore étudier durée de vie, incertitude sur le gain, actualisation et financement. Ce délai n'est pas une garantie de remboursement.

</details>

## Activité et validation

Choisis une décision de terrain et rédige une fiche d'essai : données nécessaires, méthode de vérification, action, coût et critère de succès. Le module est validé si tu sais distinguer mesure, estimation et décision, et si tu peux expliquer ce que le système fera en présence d'une donnée manquante.

**Erreurs fréquentes :** acheter avant de définir le problème ; interpréter un indice comme un diagnostic ; remplacer les données absentes par zéro ; oublier les versions ; chiffrer une économie sans témoin ni historique comparable.

## Sources

- [S1 — UC ANR, gestion de l'eau et stratégies de sécheresse en oléiculture](https://ucanr.edu/sites/default/files/2021-06/352386.pdf).
- [S2 — FAO, données et résolutions WaPOR](https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en).
- [S3 — FAO, accès aux données WaPOR et révisions](https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en).

<!-- navigation -->

---

[Précédent](27-commercialisation.md) · [Sommaire](../README.md) · [Suivant](29-experimentation.md)
