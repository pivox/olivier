# A06 — Bulletins et budget fictifs / تحاليل وميزانية متخيّلة

**FR.** Les trois CSV sont créés pour l’enseignement ; aucun laboratoire ni terrain réel n’a produit ces valeurs. `A06-sol.csv` décrit deux couches sur 1 ha : humidité exclue, teneurs sur terre fine sèche, masses volumiques rapportées au volume de terre fine et fraction de cailloux appliquée séparément. P est Olsen ; ECe est l’extrait de pâte saturée ; le carbone organique suppose une méthode distinguant carbone organique et carbonates. La méthode exacte de K doit être documentée avant toute interprétation réelle. Ces conventions servent au calcul et ne constituent pas un bulletin accrédité.

`A06-eau-feuilles.csv` distingue ions en meq/L, nitrate NO3 en mg/L et nutriments foliaires sur matière sèche. Les feuilles sont supposées adultes, de pousses de l’année non fructifères, prélevées selon le protocole de comparaison annoncé dans le cours. Le compost est fictif ; ses concentrations sont sur matière sèche. L’eau contient 12,4 mg/L de NO3, soit 2,8 mg/L de NO3-N.

`A06-biomasse.csv` contient les fruits sortants, la croissance permanente conservée après taille et les bois exportés. Les deux derniers flux sont disjoints. Concentrations en éléments N, P et K, jamais en oxydes. La masse fraîche multipliée par la fraction sèche donne la masse sèche. Valeurs initiales : 42 kg N, 6 kg P et 51 kg K par hectare. Ce sont des besoins comptables sous hypothèse de réserves stables, pas des doses d’engrais.

Le calculateur utilise des hypothèses affichées : accès au nitrate initial 25 %, minéralisation supplémentaire 6 kg N/ha, 2 000 m³/ha d’eau dont crédit N 80 %, 2 000 kg frais/ha de compost dont crédit N net 5 %, récupération du N fertilisant 65 %. Les crédits totalisent 22,45 kg N/ha. Le résultat conditionnel est 30,076923 kg N/ha ; il passe à 20,846154 si la récolte prévue baisse à 4 000 kg/ha. La dose P/K reste à déterminer par diagnostic, pas par conversion des exportations. Sensibilité initiale : 12,32–44,427692 kg N/ha selon les scénarios explicités.

**TN.** ملفات CSV الكلّ للتعلّم؛ ما خرجوش من مخبر ولا من غابة حقيقية. `A06-sol.csv` يصف زوز طبقات على هكتار، بالتراكيز على تراب دقيق ناشف. الكثافة محسوبة على حجم التراب الدقيق، والحجارة تتحسب وحدها. P بطريقة Olsen، وECe على العجينة المشبعة. طريقة K الدقيقة يلزم تتوثّق قبل تفسير حقيقي.

`A06-eau-feuilles.csv` يفرّق الأيونات بالـmeq/L، NO3 بالـmg/L وعناصر الورقة على المادة الجافة. الأوراق مفترضة بالغة ومن نموّ العام اللي ما يحملش ثمار، حسب بروتوكول المقارنة في الدرس. الكمبوست متخيّل، وتحاليلو على المادة الجافة. 12.4 mg/L NO3 تعادل 2.8 mg/L NO3-N.

`A06-biomasse.csv` فيه الثمار الخارجة، نموّ دائم باقي بعد التقليم، والخشب اللي خرج. ما نحسبوش نفس النموّ مرّتين. N وP وK عناصر، موش أكاسيد. الطلب المحاسبي الأوّلي 42 kg N و6 kg P و51 kg K في الهكتار، مع فرضية مخزون الشجرة ثابت. هذا موش برنامج تسميد.

فرضيات الحساب: استغلال 25% من nitrate الأوّلي، تمعدن إضافي 6 kg N/ha، ماء 2000 m³/ha مع اعتماد 80% من N متاعو، كمبوست 2000 kg طري/ha واعتماد صافي 5% من N، واسترجاع 65% من N السماد. الموارد المعتمدة مجموعها 22.45 kg N/ha. النتيجة المشروطة 30.076923 kg N/ha؛ مع توقّع 4000 kg ثمار/ha تولّي 20.846154. P وK يلزمهم تشخيص، موش تعويض آلي لما خرج في الثمار. مجال السيناريوهات الأوّل 12.32–44.427692 kg N/ha، موش intervalle de confiance.
