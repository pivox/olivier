# Contrôles de l’édition 2 / مراجعة النسخة الثانية

[Accueil](README.md) · [État de couverture](programme/ETAT_COUVERTURE.md) · [Contribuer](CONTRIBUTING.md)

**Date : 6 décembre 2026.** Ce rapport décrit une vérification éditoriale, documentaire et informatique. Il ne constitue pas une expertise externe, une homologation, une validation d’installation ou une validation de sécurité alimentaire d’un procédé réel.

**التاريخ: 6 ديسمبر 2026.** التقرير يصف مراجعة المحتوى والمراجع والحسابات والملفات. موش مصادقة خارجية، ولا ترخيص، ولا قبول شبكة حقيقية، ولا إثبات سلامة عملية غذائية على أرض الواقع.

## Périmètre livré / المحتوى الموجود

- 30 modules de fondation dans chaque langue, accompagnés d’une introduction au parcours.
- 12 dossiers appliqués A01–A12 et 6 dossiers encyclopédiques E01–E06, en français et en tounsi.
- 33 CSV pédagogiques, avec une notice bilingue par dossier A01–A12.
- 4 calculateurs Python, 4 schémas SVG originaux, un référentiel JSON et un suivi des compétences.
- 24 domaines et 192 compétences : 125 reliées à un dossier appliqué, 49 à une introduction, 18 à un repère de spécialisation.

Les statuts portent sur le support disponible dans le périmètre défini. Ils n’attestent pas que le lecteur maîtrise la compétence, et ne mesurent pas une fraction de toute la connaissance mondiale.

الحالات تقيّم المحتوى الموجود في المجال المحدّد، موش مستوى القارئ وموش نسبة من معرفة العالم. الدروس الأساسية والتعمّق والموسوعة موجودين في الزوز لغات، والبيانات الكلّ للتعلّم.

## Contrôles de structure / تثبّت من البنية

La commande suivante effectue des contrôles en lecture seule :

```bash
python scripts/verifier_depot.py
```

Elle vérifie l’existence des cibles locales des liens Markdown, la syntaxe des JSON/Python/SVG, la régularité des colonnes CSV, les paires de cours FR/TN, les identifiants du référentiel et leur correspondance avec le suivi. Elle vérifie aussi l’équilibre des blocs de code et des corrigés repliables. Les fragments d’ancres et l’accessibilité des sites externes ne sont pas contrôlés par ce script.

La génération de la carte a été vérifiée sur une copie : elle reproduit la carte actuelle et conserve les champs personnels renseignés pour les identifiants présents. Aucun champ personnel du suivi publié n’a été rempli par cette vérification.

الأمر يتثبّت من الملفات والروابط المحلية والبنية والأعمدة وأرقام المهارات وتطابقها مع المتابعة. ما يثبتش صحة العلم ولا يخدم الإنترنت. توليد الخريطة تجرّب على نسخة: النتيجة نفسها والخانات الشخصية المحفوظة بقات كما هي.

## Calculs et comportements contrôlés / الحسابات اللي تراجعت

| Cas | Point de contrôle | Résultat du jeu synthétique |
|---|---|---|
| A02 | Surface nette du plan | 105,6 ha, distincts des 120 ha bruts |
| A05 | Bilan hydrique sur 14 jours | Irrigation nette 16 mm ; drainage 8,685 mm ; déficit final 17,615 mm |
| A05 | Export CSV | Valeurs conformes aux calculs, à l’arrondi de six décimales |
| A05 | Hydraulique | HMT 60,266982 m ; puissance électrique 6,781007 kW |
| A06 | Stock et budget conditionnel N | Stock 44,28 kg N/ha ; apport calculé 30,076923 kg N/ha |
| A08 | Comparaison des dates | D2 : 1 318,761658 kg huile/ha ; D3 : 1 200,177389 kg/ha |
| A09 | Bilan total et huile | Entrées/sorties 5 300 kg ; huile inexpliquée 11,24 kg |
| A10 | Bilan des coproduits | Matière sèche 22,4 t ; C/N 42,7937 ; résultat du scénario 510 DT |
| A11 | Rentabilité et trésorerie | VAN à 8 % : 234 100,74 DT ; TRI : 14,985298 % ; apports cumulés minimaux 208 500 DT |
| A11 | Sensibilité prix/volume | À 16 DT/kg et coefficient de volume 0,75 : VAN −63 966,13 DT |
| A12 | Différence de rendement | 140 kg/ha ; IC95 % [−28,18 ; 308,18] |
| E03 | Stock de carbone et variation | 26,88 t C/ha initiales ; variation 3,36 t C/ha, soit 12,32 t CO₂/ha sur cinq ans |
| E05 | Énergie de pompage | À 20 m³/h, HMT 55 m et rendement 0,60 : environ 4 996 W et 0,2498 kWh/m³ |

