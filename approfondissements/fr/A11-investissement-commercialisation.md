# A11 — Investissement, trésorerie, choix des machines et offre commerciale

[Accueil](../../README.md) · [بالتونسي](../tn/A11-investissement-commercialisation.md) · [Hypothèses et CSV](../../donnees/A11-NOTICE.md) · [Calculateur Python](../../calculs/investissement.py)

## Objectif et périmètre

Après les modules 26 et 27, ce dossier apprend à construire une décision chiffrée : distinguer projet et financement, calculer une VAN et un TRI, repérer un manque de trésorerie, comparer achat/location/prestation et chiffrer une offre export. Prévois un tableur ou Python 3, puis la confrontation à de vrais devis avec un conseiller compétent.

**Tous les chiffres sont synthétiques**, y compris prix, rendements, taux et change. Le verger fictif de 10 ha n'est pas une estimation du projet de 120 ha. Inflation et fiscalité sont fixées à zéro pour isoler les mécanismes ; ce choix pédagogique ne signifie pas qu'elles disparaissent dans une étude réelle. Aucune subvention n'est incluse. Le droit, les certifications et l'étiquetage doivent être traités avec le dossier réglementaire approprié.

## 1. Définir la décision et son alternative

La question n'est pas « l'olivier rapporte-t-il ? », mais « quelle différence entre investir ici et conserver une alternative définie ? ». Pour une modernisation, compare **avec** et **sans** modernisation : revenus supplémentaires, coûts évités, nouvelles charges et actifs remplacés. Pour une création, inclue l'accès à la terre, le travail et le capital déjà mobilisés. Un équipement disponible gratuitement en apparence peut avoir un autre usage rémunérateur.

Sépare trois lectures. Le résultat comptable répartit notamment le coût des actifs par amortissement. Le flux de projet place les investissements aux dates de paiement et sert à l'évaluation avant financement. La trésorerie après financement ajoute les emprunts, remboursements et intérêts. La FAO distingue ces lectures et demande d'interpréter les indicateurs avec les conditions techniques et commerciales [S1].

Le remboursement du capital d'un prêt consomme de la trésorerie sans constituer une charge d'exploitation. L'amortissement est une charge calculée, pas un deuxième achat de machine. Dans les flux avant fiscalité utilisés ici, on ne déduit donc pas à la fois investissement et amortissement. Dans un modèle après impôt, l'effet fiscal des amortissements demande un traitement distinct et conforme au cadre applicable.

## 2. Construire le modèle annuel

Le [CSV](../../donnees/A11-flux.csv) contient les années 0 à 15. L'année 0 correspond à l'investissement immédiat ; les flux suivants sont placés en fin d'année. La terre est louée. Le produit vendu est l'huile ; les volumes d'olives du CSV sont transformés avec une hypothèse constante de 0,20 kg d'huile par kilogramme d'olives. Cette hypothèse se remplacera par des données représentatives.

Le prix est 20 DT/kg d'huile ; le coût variable est 1,20 DT/kg d'olives. Les charges fixes payées sont 20 000 DT/an : 4 000 de loyer, 10 000 de travail et 6 000 d'autres charges. L'investissement initial est 240 000 DT, avec renouvellement de 20 000 en année 8. Les volumes montent progressivement puis varient ; cette série n'est pas une courbe agronomique prédictive.

Le **besoin en fonds de roulement**, ou BFR, représente ici les ressources immobilisées dans le cycle d'exploitation : stocks et créances, diminués des dettes fournisseurs. Le modèle suppose un BFR de clôture égal au maximum de 10 000 DT et de 10 % du chiffre d'affaires. Il s'agit d'une approximation explicite, à remplacer par des délais et stocks réels. Le besoin en trésorerie saisonnière ne se confond pas avec ce solde de fin d'année [S2].

Les équations à reproduire sont :

$$CA_t = Q_{olives,t}\times r_{huile}\times P_{huile}$$

$$F_t = CA_t-CV_t-CF_t-I_t-(BFR_t-BFR_{t-1})+Cession_t$$

Avec BFR avant l'année 0 égal à zéro, le premier flux vaut −240 000 −10 000 = **−250 000 DT**. Une augmentation de BFR utilise de l'argent ; une diminution en libère. En année 6, 35 000 kg d'olives donnent 140 000 DT de ventes ; les variables valent 42 000, les fixes 20 000 et l'augmentation du BFR 4 000. Le flux projet est donc **74 000 DT**.

