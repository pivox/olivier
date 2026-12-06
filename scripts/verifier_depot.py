#!/usr/bin/env python3
"""Contrôles structurels en lecture seule ; ne valide pas la science ni le terrain."""

import csv
import io
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit

RACINE = Path(__file__).resolve().parents[1]


def verifier():
    erreurs = []
    fichiers = sorted(
        p for p in RACINE.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(RACINE).parts
        and "__pycache__" not in p.relative_to(RACINE).parts
    )
    compteur = Counter(p.suffix for p in fichiers)
    liens = 0
    for chemin in fichiers:
        relatif = chemin.relative_to(RACINE).as_posix()
        if chemin.suffix not in {".md", ".csv", ".json", ".py", ".svg"}:
            continue
        try:
            texte = chemin.read_text(encoding="utf-8-sig")
            if "\ufffd" in texte or "\0" in texte:
                erreurs.append(f"{relatif}: caractère de remplacement ou NUL")
            if chemin.suffix == ".py":
                compile(texte, relatif, "exec")
            elif chemin.suffix == ".json":
                json.loads(texte)
            elif chemin.suffix == ".svg":
                ET.fromstring(texte)
            elif chemin.suffix == ".csv":
                premiere = texte.splitlines()[0]
                separateur = ";" if premiere.count(";") > premiere.count(",") else ","
                lignes = list(csv.reader(io.StringIO(texte), delimiter=separateur))
                if not lignes or not lignes[0]:
                    erreurs.append(f"{relatif}: tableau vide")
                else:
                    for numero, ligne in enumerate(lignes[1:], 2):
                        if len(ligne) != len(lignes[0]):
                            erreurs.append(f"{relatif}:{numero}: nombre de colonnes incohérent")
            elif chemin.suffix == ".md":
                if len(re.findall(r"^\s*```", texte, re.M)) % 2:
                    erreurs.append(f"{relatif}: blocs de code non équilibrés")
                if texte.count("<details>") != texte.count("</details>"):
                    erreurs.append(f"{relatif}: corrigés details non équilibrés")
                for cible in re.findall(r"!?\[[^\]\n]*\]\(([^)\n]+)\)", texte):
                    cible = cible.strip().strip("<>")
                    url = urlsplit(cible)
                    if url.scheme or cible.startswith(("#", "//")):
                        continue
                    if not url.path:
                        continue
                    liens += 1
                    destination = (chemin.parent / unquote(url.path)).resolve()
                    if not destination.is_relative_to(RACINE):
                        erreurs.append(f"{relatif}: lien hors dépôt {cible}")
                    elif not destination.exists():
                        erreurs.append(f"{relatif}: cible absente {cible}")
        except (UnicodeError, ValueError, SyntaxError, ET.ParseError, IndexError) as exc:
            erreurs.append(f"{relatif}: {type(exc).__name__}: {exc}")

    paires = {}
    for dossier, nombre in [("formation", 30), ("approfondissements", 12), ("encyclopedie", 6)]:
        fr = {p.name for p in (RACINE / dossier / "fr").glob("*.md") if p.name not in {"README.md", "00-demarrer.md"}}
        tn = {p.name for p in (RACINE / dossier / "tn").glob("*.md") if p.name not in {"README.md", "00-demarrer.md"}}
        paires[dossier] = len(fr & tn)
        if fr != tn or len(fr) != nombre:
            erreurs.append(f"{dossier}: paires FR/TN ou nombre attendu incohérent")

    referentiel = json.loads((RACINE / "programme/expertise.json").read_text())
    competences = []
    domaines = []
    couverture = Counter()
    for domaine in referentiel["domaines"]:
        domaines.append(domaine["id"])
        for support in domaine["supports"]:
            for langue in ("fr", "tn"):
                if not (RACINE / support[langue]).is_file():
                    erreurs.append(f"{domaine['id']}: support {langue} absent")
        for competence in domaine["competences"]:
            competences.append(competence["id"])
            couverture[competence["couverture"]] += 1
            if competence["couverture"] not in referentiel["couverture_codes"]:
                erreurs.append(f"{competence['id']}: couverture inconnue")
            if not competence["fr"].strip() or not competence["tn"].strip():
                erreurs.append(f"{competence['id']}: libellé bilingue incomplet")
    if len(set(domaines)) != len(domaines) or len(domaines) != 24:
        erreurs.append("Référentiel : identifiants de domaine ou nombre attendu incohérent")
    if len(set(competences)) != len(competences) or len(competences) != 192:
        erreurs.append("Référentiel : identifiants de compétence ou nombre attendu incohérent")
    suivi = list(csv.DictReader((RACINE / "outils/SUIVI_EXPERT.csv").open(encoding="utf-8-sig")))
    ids_suivi = [ligne["id"] for ligne in suivi]
    if sorted(ids_suivi) != sorted(competences):
        erreurs.append("Suivi expert : identifiants différents du référentiel")

    resultat = {
        "statut": "OK" if not erreurs else "ERREUR",
        "fichiers_par_extension": dict(sorted(compteur.items())),
        "liens_locaux_verifies": liens,
        "paires_de_cours": paires,
        "domaines": len(domaines),
        "competences": len(competences),
        "couverture": dict(couverture),
        "erreurs": erreurs,
        "limites": "Ne vérifie ni les fragments d’ancre, ni l’accès web, ni les calculs, ni la validité scientifique ou professionnelle.",
    }
    print(json.dumps(resultat, ensure_ascii=False, indent=2))
    return 0 if not erreurs else 1


if __name__ == "__main__":
    sys.exit(verifier())
