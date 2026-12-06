# A05 — Notice des données / كيفاش تستعمل المعطيات

**FR — Toutes les valeurs sont fictives.** `A05-meteo.csv` contient quatorze journées numérotées, ET0 et pluie en mm sur la surface totale du verger. Il ne s’agit pas d’une série météo observée. Le calcul utilise Kc = 0,65, fraction infiltrée de pluie = 0,80, TAW = 81 mm, RAW = 36,45 mm, déficit initial = 25 mm, cible = 20 mm, plafond journalier net = 8 mm et efficience globale = 0,90. L’ordre pluie → éventuelle irrigation → ET est une convention journalière. Les hypothèses ne représentent pas un conseil réel.

`A05-bilan.csv` est produit par `python3 calculs/irrigation.py --sortie chemin-nouveau.csv`. Les valeurs sont arrondies à six décimales à l’export ; conserver les valeurs complètes pendant le calcul. Le programme refuse d’écraser un fichier existant. Les colonnes finales donnent ETc, irrigation nette/brute, drainage et déficit. Le contrôle global vaut : 49,600 + 16,000 − 49,530 − 8,685 = 7,385 mm d’augmentation du stock.

`A05-goutteurs.csv` représente seize débits avant et après une correction **simulée**, en L/h. Les points numérotés ne sont pas des arbres géolocalisés. Moyennes : 7,6 puis 8,0 L/h ; DU du quart inférieur : 84,210526 % puis 97,5 %. Le mot « après » ne revendique aucun résultat réel de maintenance.

**TN — الأرقام الكلّ متخيّلة للتعلّم.** `A05-meteo.csv` فيه 14 نهار مرقّمين، ET0 والمطر بالـmm على مساحة الغابة الكلّ، موش كان تحت القطّارة. موش معطيات رصد جوي حقيقي. الحساب يستعمل Kc = 0.65، نسبة دخول المطر للتربة = 0.80، TAW = 81 mm، RAW = 36.45 mm، نقص أوّلي = 25 mm، هدف = 20 mm، أقصى سقي صافي في النهار = 8 mm ونجاعة جملية = 0.90. ترتيب المطر ثمّ السقي ثمّ ET هو اتفاق حسابي يومي، موش توصية سقي.

`A05-bilan.csv` هو نتيجة البرنامج. الأعمدة تعطي التبخّر والنتح، السقي الصافي والخام، الصرف والنقص في آخر النهار. البرنامج ما يعوّضش ملف موجود ويقرّب الأرقام كان وقت يكتب CSV. المراقبة الجملية: 49.600 + 16.000 − 49.530 − 8.685 = 7.385 mm زيادة في المخزون.

`A05-goutteurs.csv` فيه 16 صبيب قبل وبعد تصليح مفترض، بالـL/h. ما فما حتى تجربة ميدانية حقيقية. المعدّل يتبدّل من 7.6 إلى 8.0 L/h، وDU من 84.210526% إلى 97.5%. استعملهم باش تتعلّم الحساب، موش باش توعد بنتيجة صيانة.