## 3. Lire les quinze années et la valeur finale

| Année | Olives, kg | CA, DT | BFR final, DT | Investissement, DT | Flux projet, DT |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 10 000 | 240 000 | −250 000 |
| 1 | 0 | 0 | 10 000 | 0 | −20 000 |
| 2 | 0 | 0 | 10 000 | 0 | −20 000 |
| 3 | 5 000 | 20 000 | 10 000 | 0 | −6 000 |
| 4 | 15 000 | 60 000 | 10 000 | 0 | 22 000 |
| 5 | 25 000 | 100 000 | 10 000 | 0 | 50 000 |
| 6 | 35 000 | 140 000 | 14 000 | 0 | 74 000 |
| 7 | 40 000 | 160 000 | 16 000 | 0 | 90 000 |
| 8 | 45 000 | 180 000 | 18 000 | 20 000 | 84 000 |
| 9 | 35 000 | 140 000 | 14 000 | 0 | 82 000 |
| 10 | 50 000 | 200 000 | 20 000 | 0 | 114 000 |
| 11 | 40 000 | 160 000 | 16 000 | 0 | 96 000 |
| 12 | 55 000 | 220 000 | 22 000 | 0 | 128 000 |
| 13 | 45 000 | 180 000 | 18 000 | 0 | 110 000 |
| 14 | 55 000 | 220 000 | 22 000 | 0 | 130 000 |
| 15 | 45 000 | 180 000 | 0 | 0 | 188 000 |

L'année 15 comprend 60 000 DT de cession et 22 000 DT de restitution du BFR. Dans ce cas précis, on suppose une clôture avec cession **encaissée**. Une valeur patrimoniale estimée sans vente ne peut pas payer une échéance bancaire. Si l'activité continue, ne libère pas artificiellement son BFR pour embellir la trésorerie. L'horizon de calcul ne prétend pas fixer la durée de vie biologique du verger.

Une valeur finale trop optimiste peut masquer une mauvaise exploitation. Vérifie sa justification, sa sensibilité, le coût de remise en état et l'absence de double comptage avec des revenus déjà inscrits après l'horizon.

## 4. Calculer et interpréter la VAN

La **valeur actuelle nette**, VAN, ramène les flux futurs à la date initiale selon un taux (r) :

$$VAN(r)=\sum_{t=0}^{15}\frac{F_t}{(1+r)^t}$$

Par exemple, 10 800 DT reçus dans un an valent 10 000 DT aujourd'hui à 8 %. Dans notre cas, l'actualisation du flux de l'année 6 donne 74 000 / 1,08⁶, environ **46 632 DT**. Le calcul complet à 8 % donne **234 100,74 DT**.

Cela signifie que, **si les hypothèses se réalisent**, la série dépasse l'exigence représentée par ce taux. Ce n'est ni un solde bancaire disponible, ni un bénéfice annuel, ni une probabilité de réussite. Le choix du taux doit être justifié et cohérent avec monnaie, inflation et risque ; ici 8 % est seulement une hypothèse pédagogique. La même série donne 477 559,29 DT à 4 % et 79 293,08 DT à 12 %.

Le taux de financement n'est pas automatiquement le taux d'actualisation de tout le projet. Si l'on évalue les flux avant dette, on n'y ajoute pas les tirages d'emprunt comme une richesse créée. Si l'on évalue la rémunération des fonds propres, il faut une autre série de flux et un taux adapté.

## 5. Calculer le TRI sans le transformer en promesse

Le **taux de rentabilité interne**, TRI, est une valeur de (r) pour laquelle la VAN est nulle. Le calculateur cherche cette racine par dichotomie : il encadre un changement de signe puis réduit l'intervalle. La série du cas donne **14,9853 %**.

Un TRI supérieur au taux de comparaison rend le projet favorable selon cette série conventionnelle. Il ne garantit pas une distribution annuelle de 14,9853 %. Le TRI peut mal classer des projets de tailles ou de calendriers différents. Pour des alternatives exclusives, examine la VAN des différences de flux et les contraintes de capital.

Une série avec plusieurs changements de signe peut avoir plusieurs TRI ou aucun. Exemple de contrôle : −100, +230, −132 possède deux racines, 10 % et 20 %. Notre script refuse d'afficher un TRI unique pour ce type de série. Afficher `null` est plus exact qu'une racine choisie au hasard par un algorithme. La méthode et la portée doivent rester visibles [S1].

