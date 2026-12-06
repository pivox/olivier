# A04 — Pépinière et jeunes arbres : données synthétiques / مشتل وأشجار صغيرة: أرقام خياليّة

## Français

Tous les individus et événements sont inventés pour les exercices. Aucun lot, essai de pépinière ou plantation réelle n'a été contrôlé.

- [A04-boutures-synthetiques.csv](A04-boutures-synthetiques.csv) : 120 boutures ; trois pieds mères d'un même cultivar supposé authentifié ; deux substrats A et B ; deux blocs de banc. Chaque combinaison pied mère × substrat comprend 20 boutures, dix dans chaque bloc. Colonnes de résultat binaires, 1 = oui. J70 et J98 sont des dates choisies dans l'exercice, pas des durées biologiques garanties. `enracinee` = critère pédagogique d'au moins une racine visible de 1 cm ; `plantable` implique la grille qualitative du dossier en plus de la survie. A = perlite horticole ; B = perlite et fibre de coco préparée, à volumes égaux, uniquement comme hypothèses de l'essai. Les résultats n'établissent aucune supériorité réelle du mélange.
- [A04-reception-synthetique.csv](A04-reception-synthetique.csv) : échantillon de 50 identifiants tirés sans remise d'un lot fictif de 500 plants. La liste est triée pour sa lecture, pas pour décrire l'ordre de prélèvement. Les dix racks sont représentés par hasard dans ce tirage. Défaut critique : 0 observé ; racines avec défaut majeur : 6 ; flétrissement mineur : 2 autres plants. Les catégories ne se chevauchent pas dans ce cas. Le contrat pédagogique admet au plus deux défauts majeurs et cinq mineurs sur 50, et aucun critique observé. Ce n'est pas une norme officielle d'acceptation.
- [A04-suivi-jeunes-synthetique.csv](A04-suivi-jeunes-synthetique.csv) : cohorte initiale de 100 plants, contrôles aux jours indiqués ; trois remplacements après J42 et avant J90, encore vivants à J180. Survie initiale finale 95 %, occupation des emplacements 98 %. Les décès sont cumulés, aucune résurrection ni substitution silencieuse n'est faite.

Le calcul d'arrosage du cours utilise un volume racinaire hypothétique de 40 L, une augmentation de teneur volumique de 0,08, un rendement de rétention de 0,80 et deux goutteurs **mesurés** à 3,2 L/h chacun. Les 37,5 minutes calculées ne sont pas une consigne générale de durée, de fréquence ou de volume. Le modèle géométrique de mouillage doit être vérifié sur place.

Cours : [FR](../approfondissements/fr/A04-pepiniere-plantation-jeunes-arbres.md) · [TN](../approfondissements/tn/A04-pepiniere-plantation-jeunes-arbres.md).

## بالتونسي

النباتات والأحداث الكلّ خياليّين. ما تراقب حتى لوت، تجربة مشتل ولا غراسة حقيقيّة.

ملفّ العقل فيه120 عقلة من ثلاثة أمّهات لنفس الصنف المفترض موثّق. زوز ركائز وزوز بلوكات في المنضدة؛ كل أمّ×ركيزة فيها20 عقلة، عشرة في كل بلوك. نتائج0/1 تعني لا/نعم. اليوم70 و98 اختيارات تمرين، موش آجال مضمونة. «متجذّرة» تعني هنا جذر ظاهر واحد بطول1 cm على الأقل؛ «صالحة للغرس» تتطلّب شبكة الجودة زادة. A بيرليت فلاحي؛ B بيرليت وليف جوز هند محضّر بحجمين متساويين، كتجربة مفترضة فقط. الأرقام ما تثبتش أفضلية حقيقيّة.

ملفّ الاستقبال فيه50 رقم نبات مسحوبين بلا إرجاع من500. رتّبنا الأرقام للقراءة، موش هذا ترتيب السحب. الصدفة خلات العشرة رفوف ممثّلين. ما شفنا حتى عيب حرج؛ لقينا6 عيوب جذور كبيرة، وذبول خفيف في زوز نباتات آخرين. العقد التعليمي يقبل أقصى حدّ2 عيوب كبيرة و5 خفيفة على50، وصفر حرج ملاحظ. هاذي موش قاعدة رسميّة.

ملفّ متابعة الصغيرة يبدأ بـ100 شتلة. زرعنا3 تعويضات بعد اليوم42 وقبل90 وبقاو عايشين لليوم180. بقاء الدفعة الأصليّة95%، وتعمار المواقع98%. الأموات متراكمين، ما عوّضناش رقم قديم بشتلة جديدة في السكات.

حساب الماء يستعمل حجم جذور خيالي40 L، زيادة رطوبة حجميّة0.08، مردود احتفاظ0.80 وزوز نقّاطات **مقاسين** بـ3.2 L/h للوحدة. الـ37.5 دقيقة نتيجة التمرين، موش برنامج وقت ولا تواتر ريّ عام. شكل الحجم المبلول يلزم يتثبت في الميدان.
