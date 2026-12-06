# A02 — Dossier synthétique de terrain / ملفّ ميدان خيالي

## Français

Toutes les coordonnées, surfaces, horizons, teneurs en eau, pluies et ET0 de ce dossier sont **inventés pour l'apprentissage**. Ils ne représentent aucune parcelle réelle de Mahdia ni une série de l'INM. Le rectangle de 120 ha n'est pas géoréférencé. Les profondeurs exploitables sont des hypothèses du cas, pas des propriétés universelles des racines d'olivier.

- [A02-profils.csv](A02-profils.csv) : profondeurs en mètres ; teneurs volumiques de la **terre fine**, en m³/m³ ; fraction volumique de cailloux considérés sans réserve accessible ; réserve d'horizon en mm. Si un laboratoire donne déjà une teneur ramenée au volume du sol entier, ne pas appliquer à nouveau la correction des cailloux.
- [A02-climat-synthetique.csv](A02-climat-synthetique.csv) : pluie P et évapotranspiration de référence ET0 mensuelles, en mm. Les valeurs d'ET0 sont fournies, pas recalculées depuis des températures.
- [A02-bilan-mensuel.csv](A02-bilan-mensuel.csv) : bilan pédagogique, **pas un calendrier d'irrigation**. `base` part d'une réserve pleine ; `sec` part aussi d'une réserve pleine, avec P × 0,7 et ET0 × 1,1 ; `sec_2` prolonge exactement le stock final de `sec`, sans remise à zéro. Pluie infiltrante = 0,85 P ; ETc = 0,35 ET0. Le coefficient 0,35 est une hypothèse constante du cas, pas un Kc validé pour le site ou pour un jeune verger. Irrigation nette ajoutée si le stock provisoire descend sous 0,4 RU. Drainage = excès du stock provisoire sur RU. Aucun flux n'est soustrait deux fois. L'ordre des événements intra-mensuels n'est pas représenté ; lissage et forme simplifiée limitent la validité opérationnelle.

Toutes les colonnes du bilan sauf scénario, unité et mois sont en mm. Conversion du besoin net en volume brut : mm × ha × 10 / 0,85. Le rendement d'application 0,85 est hypothétique. La réserve d'eau de 5 000 m³ employée dans le cas est une provision budgétaire séparée, pas un terme du bilan de sol. Les résultats utilisent les valeurs non arrondies ; les tableaux affichés arrondissent après calcul.

Cours : [FR](../approfondissements/fr/A02-diagnostic-sol-climat-conception.md) · [TN](../approfondissements/tn/A02-diagnostic-sol-climat-conception.md).

## بالتونسي

الموقع، الإحداثيات، الآفاق، الرطوبة، المطر وET0 **الكلّ خيالي للتعلّم**. ما يمثّلوش أرض حقيقيّة في المهدية وماهمش قياسات معهد الرصد الجوّي. المستطيل 120 هكتار عندو إحداثيات داخليّة فقط. الأعماق اللي افترضنا الجذور تنجم تستغلّها تخصّ الحالة، موش قاعدة للزيتون الكلّ.

ملفّ الآفاق يستعمل المتر للأعماق وm³/m³ لرطوبة التراب الناعم. نسبة الحجارة بالحجم، وافترضناها ما تخزّنش ماء متاح. كان المخبر حسب الرطوبة على حجم التربة الكلّ، ما نعاودوش ننقصوا الحجارة. ملفّ المناخ فيه مطر وET0 بالملّيمتر؛ ET0 معطى وما حسبناهش من الحرارة.

ملفّ الميزان موش برنامج ريّ. `base` يبدأ بمخزون عامر. `sec` يبدأ زادة عامر، بمطر مضروب في 0.7 وET0 في 1.1. `sec_2` يواصل مخزون آخر `sec`، من غير تعبئة وهميّة في جانفي. المطر الداخل = 0.85 P، وETc = 0.35 ET0؛ المعاملات افتراضات وليست توصيات، خصوصا موش معامل متثبّت للغراسة الصغيرة. نزيدوا ريّا صافيا إذا المخزون الوقتي هبط تحت 40% من RU، ونحسبوا صرف الماء اللي يفوت RU. ما ننقصوا حتى تدفّق مرّتين. النموذج الشهري ما يراش ترتيب الأمطار والطلب داخل الشهر، لذلك ما يصلحش وحدو لقيادة الريّ.

الأعمدة المائيّة بالملّيمتر. الحجم الخام بالمتر المكعّب = الملّيمتر × الهكتارات × 10 / 0.85. مردود التوزيع 0.85 افتراضي. الـ5 000 m³ متاع الاحتياط بند ميزانيّة مستقلّ، موش ماء زدناه للتربة في الحساب. الحسابات قبل التقريب، والجداول تعرض أعداد مقرّبة.