## 6. Tester la capacité de financement

L'emprunt fictif est de 150 000 DT à l'année 0, avec intérêt de 6 % sur le capital restant dû au début de chaque année. Le principal est remboursé par six versements de 25 000 DT des années 3 à 8. Il n'y a pas de remboursement du principal les deux premières années, mais les intérêts sont payés.

Le flux après dette est (F_t + tirage_t - remboursement_t - intérêts_t). À l'année 0, il faut donc 100 000 DT d'apport. Les années 1 et 2 consomment chacune 29 000 DT. L'année 3 consomme 40 000 : −6 000 de flux projet, −25 000 de principal et −9 000 d'intérêt. L'année 4 apporte 22 000 mais doit payer 25 000 + 7 500 : il manque encore **10 500 DT**.

Le cumul atteint son minimum à l'année 4 : **−208 500 DT**. Aux dates annuelles du modèle, l'apport total minimal serait donc 208 500 DT, dont 108 500 après l'apport initial. Cette somme ne comprend ni réserve d'imprévu ni creux mensuel. Une bonne VAN coexiste ainsi avec un calendrier de prêt mal adapté aux premières récoltes. La FAO souligne l'intérêt d'examiner les flux supplémentaires et la capacité de remboursement [S3].

Avant toute décision réelle, décompose au moins les premières campagnes par mois : intrants, salaires, récolte, moulin, stockage, livraison, encaissement et dettes. Un contrat payé tard peut créer un besoin bien avant la fin de l'année.

## 7. Sensibilité : chercher ce qui fait changer la décision

Le script recalcule les charges proportionnelles au volume et le BFR ; il ne se contente pas de diminuer le chiffre d'affaires final.

| Scénario synthétique | VAN à 8 %, DT | Apports minimaux aux dates annuelles, DT |
|---|---:|---:|
| Base | 234 100,74 | 208 500 |
| Prix 16 au lieu de 20 DT/kg d'huile | 50 523,37 | 225 500 |
| Prix 14 DT/kg d'huile | −41 282,05 | 243 500 |
| Volumes d'olives −25 % | 73 880,87 | 222 500 |
| Volumes −25 % et prix 16 | −63 966,13 | 248 000 |
| Variable 1,50 au lieu de 1,20 DT/kg d'olives | 164 848,91 | 214 500 |

Ces scénarios ne portent aucune probabilité. Une mauvaise récolte peut coïncider avec un mauvais prix ou un surcoût, mais une combinaison n'est pas une prévision. Étudie aussi retard d'entrée en production, indisponibilité d'eau, perte de catégorie d'huile, renouvellement anticipé et débouché retardé. Le résultat utile est une décision conditionnelle : quelles hypothèses doivent être documentées avant engagement, et quelle marge absorbe un écart ?

## 8. Achat, location ou prestation : cas machine distinct

La machine fictive coûte 180 000 DT, vaut 30 000 après huit ans et supporte un coût du capital de 8 %. Son coût annuel équivalent de capital est :

$$A=(P-S)\frac{r}{1-(1+r)^{-n}}+Sr$$

Avec (P=180000), (S=30000), (n=8), on obtient **28 502,21 DT/an**. En ajoutant 4 000 de charges fixes hors capital, le total fixe est **32 502,21**. Cette méthode évite de cumuler à nouveau amortissement et intérêt ; elle correspond à une approche de récupération du capital employée en gestion du machinisme [S4].

Le fonctionnement coûte 110 DT/h, opérateur, carburant et entretien inclus dans ce cas. Une prestation comparable vaut 300 DT/h. Le seuil d'utilisation est 32 502,21 / (300 −110) = **171,06 h/an**. À 100 h, posséder coûte 43 502,21 contre 30 000 en prestation. À 200 h, posséder coûte 54 502,21 contre 60 000. Une location fictive à 220 DT/h plus 70 de carburant/opérateur revient à 290 DT/h ; les postes inclus doivent être vérifiés pour ne pas compter deux fois l'entretien.

Le coût ne garantit pas la faisabilité. Un chantier de 100 ha à 0,5 ha par heure de fonctionnement demande 200 h. Une fenêtre de 20 jours × 8 h avec disponibilité technique de 80 % offre seulement **128 h**, soit **64 ha** à ce débit. Il faut revoir capacité, fenêtre, organisation ou recours complémentaire. Cette capacité en fonctionnement intègre ici les manœuvres, mais pas les indisponibilités déjà comptées séparément.

