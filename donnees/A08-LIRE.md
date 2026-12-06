# A08 — Refaire les comparaisons / عاود الحسابات بنفس المعطيات

**FR — Données entièrement fictives.** `A08-maturite.csv` contient trois groupes de 100 fruits classables par date. Le groupe représente une unité de prélèvement, pas une répétition de lecture du même fruit. Indice = somme(classe × effectif)/100. Moyennes D1/D2/D3 : 2,20 / 3,35 / 4,48 ; écart-type entre les trois groupes : 0,12 par construction.

`A08-dates.csv` donne des nombres de fruits encore sur arbre par hectare, des masses de 100 fruits en grammes, humidité sur matière fraîche, huile sur matière sèche et trois fractions différentes : collecte, refus sanitaires parmi la masse collectée, récupération de l’huile contenue. Les fruits tombés avant la date sont déjà exclus du nombre restant. Les refus ne sont pas déduits une deuxième fois au moulin.

Pour chaque ligne :

1. Masse sur arbre kg/ha = nombre × masse de 100 fruits g / 100 000.
2. Fraction huile/MF = huile/MS en % /100 × (1 − humidité en % /100).
3. Masse collectée = masse sur arbre × collecte.
4. Masse propre triturée = masse collectée × (1 − refus).
5. Huile contenue = masse propre × fraction huile/MF.
6. Huile récupérée = huile contenue × récupération.
7. Litres = kilogrammes d’huile / 0,915, **masse volumique hypothétique**, non certificat.

`A08-resultats.csv` applique ces formules et arrondit les sorties à six décimales. Le calcul du scénario peignes porte sur 4 ha, débit propre 8 000 kg/j, journée entière à 1 040 DT, prix fictif 16 DT/kg d’huile, transport + moulin 0,26 DT/kg propre. Jours = arrondi supérieur de (4 × masse propre/8 000). Résultat partiel par hectare = huile ×16 − jours ×1 040/4 − masse propre ×0,26. Il ne s’agit pas du bénéfice annuel de l’exploitation.

`A08-chantiers.csv` compare des méthodes à D2 : le nombre de fruits, leur masse, humidité, huile sur MS et récupération restent ceux de D2 ; seule la fraction collectée change. Appliquer le refus de 2 % après cette collecte. Débit effectif = minimum du débit récolte, transport et moulin. Le nombre de jours est arrondi au supérieur et le coût complet de chaque jour est compté. Le pourcentage de fruits blessés est simulé, sans décote ni incidence sur récupération chiffrée ; cette limite est discutée dans le cours.

**TN — الأرقام الكلّ متخيّلة.** ملف النضج فيه ثلاثة مجموعات، كلّ وحدة 100 حبّة قابلة للتصنيف في كلّ تاريخ. موش نفس الثمار تقرات ثلاث مرّات. المؤشر هو مجموع الصنف مضروب في عدد الثمار، مقسوم على 100. المتوسطات 2.20 و3.35 و4.48، والانحراف بين المجموعات 0.12 حسب تصميم التمرين.

ملف التواريخ يعطي عدد الثمار اللي مازالوا على الشجرة في الهكتار، وزن 100 حبّة بالغرام، الرطوبة على الطري، والزيت على الجاف. فرّق نسبة الجمع، نسبة الرفض الصحي من الوزن المجموع، ونسبة استخراج الزيت الموجود. اللي طاح قبل التاريخ خارج أصلًا من العدد. ما نخصموش الرفض مرّة ثانية في المعصرة.

الحساب: عدد الثمار × وزن 100 حبّة /100000 يعطي kg/ha فوق الشجر. نسبة الزيت في الطري = نسبة الزيت في الجاف × نسبة الجاف. نضرب الوزن في الجمع، وبعد في واحد ناقص الرفض، نلقى وزن المعصرة. نضرب في الزيت/الطري ثمّ في الاسترجاع، نلقى kg زيت. اللترات = kg/0.915 بكثافة **مفترضة فقط**.

ملف النتائج يقرّب في الآخر لستّة أرقام بعد الفاصلة. سيناريو peignes على 4 ha، صبيب 8000 kg نظيف/نهار، نهار كامل بـ1040 DT، زيت بـ16 DT/kg ومصاريف نقل وعصر 0.26 DT/kg نظيف. الأيام هي التقريب للفوق لـ4 × وزن المعصرة/8000. النتيجة الجزئية للهكتار = الزيت ×16 − الأيام ×1040/4 − الوزن النظيف ×0.26. موش الربح السنوي الكامل.

ملف طرق الجني يبدّل نسبة الجمع في D2، ويخلّي بقية التركيب نفسو. الرفض 2% بعد الجمع. الصبيب الفعلي أصغر صبيب بين الجني والنقل والمعصرة. النهار يتحسب كامل حتى آخر نهار ما يكونش كامل الحمولة. نسب الجروح متخيّلة وما دخلناش أثر رقمي متاعها في السعر ولا الاستخراج؛ يلزم قياسها قبل قرار حقيقي.
