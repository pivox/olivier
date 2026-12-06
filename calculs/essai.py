#!/usr/bin/env python3
"""A12 : nettoyage traçable et analyse de paires par bloc (bibliothèque standard).

Données de démonstration entièrement synthétiques. Le script ne prouve ni la
randomisation ni l'indépendance ; ces conditions doivent être établies par le plan.
IC bilatéraux de Student à 95 %, 2 à 31 blocs ; quantiles arrondis du NIST :
https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm
Aucun fichier d'entrée n'est modifié. --nettoye imprime le CSV nettoyé sur stdout.
"""

import argparse
import csv
import io
import json
import math
from pathlib import Path
import statistics


BRUT = ["id", "bloc", "traitement", "position", "surface_ha", "masse_recolte",
        "unite_masse", "eau_m3", "observation"]
CORRECTIONS = ["id", "champ", "ancienne", "nouvelle", "justification", "piece_synthetique", "statut"]
CAPTEURS = ["id", "usage", "theta_reference_m3_m3", "theta_sonde_m3_m3"]
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447,
        7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179,
        13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110, 18: 2.101,
        19: 2.093, 20: 2.086, 21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064,
        25: 2.060, 26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042}


def lire(path, colonnes):
    with Path(path).open(encoding="utf-8-sig", newline="") as fichier:
        reader = csv.DictReader(fichier)
        if reader.fieldnames != colonnes:
            raise ValueError(f"{path} : en-têtes ou ordre incorrects")
        lignes = list(reader)
    if not lignes:
        raise ValueError(f"{path} : fichier vide")
    for i, ligne in enumerate(lignes, 2):
        if None in ligne or any(v is None for v in ligne.values()):
            raise ValueError(f"{path}, ligne {i} : colonne absente ou supplémentaire")
    return lignes


def nombre(value, nom, strict_positif=False, maximum=None):
    try:
        resultat = float(value)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"{nom} : valeur numérique requise, pas une cellule manquante") from exc
    if not math.isfinite(resultat) or resultat < 0 or (strict_positif and resultat == 0):
        raise ValueError(f"{nom} : nombre fini {'> 0' if strict_positif else '>= 0'} requis")
    if maximum is not None and resultat > maximum:
        raise ValueError(f"{nom} : maximum admis {maximum}")
    return resultat


