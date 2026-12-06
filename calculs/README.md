# Calculs reproductibles / حسابات تنجم تعاودها

[Accueil](../README.md) · [Données](../donnees/README.md) · [Dossiers appliqués](../approfondissements/README.md)

Quatre scripts Python reproduisent les cas synthétiques A05, A06, A11 et A12. Ils utilisent uniquement la bibliothèque standard. Exécuter les commandes depuis la racine du dépôt avec Python 3 ; cette édition a été exécutée sous Python 3.12. Les noms de paramètres et les résultats numériques sont identiques pour les deux langues.

أربعة برامج Python يعاودوا الحالات الافتراضية متاع A05 وA06 وA11 وA12، بلا مكتبات خارجية. نفّذ الأوامر من أصل المستودع بـPython 3؛ النسخة هاذي تجرّبت بـPython 3.12. نفس البرامج تخدم الدروس بالفرنسية وبالتونسي.

## 1. Eau et hydraulique / الماء والهيدروليك

```bash
python calculs/irrigation.py
python calculs/irrigation.py --help
python calculs/irrigation.py --sortie bilan-personnel.csv
```

Le [dossier A05](../approfondissements/fr/A05-irrigation-bilan-hydraulique.md) et sa [version tounsi](../approfondissements/tn/A05-irrigation-bilan-hydraulique.md) expliquent le réservoir journalier, la réserve, les pertes de charge et l’uniformité des goutteurs. `--meteo` accepte un CSV conforme à la [notice](../donnees/A05-LIRE.md). Les autres hypothèses restent celles du code et du cours ; ce n’est pas un simulateur universel.

Repères du cas fourni : irrigation nette totale **16 mm**, irrigation brute **17,777778 mm**, drainage **8,685 mm**, déficit final **17,615 mm**, hauteur manométrique totale **60,266982 m**. La somme des entrées moins les sorties augmente le stock de **7,385 mm**.

الحالة تعطي السقي الصافي والخام والصرف والنقص، ومعاهم حساب الشبكة. النموذج مبسّط؛ كي المعطيات تخرج على شروطو يلزم تبديل النموذج ومراجعتو. البرنامج ما يتحكّمش في مضخّة. `--sortie` يكتب ملف جديد ويرفض يعوّض ملف موجود.

## 2. Nutrition conditionnelle / تغذية بشروط واضحة

```bash
python calculs/nutrition.py
python calculs/nutrition.py --recolte-kg-ha 4000
python calculs/nutrition.py --help
```

Le [dossier A06](../approfondissements/fr/A06-analyses-nutrition-fertilisation.md), sa [version tounsi](../approfondissements/tn/A06-analyses-nutrition-fertilisation.md) et sa [notice](../donnees/A06-LIRE.md) définissent les compartiments et hypothèses. Résultat de référence : stock mesuré fictif de nitrate-N **44,28 kg N/ha**, crédits retenus **22,45 kg N/ha**, apport calculé **30,076923 kg N/ha** sous les hypothèses du cas. Une autre récolte modifie la demande comptable, sans valider le diagnostic agronomique.

البرنامج يعمل حساب مشروط، موش وصفة تسميد. الطلب والمخزون والجزء المتاح والنجاعة حاجات مختلفة. نتيجة P وK ولا مكافئ P₂O₅ وK₂O ما تتحوّلش آلياً لجرعة سماد. يلزم تفسير التحاليل والحالة الحقيقية قبل القرار.

## 3. Investissement et trésorerie / الاستثمار والسيولة

```bash
python calculs/investissement.py
python calculs/investissement.py --detail
python calculs/investissement.py --prix 16 --volume 0.75
python calculs/investissement.py --auto-test
python calculs/investissement.py --help
```

Le [dossier A11](../approfondissements/fr/A11-investissement-commercialisation.md), sa [version tounsi](../approfondissements/tn/A11-investissement-commercialisation.md) et sa [notice](../donnees/A11-NOTICE.md) précisent les quinze années d’exploitation, l’année zéro, la liquidation du besoin en fonds de roulement et le financement. Les flux sont annuels ; inflation et fiscalité sont nulles dans ce modèle pédagogique. Le TRI n’est donné que dans le périmètre numérique et les conditions décrits par le script.

Référence : VAN à 8 % **234 100,74 DT**, TRI **14,985298 %**, besoin d’apports cumulé minimal aux échéances annuelles **208 500 DT**. Le scénario `--prix 16 --volume 0.75` dégrade la VAN ; comparer sa trésorerie autant que son résultat final.

المثال يفصل ربحية المشروع على السيولة وتمويلها. الأرقام افتراضية، والتدفقات السنوية تنجم تخبّي ضغط سيولة داخل العام. الفرضيات الجبائية والمالية الحقيقية تتجمع في دراسة خاصة قبل أي استثمار. مقارنة الآلة داخل البرنامج حالة أخرى مستقلة.

## 4. Expérimentation et données / التجربة والداتا

```bash
python calculs/essai.py
python calculs/essai.py --nettoye
python calculs/essai.py --cout-eau 0.10
python calculs/essai.py --auto-test
python calculs/essai.py --help
```

Le [dossier A12](../approfondissements/fr/A12-experimentation-donnees.md), sa [version tounsi](../approfondissements/tn/A12-experimentation-donnees.md) et sa [notice](../donnees/A12-NOTICE.md) définissent les huit blocs, le journal de corrections, les conversions et le cas distinct de capteur. Le programme conserve les valeurs brutes. `--nettoye` affiche le CSV nettoyé sur la sortie standard sans remplacer les fichiers d’entrée.

Référence : différence moyenne de rendement **140 kg/ha**, IC95 % **[−28,18 ; 308,18]**. Ce résultat ne suffit pas à démontrer un gain de rendement ni une équivalence. La différence de marge dépend des prix et coûts supposés. Les intervalles utilisent des quantiles de Student arrondis et les conditions du plan décrit.

الداتا الخام تبقى محفوظة، وكل تصحيح عندو سبب. الفرق في المردود ما يكفيش هنا باش نثبتو زيادة ولا تكافؤ. `--sans-corrections` **يلزم يفشل** على الداتا الخام: الماء الناقص ما يتعوّضش بصفر. حالة الحساس فيها نقاط calibration منفصلة على نقاط validation.

## Vérifier et modifier / تثبّت قبل ما تبدّل

Les scripts lisent les fichiers relativement à leur propre emplacement ; conserver la structure du dépôt. `--help` décrit les paramètres réellement disponibles. Un paramètre inconnu ou une entrée invalide doit produire une erreur explicite. Avant d’ajouter une option, déterminer quelle hypothèse scientifique change et quel contrôle permet de la vérifier.

البرامج تلقى المعطيات حسب بلاصتها في المستودع، لذلك حافظ على البنية. قبل ما تزيد paramètre، فسّر شنوّة تبدّل في الفرضية وشنوّة التثبّت المناسب. الكود اللي يخدم حسابياً ما يثبتش وحدو صلاحية النموذج للميدان.

Les contrôles réalisés et leurs limites figurent dans [VALIDATION.md](../VALIDATION.md). Les sources scientifiques se trouvent dans chaque dossier ; les calculs et chiffres de démonstration sont des constructions pédagogiques de cette formation.
