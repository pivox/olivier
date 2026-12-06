# A12 — Dictionnaire et corrections / تفسير الداتا والتصحيحات

## Français

**Jeu entièrement synthétique.** Aucune mesure, parcelle, pesée ou économie d'eau réelle. Le jeu sert à apprendre une méthode ; ses résultats ne recommandent aucun régime d'irrigation. Les pièces évoquées dans le journal sont des éléments fictifs du cas, représentés ci-dessous, pas des justificatifs obtenus sur une exploitation.

`A12-essai-brut.csv` contient 17 lignes pour 16 unités expérimentales : huit blocs, chacun avec une parcelle A (témoin) et une B (pilotage). L'affectation fictive des positions A a été produite avec `random.Random(1209).choice([1, 2])` huit fois : 1, 2, 2, 2, 2, 1, 1, 2. B occupe l'autre position. Les valeurs de rendement sont construites séparément pour l'exercice et ne proviennent pas de ce tirage.

| Colonne | Sens |
|---|---|
| `id` | Identifiant unique de saisie ; un doublon de parcelle peut avoir un autre identifiant |
| `bloc` | Paire de parcelles comparables, unité de la différence analysée |
| `traitement` | A témoin, B pilotage fictif |
| `position` | Position physique 1 ou 2 dans le bloc, sans orientation géographique réelle |
| `surface_ha` | Surface mesurée, 0,1 ha par parcelle |
| `masse_recolte`, `unite_masse` | Récolte de la surface mesurée, en kg ou g explicitement déclarés |
| `eau_m3` | Eau d'irrigation mesurée sur la même surface pendant la campagne fictive |
| `observation` | Note brute, sans pouvoir automatique d'exclusion |

Le journal `A12-corrections.csv` est volontairement explicite :

- La pièce fictive P03A donne **380 kg** ; r05 contient 3 800 par erreur de saisie. On corrige avec cette information, pas parce que la valeur dérange l'analyse.
- La fiche fictive C05B donne **155 m³** ; cette valeur manque dans r10. Il s'agit d'une récupération documentée dans le cas, pas d'une imputation statistique.
- r17 copie les champs techniques de r14 : on conserve r14 et exclut la copie, avec justification.
- r08 est correctement exprimée en **grammes** : 554 000 g deviennent 554 kg. La conversion n'est pas une nouvelle observation.

`A12-capteurs.csv` est un second cas indépendant : quatre points de calibration et deux de validation d'humidité volumique en m³/m³. Une différence de 0,01 m³/m³ représente un point de pourcentage volumique. Ce jeu ne valide aucun modèle de sonde commercial.

```bash
python calculs/essai.py
python calculs/essai.py --nettoye
python calculs/essai.py --cout-eau 0.10
python calculs/essai.py --auto-test
```

Le script ne modifie aucun fichier. Il exige un journal cohérent, ne supprime pas automatiquement une valeur atypique et refuse les paires incomplètes pour son analyse complète. `--sans-corrections` doit échouer sur le jeu brut : l'eau manquante n'est pas transformée en zéro. Les quantiles de Student à 95 % sont arrondis à trois décimales d'après le NIST et limitent le calcul à 2–31 blocs. Le modèle statistique et le plan doivent être vérifiés avant application à des données réelles.

Hypothèses économiques : vente d'olives 1,20 DT/kg, coût marginal de récolte 0,20 DT/kg, coût marginal d'eau 0,50 DT/m³, pilotage additionnel annualisé 80 DT/ha. Tous sont fictifs. L'intervalle de marge est conditionnel à ces valeurs, sans représenter l'incertitude des prix futurs.

## بالتونسي

**الداتا الكلّ افتراضية**: ما فمّاش قياس ولا قطعة ولا وزن ولا اقتصاد ماء حقيقي. النتائج ما توصي حتى ببرنامج ريّ. الوثائق المذكورة في سجلّ التصحيح عناصر خيالية ممثّلة في التفسير هذا، موش أدلة جاية من ضيعة.

الملفّ الخام فيه 17 سطر لـ16 وحدة تجريبية: ثمانية blocs، كلّ واحد فيه A شاهد وB pilotage افتراضي. أماكن A تخرجو بالقرعة البرمجية ببذرة 1209: 1، 2، 2، 2، 2، 1، 1، 2. B في المكان الآخر. أرقام الصابة تبنات وحدها للتعلّم وما خرجتش من القرعة.

`id` رقم السطر؛ `bloc` زوج قطع قابلين للمقارنة؛ `traitement` هو A أو B؛ `position` مكان 1 أو 2 بلا إحداثيات حقيقية؛ `surface_ha` مساحة القياس 0,1 هكتار؛ `masse_recolte` وزن الصابة والوحدة في `unite_masse`؛ `eau_m3` ماء الريّ على نفس المساحة؛ و`observation` ملاحظة ما تعطيش وحدها حقّ حذف نتيجة.

التصحيحات معلنة: ورقة الوزن الخيالية P03A فيها **380 كغ** موش 3 800؛ fiche الخيالية C05B فيها **155 م³** نسترجعوها للخانة الفارغة؛ r17 نسخة تقنية من r14، نحذفو النسخة ونخليو الأصل. r08 مكتوبة صحيح بالغرام: **554 000 غ = 554 كغ**. النتيجة السلبية في bloc 6 تبقى موجودة.

ملفّ الحساسات حالة مستقلة: أربعة نقاط calibration وزوز validation، رطوبة حجمية m³/m³. فرق 0,01 يعني نقطة مئوية حجمية، وما يثبتش جودة أيّ sonde تجارية.

الأوامر اللي فوق تعطي التحليل، CSV منظّف على الشاشة، حساسية لسوم الماء والتثبّتات. البرنامج ما يبدّل حتى ملفّ وما يحذفش قيمة غريبة وحدو. يرفض الزوج الناقص للتحليل الكامل؛ `--sans-corrections` يلزم يفشل خاطر الماء الناقص موش صفر. حساب Student محدود من 2 إلى 31 bloc وبقيم مرجعية مقرّبة من NIST. يلزم مراجعة فرضيات التجربة قبل الداتا الحقيقية.

الحساب الاقتصادي يفترض سوم زيتون 1,20 د/كغ، كلفة جني هامشية 0,20 د/كغ، كلفة ماء هامشية 0,50 د/م³ وكلفة pilotage سنوية إضافية 80 د/هكتار. الكلّ افتراضي؛ مجال ثقة الهامش مشروط بهالأسوام وما يشملش تقلّب السوق.

Lire [le dossier français](../approfondissements/fr/A12-experimentation-donnees.md) ou [الدرس بالتونسي](../approfondissements/tn/A12-experimentation-donnees.md).