def nettoyer(brut, corrections):
    lignes = {r["id"]: dict(r) for r in brut}
    if len(lignes) != len(brut) or "" in lignes:
        raise ValueError("Identifiants bruts vides ou répétés")
    journal, vus, exclusions = [], set(), set()
    for c in corrections:
        cle = (c["id"], c["champ"])
        if cle in vus or c["id"] not in lignes:
            raise ValueError("Correction répétée ou identifiant inconnu")
        vus.add(cle)
        if c["statut"] != "valide_pedagogique" or not c["justification"] or not c["piece_synthetique"]:
            raise ValueError("Une correction doit posséder statut, justification et pièce pédagogique")
        if c["champ"] == "exclure":
            if c["nouvelle"] != "doublon" or c["ancienne"] != "":
                raise ValueError("Seule une exclusion de doublon documentée est prévue")
            exclusions.add(c["id"])
        elif c["champ"] in ("masse_recolte", "eau_m3", "surface_ha", "unite_masse"):
            if lignes[c["id"]][c["champ"]] != c["ancienne"]:
                raise ValueError(f"Correction {cle} : ancienne valeur différente de la donnée brute")
            lignes[c["id"]][c["champ"]] = c["nouvelle"]
        else:
            raise ValueError("Champ de correction non prévu")
        journal.append(dict(c))
    champs_comparaison = [c for c in BRUT if c not in ("id", "observation")]
    for identifiant in exclusions:
        ligne = lignes[identifiant]
        if not any(j != identifiant and j not in exclusions
                   and all(ligne[k] == autre[k] for k in champs_comparaison)
                   for j, autre in lignes.items()):
            raise ValueError(f"{identifiant} : pas de doublon technique exact conservé")
    propres, cles, positions = [], set(), set()
    for identifiant, r in lignes.items():
        if identifiant in exclusions:
            continue
        bloc = nombre(r["bloc"], "bloc", True)
        if not bloc.is_integer():
            raise ValueError("Bloc entier requis")
        bloc = int(bloc)
        if r["traitement"] not in ("A", "B") or r["position"] not in ("1", "2"):
            raise ValueError("Traitement A/B et position 1/2 requis")
        cle, place = (bloc, r["traitement"]), (bloc, r["position"])
        if cle in cles or place in positions:
            raise ValueError("Plus d'une unité par traitement ou position dans un bloc")
        cles.add(cle)
        positions.add(place)
        surface = nombre(r["surface_ha"], "surface_ha", True)
        masse = nombre(r["masse_recolte"], "masse_recolte")
        if r["unite_masse"] == "g":
            masse /= 1000
            journal.append({"id": identifiant, "operation": "conversion_g_en_kg", "facteur": 0.001})
        elif r["unite_masse"] != "kg":
            raise ValueError("Unité de masse inconnue : seuls g et kg sont prévus")
        eau = nombre(r["eau_m3"], "eau_m3")
        rendement, irrigation = masse / surface, eau / surface
        if not math.isfinite(rendement) or not math.isfinite(irrigation):
            raise ValueError("Débordement numérique de rendement ou de volume")
        propres.append({"id": identifiant, "bloc": bloc, "traitement": r["traitement"],
                        "position": int(r["position"]), "surface_ha": surface,
                        "masse_kg": masse, "eau_m3": eau,
                        "rendement_kg_ha": rendement, "irrigation_m3_ha": irrigation})
    blocs = sorted({r["bloc"] for r in propres})
    if not 2 <= len(blocs) <= 31:
        raise ValueError("Analyse prévue pour 2 à 31 blocs complets")
    for bloc in blocs:
        if {r["traitement"] for r in propres if r["bloc"] == bloc} != {"A", "B"}:
            raise ValueError(f"Bloc {bloc} incomplet : aucune imputation automatique")
    return sorted(propres, key=lambda r: (r["bloc"], r["traitement"])), journal


def statistiques(differences):
    if not 2 <= len(differences) <= 31 or any(not math.isfinite(d) for d in differences):
        raise ValueError("De 2 à 31 différences finies requises")
    n = len(differences)
    moyenne, ecart_type = statistics.mean(differences), statistics.stdev(differences)
    erreur_type = ecart_type / math.sqrt(n)
    critique = T975[n - 1]
    test = moyenne / erreur_type if erreur_type > 0 else None
    return {"n_blocs": n, "ddl": n - 1, "moyenne": moyenne,
            "ecart_type_differences": ecart_type, "erreur_type_moyenne": erreur_type,
            "t_critique_975": critique, "IC95_bas": moyenne - critique * erreur_type,
            "IC95_haut": moyenne + critique * erreur_type, "t_observe": test,
            "rejet_zero_bilateral_5pct": abs(test) >= critique if test is not None else None,
            "note": "Vérifier les hypothèses du plan et de Student" if erreur_type > 0 else "Variance nulle : inférence à revoir"}


def analyser(propres, prix_olives=1.20, cout_recolte=0.20, cout_eau=0.50, cout_pilotage=80.0):
    prix_olives = nombre(prix_olives, "prix olives")
    cout_recolte = nombre(cout_recolte, "coût marginal récolte")
    cout_eau = nombre(cout_eau, "coût marginal eau")
    cout_pilotage = nombre(cout_pilotage, "coût pilotage")
    par_bloc = {}
    for r in propres:
        par_bloc.setdefault(r["bloc"], {})[r["traitement"]] = r
    differences = []
    for bloc, pair in sorted(par_bloc.items()):
        a, b = pair["A"], pair["B"]
        d = b["rendement_kg_ha"] - a["rendement_kg_ha"]
        economie = a["irrigation_m3_ha"] - b["irrigation_m3_ha"]
        marge = d * (prix_olives - cout_recolte) + economie * cout_eau - cout_pilotage
        differences.append({"bloc": bloc, "delta_rendement_kg_ha": d,
                            "economie_irrigation_m3_ha": economie, "delta_marge_DT_ha": marge})
    return {"rendement_kg_ha": statistiques([r["delta_rendement_kg_ha"] for r in differences]),
            "economie_irrigation_m3_ha": statistiques([r["economie_irrigation_m3_ha"] for r in differences]),
            "marge_conditionnelle_DT_ha": statistiques([r["delta_marge_DT_ha"] for r in differences]),
            "par_bloc": differences}


