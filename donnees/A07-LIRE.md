# A07 — Observations simulées / معطيات متخيّلة للحماية المندمجة

**FR.** Aucun de ces relevés n’est une observation réelle. `A07-fruits.csv` répartit 500 fruits par date entre cinq stations de 100. Les catégories sont mutuellement exclusives pour le calcul : la présence d’une larve vivante prime sur un œuf vivant ; « œuf vivant » signifie ici sans larve ; une pourriture sans mouche identifiée n’est pas attribuée à celle-ci. Une vraie fiche peut coder plusieurs symptômes par fruit et doit alors utiliser un identifiant unique pour éviter les doubles comptes.

À J0 : 8 fruits avec œuf vivant sans larve, 10 avec larve vivante, 7 avec ancienne galerie vide, 6 pourritures non attribuées, 469 sans signe retenu. À J7 : 12, 18, 10, 10 et 450. L’infestation active définie pour cet exercice vaut 18/500 = 3,6 %, puis 30/500 = 6,0 %. Ce ne sont ni pertes de récolte mesurées ni seuils d’intervention.

`A07-pieges.csv` suppose même modèle, attractif et exposition de sept jours pour trois pièges : 84/21 = 4 puis 147/21 = 7 captures par piège-jour. Les captures n’étalonnent pas un taux de dégâts. `A07-calibration.csv` est un essai à l’eau claire fictif : débits avant 13,3 L/min, après correction simulée 12,8 L/min. Une buse de référence 1,4 donne 1,9 avant correction. Les débits de référence diffèrent volontairement selon la position ; on compare à la référence correcte, pas à une égalité universelle entre buses.

**TN.** المعطيات الكلّ متخيّلة، موش تسجيل ميداني. ملف الثمار فيه 500 حبّة في كلّ تاريخ موزّعين على خمسة نقاط. كلّ حبّة تدخل في صنف واحد للحساب. إذا فيها يرقة حيّة وبيضة، نحسبوها مع اليرقة. التعفّن اللي ما لقيناش معاه دليل ذبابة ما ننسبوهش آليًا للذبابة. في بطاقة حقيقية تنجّم تسجّل أكثر من عرض لنفس الحبّة، أمّا يلزم رقم وحيد باش ما تعدّهاش مرّتين.

في J0: 8 بيض حيّ بلا يرقة، 10 يرقات حيّة، 7 أنفاق قديمة فارغة، 6 تعفّنات غير منسوبة و469 بلا علامة محسوبة. في J7: 12 و18 و10 و10 و450. الإصابة النشطة حسب تعريف التمرين 3.6% وبعد 6%. موش نسبة خسارة ولا عتبة علاج.

المصايد نفس الموديل والجاذب ومدّة الخدمة: 4 وبعد 7 ذبابات في المصيدة في النهار. ما يتحوّلوش مباشرة لضرر. تجربة المعايرة بالماء فقط: مجموع الصبيب 13.3 L/min قبل و12.8 بعد تصليح مفترض. بخّاخة مرجعها 1.4 كانت تعطي 1.9. الصبيبات المرجعية مختلفة حسب بلاصة البخّاخة؛ المقارنة تكون بنفس المرجع، موش لازم الكلّ نفس الصبيب.