Enfin, vérifie compatibilité du verger, qualité de récolte, accès aux pièces, compétences et conditions contractuelles. Les heures de prestations chez des voisins ne se comptent comme acquises qu'avec un débouché et un calendrier crédibles.

## 9. Chiffrer une offre de 2 000 bouteilles

Le [cas commercial](../../donnees/A11-offre.csv) porte sur 2 000 bouteilles de 0,5 L, donc **1 000 L**, à 15 DT/bouteille. Le chiffre d'affaires est 30 000 DT. L'huile est valorisée à 14 000 ; emballages 4 800 ; remplissage/contrôles 1 200 ; cartons/palettes 800 ; analyses/documents 700 ; transport intérieur 900 ; prestations export 600 ; transport international/assurance 1 800. Total : **24 800 DT**.

La commission est 4 % de la facture, soit 1 200 DT. La contribution après ces postes vaut **4 000 DT**. Elle ne constitue pas le bénéfice complet de l'entreprise si d'autres charges restent à couvrir. Le prix minimal sur ce périmètre est 24 800 / (2 000 × 0,96) = **12,9167 DT/bouteille**. Diviser seulement par 2 000 oublierait la commission proportionnelle.

Avec 30 % d'acompte, on reçoit 9 000 DT. Si les 24 800 DT sont payés avant le solde et la commission après encaissement, le besoin intermédiaire est **15 800 DT**. Le solde de 21 000, diminué de la commission, couvre ce besoin et laisse 4 000. Une marge commerciale positive ne finance donc pas automatiquement la préparation de la commande.

Pour une facture en euros, utilise un cours hypothétique explicite. À 3,20 DT/EUR, 30 000 DT correspondent à 9 375 EUR. Si l'encaissement se fait à 3,04, les recettes deviennent 28 500 DT. Avec commission de 4 % et les autres coûts maintenus en DT par hypothèse, la contribution descend à **2 560 DT**. Ce sont des simulations de change, pas des cours actuels.

## 10. Monter un dossier commercial et logistique vérifiable

Dans une offre, précise produit et catégorie prouvée, lot, quantité, unité, qualité convenue, emballage, prix/devise, échéances, documents, livraison, réclamations et durée de validité. Pour une livraison fictive Tunisie–France en **CIP, lieu nommé précisément, Incoterms® 2020**, le vendeur paie transport et assurance selon cette règle, alors que le transfert de risque intervient à la remise au premier transporteur : lieu de coût et lieu de risque ne coïncident pas nécessairement [S5]. Le contrat doit traiter séparément paiement et transfert de propriété.

Construis une matrice documentaire, sans présenter chaque document comme obligatoire pour toute expédition :

| Question | Pièce à rapprocher | Qui doit vérifier dans le cas réel ? |
|---|---|---|
| Que vend-on, à quelles conditions ? | Offre acceptée, contrat, facture | Vendeur et acheteur |
| Qu'a-t-on réellement chargé ? | Liste de colisage, lots, poids, scellés | Préparateur et transporteur |
| Quelle qualité et quelle durée restante ? | Rapports, décision de libération, suivi de stockage | Responsable qualité et laboratoire |
| Quelles formalités et quel régime ? | Classement produit, origine, déclarations et justificatifs pertinents | Professionnel douanier et autorités compétentes |
| Qui supporte quel risque ? | Contrat de transport, assurance, Incoterm et lieu | Parties et assureur |
| Quand l'argent devient-il disponible ? | Acompte, échéancier et moyen de paiement | Parties et banque si concernée |

Access2Markets permet une recherche par produit, origine et destination ainsi que l'examen des exigences et règles d'origine [S6]. Pour l'exercice, prépare la requête « huile extra-vierge conditionnée, origine Tunisie, destination France », puis fais confirmer le code précis et les formalités applicables. Archive la date et les textes consultés ; un guide général ne remplace pas la vérification d'une opération. Le présent devis ne chiffre aucun droit ou taxe prétendument actuel.

## 11. Exercices corrigés

### Exercice 1 — Une fausse richesse

Un tableur ajoute le prêt de 150 000 DT aux flux servant à la VAN, mais oublie tous ses remboursements. Pourquoi est-ce faux ?

<details><summary>Corrigé argumenté</summary>