def capteurs(lignes):
    groupes = {"calibration": [], "validation": []}
    ids = set()
    for r in lignes:
        if not r["id"] or r["id"] in ids or r["usage"] not in groupes:
            raise ValueError("Identifiant capteur répété/vide ou usage inconnu")
        ids.add(r["id"])
        reference = nombre(r["theta_reference_m3_m3"], "theta référence", maximum=1)
        mesure = nombre(r["theta_sonde_m3_m3"], "theta sonde", maximum=1)
        groupes[r["usage"]].append((reference, mesure))
    if not groupes["calibration"] or not groupes["validation"]:
        raise ValueError("Il faut calibration et validation séparées")
    biais = statistics.mean(m - r for r, m in groupes["calibration"])
    def rmse(erreurs):
        return math.sqrt(statistics.mean(e * e for e in erreurs))
    validation = groupes["validation"]
    return {"biais_calibration_m3_m3": biais,
            "RMSE_validation_brute_m3_m3": rmse([m - r for r, m in validation]),
            "RMSE_validation_corrigee_m3_m3": rmse([m - biais - r for r, m in validation]),
            "n_calibration": len(groupes["calibration"]), "n_validation": len(validation)}


def autotest():
    resultat = statistiques([1, 2, 3])
    assert resultat["moyenne"] == 2 and resultat["ecart_type_differences"] == 1
    assert abs(resultat["IC95_haut"] - (2 + 4.303 / math.sqrt(3))) < 1e-10
    assert statistiques([0, 0])["t_observe"] is None
    for invalide in ("", "nan", "inf", "-1"):
        try:
            nombre(invalide, "contrôle")
        except ValueError:
            pass
        else:
            raise AssertionError("Entrée invalide acceptée")
    print("Auto-contrôles réussis : moyenne, variance, IC, variance nulle et valeurs invalides.")


def main():
    racine = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brut", type=Path, default=racine / "donnees/A12-essai-brut.csv")
    parser.add_argument("--corrections", type=Path, default=racine / "donnees/A12-corrections.csv")
    parser.add_argument("--capteurs", type=Path, default=racine / "donnees/A12-capteurs.csv")
    parser.add_argument("--sans-corrections", action="store_true")
    parser.add_argument("--nettoye", action="store_true")
    parser.add_argument("--prix-olives", type=float, default=1.20)
    parser.add_argument("--cout-recolte", type=float, default=0.20)
    parser.add_argument("--cout-eau", type=float, default=0.50)
    parser.add_argument("--cout-pilotage", type=float, default=80.0)
    parser.add_argument("--auto-test", action="store_true")
    args = parser.parse_args()
    if args.auto_test:
        autotest()
        return
    try:
        corrections = [] if args.sans_corrections else lire(args.corrections, CORRECTIONS)
        propres, journal = nettoyer(lire(args.brut, BRUT), corrections)
        if args.nettoye:
            tampon = io.StringIO(newline="")
            writer = csv.DictWriter(tampon, fieldnames=list(propres[0]))
            writer.writeheader()
            writer.writerows(propres)
            print(tampon.getvalue(), end="")
            return
        rapport = analyser(propres, args.prix_olives, args.cout_recolte, args.cout_eau, args.cout_pilotage)
        rapport["statut"] = "Données synthétiques ; IC conditionnels au plan et aux hypothèses ; pas une recommandation agronomique"
        rapport["journal"] = journal
        rapport["capteurs_cas_distinct"] = capteurs(lire(args.capteurs, CAPTEURS))
        print(json.dumps(rapport, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(2, f"Erreur : {exc}\n")


if __name__ == "__main__":
    main()
