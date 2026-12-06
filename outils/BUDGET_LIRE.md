# Lire le budget d’exercice / كيفاش تقرا ميزانية التمرين

[Accueil](../README.md) · [CSV](BUDGET_EXEMPLE.csv) · [Cours FR](../formation/fr/26-economie.md) · [الدرس بالتونسي](../formation/tn/26-economie.md)

## Données fictives / معطيات افتراضية

Le CSV est un exercice de raisonnement sur une campagne et un périmètre supposés identiques pour les recettes et les charges. **Les quantités, prix et coûts sont inventés pour le calcul. Ce ne sont ni des prix actuels en Tunisie ni des rendements attendus à Mahdia.** La superficie n’est pas donnée : aucun rendement par hectare ne peut être déduit.

ملفّ CSV تمرين على موسم وعلى نفس حدود الحساب للمداخيل والمصاريف. **الكميّات والأسوام والكلف افتراضية للتعلّم. موش أسوام تونس توّة وموش مردودية منتظرة في المهدية.** المساحة موش معطاة، لذلك ما تنجمش تستنتج إنتاج الهكتار.

- Olives traitées / الزيتون اللي تعصر : **8 000 kg**.
- Rendement massique retenu pour l’exercice / مردودية بالوزن مفترضة : **18 %**.
- Huile obtenue et vendue dans l’exercice / الزيت المنتج والمباع : **1 440 kg**.
- Prix fictif / سوم افتراضي : **14 DT/kg d’huile**.
- Stock initial et final supposés nuls pour simplifier / نفترضو مخزون البداية والنهاية صفر لتسهيل التمرين.

Les prix de récolte et de trituration du fichier sont exprimés par kilogramme d’olives. La vente est exprimée par kilogramme d’huile : le dénominateur doit rester visible.

سوم الجني والعصر على كيلو زيتون. سوم البيع على كيلو زيت. لازم تبقى الوحدة واضحة.

## Les résultats à retrouver / النتائج اللي يلزم تلقاهم

| Calcul | Résultat | التفسير |
|---|---:|---|
| Huile : 8 000 × 0,18 | 1 440 kg | كميّة زيت بالوزن |
| Recettes : 1 440 × 14 | 20 160 DT | مداخيل البيع |
| Charges économiques du tableau | 11 800 DT | مجموع المصاريف الاقتصادية في الجدول |
| Décaissements du tableau | 10 400 DT | الفلوس اللي خرجت حسب الفرضيات |
| Solde économique simplifié : 20 160 − 11 800 | 8 360 DT | نتيجة اقتصادية مبسّطة |
| Flux avant investissement et financement : 20 160 − 10 400 | 9 760 DT | تدفّق قبل الاستثمار والتمويل |
| Coût économique par kg d’huile : 11 800 / 1 440 | 8,19 DT/kg environ | كلفة على كيلو الزيت في هذا المثال |

L’amortissement de 700 DT n’est pas un paiement de l’année dans cet exercice. Le travail familial valorisé à 700 DT est un coût d’opportunité supposé, sans paiement. Cela explique l’écart de 1 400 DT entre les deux soldes. Si le travail familial était rémunéré, il faudrait changer son classement.

الاستهلاك المحاسبي 700 دينار موش خلاص صار في السنة حسب المثال. الخدمة العائلية مقدّرينها بـ700 دينار من غير خلاص، ككلفة فرصة. هذا يفسّر فرق 1 400 دينار بين الزوز نتائج. كي الخدمة العائلية تتخلّص، يتبدّل التصنيف.

Ce tableau ne contient pas l’achat du terrain, une nouvelle installation, les remboursements d’emprunt, les intérêts ni la fiscalité. Le solde n’est donc pas un bénéfice net complet ou une trésorerie finale. Dans ton propre dossier, ajoute les postes réellement applicables et explicite le périmètre.

الجدول ما فيهش شراء الأرض ولا تركيب جديد ولا إرجاع قرض ولا فوايد ولا أداءات. النتيجة موش ربح صافي كامل ولا السيولة النهائية. في ملفّك زيد المصاريف اللي تنطبق وفسّر حدود الحساب.

## Exercice de sensibilité / تمرين الحساسية

1. Prix de l’huile inférieur de 25 %, production inchangée.
2. Production d’olives inférieure de 25 %, rendement en huile inchangé. Dans ce cas, seuls les coûts de récolte et de trituration suivent proportionnellement la quantité ; les autres postes restent constants par hypothèse.
3. Combinaison des deux baisses.

احسب هبوط السوم بـ25% وحدو، وبعد نقص الصابة بـ25% وحدو، وبعد الزوز مع بعضهم. وقت تنقص الصابة، في المثال كان الجني والعصر ينقصو مع الكميّة؛ البقية ثابتين بالفرضية.

<details>
<summary>Corrigé / الإصلاح</summary>

| Scénario | Huile | Prix | Recettes | Charges économiques | Solde économique |
|---|---:|---:|---:|---:|---:|
| Base | 1 440 kg | 14 DT/kg | 20 160 DT | 11 800 DT | 8 360 DT |
| Prix −25 % | 1 440 kg | 10,50 DT/kg | 15 120 DT | 11 800 DT | 3 320 DT |
| Quantité −25 % | 1 080 kg | 14 DT/kg | 15 120 DT | 10 200 DT | 4 920 DT |
| Les deux | 1 080 kg | 10,50 DT/kg | 11 340 DT | 10 200 DT | 1 140 DT |

Pour la baisse de quantité : 6 000 kg d’olives × 18 % = 1 080 kg d’huile. Récolte = 3 600 DT et trituration = 1 200 DT. La réduction des charges est 1 200 + 400 = 1 600 DT ; 11 800 − 1 600 = 10 200 DT.

كي الصابة تنقص: 6 000 كغ زيتون ×18% = 1 080 كغ زيت. الجني يولي 3 600 دينار والعصر 1 200. نقص المصاريف 1 600 دينار، والمجموع الجديد 10 200.

Les changements proportionnels sont une hypothèse d’exercice : un vrai contrat de prestation peut avoir un minimum de facturation. Une petite variation du solde ne doit pas être interprétée sans contrôler cette hypothèse.

النقص النسبي فرضية تمرين. في الحقيقة عقد الخدمة ينجم يكون فيه حدّ أدنى للخلاص. يلزم تتثبت من الفرضية قبل ما تفسّر النتيجة.

</details>

## Ouvrir et modifier / كيفاش تفتح وتبدّل

Le fichier est en UTF-8 et séparé par des virgules. Si le tableur affiche une seule colonne, utiliser l’import CSV et choisir la virgule comme séparateur. Les montants sont des valeurs calculées, pas des formules de tableur : toute modification de quantité ou de prix doit entraîner le recalcul du montant.

الملفّ UTF-8 والأعمدة مفصولين بفاصلة. كي يطلع عمود واحد، افتحو باستيراد CSV واختار الفاصلة. المبالغ أرقام محسوبة، موش صيغ تتبدّل وحدها؛ كي تبدّل الكميّة ولا السوم عاود احسب المبلغ.

**Référence :** principes et sources dans le [module 26](../formation/fr/26-economie.md). Les données de cet exercice sont une création pédagogique originale.