Il confond financement et valeur créée. Pour la VAN du projet avant dette, on exclut tirages et service de dette. Pour les fonds propres, on inclut les deux côtés avec un taux approprié. Ajouter seulement l'emprunt augmente artificiellement la VAN de 150 000 DT à l'instant 0.

</details>

### Exercice 2 — Vérifier l'année 8

Recalcule le flux projet de l'année 8, puis le flux après dette.

<details><summary>Corrigé argumenté</summary>

CA 180 000, variable 54 000, fixe 20 000, investissement 20 000 et hausse de BFR 2 000 donnent **84 000 DT**. La dette d'ouverture est 25 000 ; intérêt 1 500, remboursement 25 000. Le flux après dette est **57 500 DT**. Oublier le renouvellement donnerait une trésorerie fictive.

</details>

### Exercice 3 — Une machine « rentable » mais trop lente

Le groupe prévoit 200 h/an et affirme que l'achat est préférable. Quelle vérification chiffrée manque dans notre cas ?

<details><summary>Corrigé argumenté</summary>

Le modèle de coût favorise l'achat à 200 h, mais la fenêtre offre seulement **128 h**. À 0,5 ha/h, 64 ha peuvent être traités, pas 100. Il faut confronter le calendrier et la capacité avant de retenir les économies promises. Des heures impossibles à réaliser ne peuvent pas amortir la machine.

</details>

### Exercice 4 — Réduire le prix

À 13 DT/bouteille, avec les mêmes 2 000 unités, 24 800 DT de coûts et 4 % de commission, quelle contribution reste-t-il ?

<details><summary>Corrigé argumenté</summary>

Facture 26 000, commission 1 040, contribution **160 DT**. L'offre devient très sensible à un retard, une casse ou une analyse supplémentaire. Le prix est au-dessus du seuil du cas, mais cette marge ne couvre pas forcément les autres charges ni les risques.

</details>

## 12. Mise en pratique et contrôles

Lance `python calculs/investissement.py --detail`, reproduis une année à la main et teste `--prix 16 --volume 0.75`. Le script utilise uniquement la bibliothèque standard, contrôle les entrées et ne modifie pas le CSV. Ses auto-contrôles vérifient notamment l'actualisation, un TRI connu, le refus d'un TRI ambigu et le taux machine nul.

Prépare ensuite un dossier réel avec devis datés, calendrier mensuel, hypothèses agronomiques justifiées et responsabilités de validation. Le travail est réussi si une autre personne retrouve chaque montant, distingue hypothèse et preuve, et comprend les circonstances qui inversent la décision. Les pièges sont les unités kg/L, l'oubli du BFR, le double comptage de l'amortissement, le prix confondu avec la marge et une VAN favorable utilisée pour masquer un défaut de financement.

## Sources primaires et portée

Consultées le 6 décembre 2026 ; les calculs et exemples sont originaux.

- **[S1]** FAO RuralInvest, analyse financière et interprétation : [Chapitre 9](https://www.fao.org/4/a0323e/a0323e09.htm).
- **[S2]** FAO RuralInvest, coûts, valeur résiduelle et trésorerie : [Chapitre 6](https://www.fao.org/4/a0323e/a0323e06.htm).
- **[S3]** FAO, financement des investissements agricoles : [Capacité de remboursement](https://www.fao.org/4/y5565e/y5565e07.htm).
- **[S4]** Iowa State University, coûts de possession et d'utilisation des machines, mise à jour 2026 : [Méthode](https://www.extension.iastate.edu/Agdm/crops/html/a3-29.html). Les prix et règles fiscales américains ne sont pas transposés.
- **[S5]** ICC, organisme auteur des Incoterms® : [Règles et explications officielles](https://iccwbo.org/business-solutions/incoterms-rules/).
- **[S6]** Commission européenne, Access2Markets : [Fonctionnement et recherche](https://trade.ec.europa.eu/access-to-markets/en/content/what-access2markets-0).

## Niveau atteint et validation encore nécessaire

Tu peux bâtir et auditer un modèle explicite, comparer des scénarios, calculer un coût de machine et préparer une offre avec sa trésorerie. Une décision d'investissement réelle exige encore des données de terrain, des devis, un modèle mensuel et une revue financière, comptable, juridique et agronomique adaptée. Les chiffres synthétiques apprennent à raisonner ; ils ne constituent ni un financement accordé ni une rentabilité promise.