Les valeurs ci-dessus se rapportent aux hypothèses des dossiers, souvent indépendantes les unes des autres. Un résultat correctement calculé ne prouve pas qu’une hypothèse représente la parcelle réelle.

الأرقام هاذي صحيحة داخل فرضيات كل ملف، والحالات في برشة مواضع مستقلّة. صحة الحساب ما تثبتش وحدها إنّ الفرضية تمثّل الأرض الحقيقية.

Les quatre scripts ont été exécutés avec leurs données de référence et leur option `--help`. Les auto-contrôles d’`investissement.py` et d’`essai.py` réussissent. Des entrées incompatibles ont été vérifiées sur l’irrigation et la nutrition : réserve incohérente, série vide, valeur non finie, débit moyen nul, diamètre nul, profil vide ou récupération nulle sont refusés. L’analyse A12 sans corrections documentées est refusée sur les données brutes incomplètes.

Un défaut d’affichage de l’aide d’`investissement.py` a été corrigé : le caractère `%` du texte d’aide est échappé pour `argparse`. Les paramètres numériques et les résultats du modèle n’ont pas changé.

La relecture a aussi corrigé l’exercice 2 d’A06 dans les deux langues : conserver les bois de taille au sol ne rend pas immédiatement leur azote disponible. Le corrigé distingue maintenant la demande annuelle d’absorption et le bilan externe des exportations ; il ne déduit pas de crédit d’azote sans estimation de la contribution nette des résidus.

البرامج الأربعة تخدمت بالداتا وأمر المساعدة. المدخلات الغالطة المذكورة تترفض، والبرنامج ما يحوّلش معطيات التجربة الناقصة لصفر. غلطة صغيرة في عرض المساعدة تصلّحت وتراجعت.

وزادة تصلّح تمرين A06: كي نخليو خشب التقليم في الأرض ما نعتبروش آزوتو متاح فوراً. الطلب السنوي والمواد الخارجة من الضيعة ميزانين مختلفين، ومساهمة البقايا في الآزوت المتاح يلزم تتقدّر وحدها.

## Relecture des deux langues et des sources / اللغتين والمراجع

Les cas, hypothèses, nombres, exercices et conclusions des nouvelles paires ont été relus. Les URL de leurs listes de sources sont identiques entre français et tounsi après normalisation de la ponctuation. Des relectures croisées ont porté sur A05/A06, A09/A10 et E03/E05/E06, en ciblant les unités, bilans, dénominateurs et conclusions autorisées par les données. Cela reste une relecture interne, sans validation professionnelle indépendante.

Les quatre SVG ont été rendus en images et examinés visuellement. Le chevauchement d’une étiquette du plan A02 a été corrigé. Les dessins sont des schémas pédagogiques originaux, pas des photographies de symptômes ni des plans d’exécution.

المراجعة شملت الفرضيات والأرقام والتمارين والاستنتاجات في الزوز لغات، والمراجع نفسها. الرسوم الأربعة تفرّجنا في إخراجها وتصلّح تداخل صغير في تسمية. تبقى مراجعة داخلية ورسوم تعليمية، موش خبرة خارجية ولا مخططات تنفيذ.

## Limites documentées / الحدود المعلنة

Le registre officiel tunisien des homologations mentionné en A07 a été identifié dans l’index de recherche, sans ouverture complète confirmée. Aucune autorisation de produit n’en est déduite. Pour certaines publications, seule la notice ou le résumé était accessible ; le texte du dossier le précise. L’accès à EUR-Lex a été intermittent, et les versions utilisées sont datées dans les références. Une future décision réglementaire doit reprendre le texte applicable à sa propre date.

Cette édition n’a pas réalisé les analyses d’une parcelle, le suivi d’une campagne agricole réelle, l’étalonnage d’une installation, l’entraînement professionnel d’un jury, la validation d’une fermentation ni la certification d’un produit. Le [portfolio](outils/PORTFOLIO_EXPERT.md) décrit les preuves à constituer ; [l’état de couverture](programme/ETAT_COUVERTURE.md) identifie les approfondissements encore nécessaires.

قائمة المبيدات الرسمية ما تفتحتش كاملة، لذلك ما قلناش منتوج معيّن مرخّص. بعض الأبحاث المتاح منها كان ملخّص، وهذا مكتوب. القوانين تتراجع من جديد وقت القرار. النسخة ما حلّلتش تربة المستخدم ولا ماؤه، وما تابعتش حملة حقيقية ولا صادقت على معصرة ولا تخمير ولا جودة منتوج. ملف الإنجازات يبيّن الأدلة اللي يلزم تتكوّن.
