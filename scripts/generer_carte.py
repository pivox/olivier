#!/usr/bin/env python3
"""Générer la carte bilingue à partir du référentiel ; préserver le suivi rempli."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'repere': 'Repère / مدخل',
    'introduction': 'Introduction / أساس',
    'dossier': 'Dossier appliqué / ملف تطبيقي',
}


def main():
    data = json.loads((ROOT / 'programme/expertise.json').read_text(encoding='utf-8'))
    rows = [
        '# Carte des savoirs et compétences / خريطة المعارف والمهارات', '',
        '[Accueil](../README.md) · [Objectif expert](OBJECTIF_EXPERT_FR.md) · [الهدف](OBJECTIF_EXPERT_TN.md)', '',
        'Cette carte définit le périmètre de travail. Elle ne prétend pas contenir toute connaissance future. '
        'Les statuts décrivent le support disponible, jamais la compétence acquise par le lecteur.', '',
        'الخريطة تحدّد مجال الخدمة، وما تدّعيش تجمع كل معرفة مستقبلية. الحالة تبيّن مستوى المحتوى الموجود، موش مستواك إنت.', '',
        '**Repère** : sujet identifié et orienté vers des références ; enseignement spécialisé à développer. '
        '**Introduction** : notions expliquées, pratique avancée non couverte intégralement. '
        '**Dossier appliqué** : méthode et cas résolu dans un périmètre défini ; validation réelle encore nécessaire.', '',
        '**مدخل**: الموضوع معروف وعندو اتجاه للمراجع، والتفصيل الاختصاصي مازال. '
        '**أساس**: المفاهيم مفسّرة والتطبيق المتقدّم موش كامل. '
        '**ملف تطبيقي**: طريقة وحالة محلولة في حدود واضحة، والتثبّت الحقيقي مازال يلزم.', '',
    ]
    seen = set()
    total = 0
    counts = dict.fromkeys(LABELS, 0)
    for domain in data['domaines']:
        rows += [f"## {domain['id']} — {domain['titre_fr']} / {domain['titre_tn']}", '']
        links = []
        for ref in domain['supports']:
            links.append(f"[{ref['code']} FR](../{ref['fr']}) · [تونسي](../{ref['tn']})")
        rows += ['**Supports / الدروس :** ' + ' ; '.join(links), '',
                 '| ID | Compétence à démontrer | المهارة اللي تثبتها | Support actuel |',
                 '|---|---|---|---|']
        for item in domain['competences']:
            if item['id'] in seen:
                raise ValueError(f"ID répété : {item['id']}")
            seen.add(item['id'])
            status = item['couverture']
            counts[status] += 1
            total += 1
            rows.append(f"| {item['id']} | {item['fr']} | {item['tn']} | {LABELS[status]} |")
        rows += ['', '**Preuve de synthèse :** ' + domain['preuve_fr'], '',
                 '**دليل تطبيقي :** ' + domain['preuve_tn'], '']
    rows += ['## Utiliser la carte / كيفاش تستعملها', '',
             f"{len(data['domaines'])} domaines et {total} compétences repérées. "
             "Les statuts repère ou introduction restent visibles même lorsqu’un dossier voisin est développé.", '',
             'La validation personnelle se consigne dans [SUIVI_EXPERT.csv](../outils/SUIVI_EXPERT.csv). '
             'Les critères sont dans le [portfolio](../outils/PORTFOLIO_EXPERT.md). '
             'Un nouveau sujet documenté peut être ajouté avec un identifiant nouveau sans renuméroter les anciens.', '',
             'سجّل تقدمك في ملف المتابعة واربط كل مهارة بدليل. موضوع جديد يتزاد بمعرّف جديد، من غير تبديل معرّفات الخدمة القديمة.', '',
             '### Répartition des supports / توزيع التغطية', '']
    rows += [f"- {LABELS[k]} : {v}" for k, v in counts.items()]
    (ROOT / 'programme/CARTE_SAVOIRS.md').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    tracker = ROOT / 'outils/SUIVI_EXPERT.csv'
    existing = {}
    if tracker.exists():
        with tracker.open(encoding='utf-8-sig', newline='') as stream:
            existing = {r['id']: r for r in csv.DictReader(stream)}
    fields = ['id', 'domaine', 'competence_fr', 'competence_tn', 'couverture_support',
              'niveau_personnel_0_4', 'date', 'preuve_chemin_ou_url', 'evaluateur', 'limites_et_prochaine_action']
    with tracker.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for domain in data['domaines']:
            for item in domain['competences']:
                old = existing.get(item['id'], {})
                writer.writerow(dict(id=item['id'], domaine=domain['titre_fr'], competence_fr=item['fr'],
                                     competence_tn=item['tn'], couverture_support=item['couverture'],
                                     **{key: old.get(key, '') for key in fields[5:]}))
    print(json.dumps({'domaines': len(data['domaines']), 'competences': total, 'couverture': counts}, ensure_ascii=False))


if __name__ == '__main__':
    main()
