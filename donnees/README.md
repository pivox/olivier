# Données d’apprentissage / معطيات التعلّم

[Accueil](../README.md) · [Dossiers appliqués](../approfondissements/README.md) · [Calculateurs](../calculs/README.md)

**Les jeux A01–A12 sont entièrement synthétiques.** Ils permettent de refaire les calculs des cours, d’examiner les hypothèses et de justifier une décision. Ils ne constituent ni des observations d’une exploitation tunisienne ni des résultats d’essais réels. Les notices précisent les unités, les conventions et les corrections éventuelles.

**معطيات A01–A12 الكلّ افتراضية.** تخليك تعاود الحساب، تراجع الفرضيات وتفسّر قرارك. موش قياسات من ضيعة تونسية وموش نتائج تجارب حقيقية. دليل كل مجموعة يفسّر الوحدات والاتفاقات والتصحيحات.

## Choisir un jeu / اختار مجموعة

| Dossier | Notice bilingue | Ce que les fichiers permettent de travailler / شنوّة تتعلّم |
|---|---|---|
| A01 | [Reproduction](A01-NOTICE.md) | Floraison, nouaison, pertes et comparaison de groupes ; الإزهار والعقد والسقوط والمقارنة |
| A02 | [Sol et conception](A02-NOTICE.md) | Profils, séries climatiques et bilan mensuel ; مقاطع التربة والمناخ وحساب الماء الشهري |
| A03 | [Rénovation](A03-NOTICE.md) | Arbres appariés, récoltes successives et bilan économique ; أشجار متقابلة وصابات متتالية وحساب اقتصادي |
| A04 | [Pépinière et jeunes arbres](A04-NOTICE.md) | Boutures, réception de plants et suivi après plantation ; العُقل وقبول الشتلات ومتابعة الغراسة |
| A05 | [Irrigation](A05-LIRE.md) | Météo, bilan quotidien et débits de goutteurs ; الطقس وحساب الماء اليومي وصبيب القطّارات |
| A06 | [Nutrition](A06-LIRE.md) | Sol, eau, feuilles, biomasse et budget conditionnel ; التربة والماء والورق والكتلة وميزانية مشروطة |
| A07 | [Protection](A07-LIRE.md) | Pièges, fruits échantillonnés et calibration à l’eau ; المصائد والثمار ومعايرة الرش بالماء |
| A08 | [Récolte](A08-LIRE.md) | Maturité, lots, chantiers et rendements ; النضج والدُفعات والجني والمردود |
| A09 | [Huilerie et qualité](A09-NOTICE.md) | Bilans, réglages, analyses et stockage ; موازنة المواد والإعدادات والتحاليل والتخزين |
| A10 | [Table et coproduits](A10-NOTICE.md) | Suivi de fermentation, matières et coûts ; متابعة التخمير والمواد والكلفة |
| A11 | [Investissement et offre](A11-NOTICE.md) | Flux annuels, trésorerie et calcul d’une offre ; تدفقات سنوية وسيولة وحساب عرض بيع |
| A12 | [Essai et capteurs](A12-NOTICE.md) | Données brutes, corrections, blocs et validation ; معطيات خام وتصحيحات وبلوكات وتثبّت |

Les fichiers portant le même préfixe se lisent avec la notice correspondante. **A02, A05 et A11 sont des cas distincts** : leurs surfaces, ressources, équipements ou hypothèses financières ne décrivent pas une ferme unique. Il faut construire un dossier cohérent avant de relier de vraies données entre disciplines.

الملفات اللي عندها نفس الرمز تتقرا مع دليلها. **A02 وA05 وA11 حالات مستقلّة**: المساحات والماء والمعدات والفرضيات المالية موش متاع نفس الضيعة. الربط بين بيانات حقيقية يستحق ملف متناسق.

## Lire correctement les CSV / كيفاش تقرا CSV

- Encodage UTF-8 ; certains tableaux de suivi utilisent un BOM pour faciliter l’ouverture dans un tableur.
- Respecter le séparateur indiqué par le fichier et les unités du nom de colonne. Les jeux de calcul utilisent le point pour les décimales ; le cours français emploie parfois une virgule typographique.
- Conserver les identifiants, les lignes brutes et les valeurs manquantes. Une case vide ne devient pas automatiquement zéro.
- Les sorties arrondies servent à l’affichage. Garder la précision du calcul avant d’arrondir un total.
- Copier les données avant un exercice personnel. Inscrire la provenance et la raison de chaque correction.

استعمل UTF-8، ثبّت الفاصل والوحدات، وخلي الأرقام الخام والـidentifiants. الخانة الفارغة موش صفر، والتقريب يتعمل في الآخر. كي تصلّح قيمة اكتب علاش وعلى أساس شنوّة.

## Ajouter ses observations / زيد قياساتك

Séparer les cas pédagogiques des observations réelles. Pour chaque série : lieu et périmètre, date, variété et âge si connus, protocole, instrument, unité, opérateur, incertitude, données manquantes et pièces justificatives. Les photos et coordonnées d’autrui demandent un droit d’utilisation approprié. Le [carnet de terrain](../outils/CARNET_TERRAIN.md) et le [portfolio](../outils/PORTFOLIO_EXPERT.md) structurent ce travail.

فرّق الافتراضي على الحقيقي. لكل سلسلة اكتب المكان والنطاق والتاريخ والصنف والعمر كي تعرفهم، والطريقة والأداة والوحدة وشكون قاس والشك والنواقص والأدلة. صور وإحداثيات غيرك تستحق حق استعمال مناسب. استعمل كراس الميدان وملف الإنجازات باش الخدمة تتراجع.
