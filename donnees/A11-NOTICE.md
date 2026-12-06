# A11 — Hypothèses et mode d'emploi / الفرضيات وطريقة الاستعمال

## Français

Toutes les quantités, tous les coûts, prix, taux et financements sont **synthétiques**. Le modèle représente un bloc fictif de 10 ha, pas le projet de l'utilisateur ni une prévision tunisienne. Les calculs sont en dinars, avec inflation et fiscalité fixées à zéro pour isoler les mécanismes. La terre est supposée louée ; le loyer est inclus dans les charges fixes. Aucune subvention n'est supposée.

`A11-flux.csv` contient les années 0 à 15 et les volumes d'olives, investissements, cession finale, tirage et remboursements d'emprunt. Tous les nombres sont non négatifs ; le programme applique lui-même les signes. Année 0 = instant initial ; années 1 à 15 = fins d'année. L'emprunt est tiré à l'instant 0 ; les intérêts ultérieurs portent sur la dette d'ouverture.

Hypothèses par défaut : 0,20 kg d'huile/kg d'olives ; prix 20 DT/kg d'huile ; charges variables 1,20 DT/kg d'olives ; charges fixes 20 000 DT/an hors année 0, dont 4 000 de loyer, 10 000 de travail payé et 6 000 d'autres charges. Investissement 240 000 DT initial, renouvellement 20 000 en année 8. BFR de fin d'année = maximum de 10 000 DT et 10 % du chiffre d'affaires ; restitution complète à la clôture finale. La cession de 60 000 DT en année 15 est supposée **effectivement encaissée** dans le cas. La durée biologique du verger n'est pas limitée à quinze ans par ce modèle.

Emprunt illustratif : 150 000 DT, intérêts 6 % sur dette d'ouverture, remboursement de 25 000 DT/an des années 3 à 8. Taux d'actualisation du projet : 8 %. Ces pourcentages ne sont pas des taux de marché. Pas de frais bancaires, assurance de prêt, fiscalité ni contraintes mensuelles : leur absence limite l'usage réel du résultat.

```bash
python calculs/investissement.py
python calculs/investissement.py --detail
python calculs/investissement.py --prix 16 --volume 0.75
python calculs/investissement.py --auto-test
```

Le script n'écrit aucun fichier. Il vérifie les cellules, valeurs finies, domaines, années contiguës et remboursement de la dette. Il calcule la VAN du projet avant financement, un TRI pour flux à un seul changement de signe, et le maximum du besoin cumulé après dette aux dates annuelles. Ce dernier n'est pas une prévision mensuelle de trésorerie. `null` pour le TRI signifie « non calculé dans le domaine prévu », pas rendement nul. Le cas machine est distinct du verger et ne modifie pas ses flux.

`A11-offre.csv` décrit séparément une offre fictive de 2 000 bouteilles de 0,5 L. Aucun devis commercial réel n'a été obtenu. Les détails et corrigés sont dans [le cours](../approfondissements/fr/A11-investissement-commercialisation.md).

## بالتونسي

الكميات والمصاريف والأسوام والنسب والتمويل **افتراضيين الكلّ**. الحالة قطعة خيالية 10 هكتارات، موش مشروع المستخدم ولا توقّعات السوق التونسية. الحساب بالدينار، التضخم والجباية صفر باش نفهمو الآليات. الأرض مفترضة بالكراء والكراء داخل المصاريف الثابتة، وما حسبنا حتى منحة.

`A11-flux.csv` فيه الأعوام من 0 إلى 15، الزيتون، الاستثمار، بيع التجهيز في الآخر والقرض وخلاص أصل الدين. الأرقام غير سالبة والبرنامج يعطي الإشارات. العام 0 هو وقت الانطلاق وبقية التدفقات في آخر العام. الفائدة تتحسب على الدين في بداية العام.

الفرضيات: 0,20 كغ زيت/كغ زيتون؛ سوم 20 د/كغ زيت؛ مصروف متغيّر 1,20 د/كغ زيتون؛ ثابت 20 000 د/عام بعد العام 0، منهم 4 000 كراء و10 000 خدمة مدفوعة و6 000 مصاريف أخرى. استثمار أول 240 000 د وتجديد 20 000 في العام 8. BFR آخر العام هو الأكبر بين 10 000 د و10 % من المبيعات؛ يرجع الكلّ عند غلق الحالة. بيع بـ60 000 د في العام 15 مفترض **يتقبض فعليّا**. هذا ما يعنيش عمر بيولوجي للغراسة محدود بخمستاش عام.

القرض الافتراضي 150 000 د، فائدة 6 % على دين بداية العام، وخلاص أصل 25 000 د كلّ عام من 3 إلى 8. نسبة actualisation هي 8 %. موش نسب سوق حقيقية. ما حسبناش مصاريف بنكية، تأمين قرض، جباية ولا تفاصيل شهرية؛ يلزمهم قبل استعمال النموذج على مشروع حقيقي.

الأوامر اللي فوق تشغّل الحساب، التفاصيل، سيناريو مختلف والتثبّتات. البرنامج ما يكتب حتى ملفّ. يتثبّت من الداتا ويحسب VAN قبل التمويل، TRI كان التدفقات تغيّر الإشارة مرّة واحدة، وأقصى حاجة تراكمية بعد الدين في المواعيد السنوية. هذا موش جدول سيولة شهري. `null` في TRI معناها ما تحسبش داخل المجال المبرمج، موش مردود صفر. مثال الآلة مستقلّ على الغراسة وما يدخلش في تدفقاتها.

`A11-offre.csv` مثال مستقلّ لعرض 2 000 دبّوزة 0,5 لتر. ما عنا حتى devis حقيقي. التفاصيل في [الدرس](../approfondissements/tn/A11-investissement-commercialisation.md).
