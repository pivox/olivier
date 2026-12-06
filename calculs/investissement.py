#!/usr/bin/env python3
"""A11 : modèle pédagogique synthétique, sans dépendance externe.

Flux annuels en DT ; année 0 immédiate, autres flux en fin d'année.
Liquidation du BFR à l'horizon final. Fiscalité et inflation fixées à zéro.
Le TRI est fourni uniquement pour une séquence à un changement de signe.
Ce programme n'est ni un conseil d'investissement ni un modèle fiscal.
"""

import argparse
import csv
import json
import math
from pathlib import Path


COLONNES = (
    "annee", "olives_kg", "investissement_DT", "cession_DT",
    "emprunt_tire_DT", "capital_rembourse_DT",
)


def nombre(value, nom, minimum=0.0, maximum=None):
    try:
        resultat = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{nom} : nombre requis") from exc
    if not math.isfinite(resultat) or resultat < minimum:
        raise ValueError(f"{nom} : nombre fini >= {minimum} requis")
    if maximum is not None and resultat > maximum:
        raise ValueError(f"{nom} : maximum admis {maximum}")
    return resultat


def lire_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as fichier:
        reader = csv.DictReader(fichier)
        if reader.fieldnames != list(COLONNES):
            raise ValueError("En-têtes ou ordre incorrects : " + ",".join(COLONNES))
        lignes = []
        for numero, ligne in enumerate(reader, 2):
            if None in ligne or any(v is None or v.strip() == "" for v in ligne.values()):
                raise ValueError(f"Ligne {numero} : cellule absente ou colonne supplémentaire")
            valeurs = {k: nombre(v, f"ligne {numero}, {k}") for k, v in ligne.items()}
            if not valeurs["annee"].is_integer():
                raise ValueError(f"Ligne {numero} : année entière requise")
            valeurs["annee"] = int(valeurs["annee"])
            lignes.append(valeurs)
    if not 2 <= len(lignes) <= 51:
        raise ValueError("Il faut de 2 à 51 lignes : année 0 puis 1 à 50 années")
    if [r["annee"] for r in lignes] != list(range(len(lignes))):
        raise ValueError("Années uniques, triées, contiguës et commençant à 0 requises")
    if lignes[0]["olives_kg"] != 0:
        raise ValueError("Ce modèle réserve l'année 0 à l'investissement, sans production")
    return lignes


def van(taux, flux):
    if not math.isfinite(taux) or taux <= -1:
        raise ValueError("Le taux de VAN doit être fini et strictement supérieur à -1")
    if not flux or any(not math.isfinite(c) for c in flux):
        raise ValueError("Flux finis et non vides requis")
    valeur = 0.0
    for montant in reversed(flux):
        valeur = montant + valeur / (1 + taux)
    if not math.isfinite(valeur):
        raise ValueError("Débordement numérique : échelle ou taux hors domaine calculable")
    return valeur


def tri_conventionnel(flux):
    signes = [1 if c > 0 else -1 for c in flux if c != 0]
    changements = sum(a != b for a, b in zip(signes, signes[1:]))
    if not signes or signes[0] != -1 or signes[-1] != 1 or changements != 1:
        return None
    bas, haut = -0.99, 1.0
    if van(bas, flux) <= 0:
        return None
    while van(haut, flux) > 0 and haut < 1023:
        haut = 2 * haut + 1
    if van(haut, flux) > 0:
        return None
    for _ in range(160):
        milieu = (bas + haut) / 2
        if van(milieu, flux) > 0:
            bas = milieu
        else:
            haut = milieu
    return (bas + haut) / 2


def modele(lignes, prix=20.0, extraction=0.20, volume=1.0,
           variable=1.20, fixe=20000.0, bfr_min=10000.0,
           bfr_part=0.10, interet=0.06):
    prix = nombre(prix, "prix")
    extraction = nombre(extraction, "extraction", 0, 1)
    volume = nombre(volume, "coefficient volume")
    variable = nombre(variable, "coût variable")
    fixe = nombre(fixe, "coût fixe")
    bfr_min = nombre(bfr_min, "BFR minimal")
    bfr_part = nombre(bfr_part, "fraction BFR", 0, 1)
    interet = nombre(interet, "taux emprunt", 0, 1)
    resultat, precedent, dette, cumul = [], 0.0, 0.0, 0.0
    for r in lignes:
        y = r["annee"]
        olives = r["olives_kg"] * volume
        chiffre = olives * extraction * prix
        cout_variable = olives * variable
        cout_fixe = fixe if y else 0.0
        bfr = 0.0 if y == lignes[-1]["annee"] else max(bfr_min, bfr_part * chiffre)
        variation = bfr - precedent
        flux = chiffre - cout_variable - cout_fixe - r["investissement_DT"] - variation + r["cession_DT"]
        # Intérêts sur la dette d'ouverture ; tirages de l'année disponibles à sa clôture.
        cout_interet = dette * interet
        disponible = dette + r["emprunt_tire_DT"]
        if r["capital_rembourse_DT"] > disponible + 1e-8:
            raise ValueError(f"Année {y} : remboursement supérieur à la dette")
        dette = disponible - r["capital_rembourse_DT"]
        flux_apres_dette = flux + r["emprunt_tire_DT"] - r["capital_rembourse_DT"] - cout_interet
        cumul += flux_apres_dette
        resultat.append({
            "annee": y, "olives_kg": olives, "chiffre_affaires_DT": chiffre,
            "charges_variables_DT": cout_variable, "charges_fixes_DT": cout_fixe,
            "BFR_fin_DT": bfr, "variation_BFR_DT": variation,
            "flux_projet_DT": flux, "interets_DT": cout_interet,
            "capital_rembourse_DT": r["capital_rembourse_DT"], "dette_fin_DT": dette,
            "flux_apres_dette_DT": flux_apres_dette, "cumul_apres_dette_DT": cumul,
        })
        precedent = bfr
    if dette > 1e-8:
        raise ValueError("Dette non soldée à l'horizon : ajouter son remboursement au CSV")
    if any(not math.isfinite(v) for r in resultat for v in r.values()):
        raise ValueError("Débordement numérique dans les hypothèses")
    return resultat


def cout_machine(prix=180000.0, revente=30000.0, duree=8, taux=0.08,
                 fixe_hors_capital=4000.0, variable_h=110.0, prestation_h=300.0):
    prix = nombre(prix, "prix machine")
    revente = nombre(revente, "revente machine", 0, prix)
    duree = nombre(duree, "durée", 1, 50)
    if not duree.is_integer():
        raise ValueError("Durée entière requise")
    taux = nombre(taux, "taux machine", 0, 1)
    fixe_hors_capital = nombre(fixe_hors_capital, "charges fixes machine")
    variable_h = nombre(variable_h, "coût horaire machine")
    prestation_h = nombre(prestation_h, "coût horaire prestation")
    facteur = 1 / duree if taux == 0 else taux / (1 - (1 + taux) ** (-duree))
    capital = (prix - revente) * facteur + revente * taux
    fixes = capital + fixe_hors_capital
    seuil = fixes / (prestation_h - variable_h) if prestation_h > variable_h else None
    return {"capital_annuel_DT": capital, "fixes_annuels_DT": fixes,
            "seuil_heures_annuelles": seuil,
            "cout_propriete_100h_DT": fixes + 100 * variable_h,
            "cout_propriete_200h_DT": fixes + 200 * variable_h}


def autotest():
    assert abs(van(0.10, [-100, 110])) < 1e-9
    assert abs(tri_conventionnel([-100, 110]) - 0.10) < 1e-9
    assert tri_conventionnel([-100, 230, -132]) is None
    assert abs(cout_machine(prix=100, revente=20, duree=4, taux=0,
                            fixe_hors_capital=0)["capital_annuel_DT"] - 20) < 1e-9
    for invalide in ("nan", "inf", "-1"):
        try:
            nombre(invalide, "contrôle")
        except ValueError:
            pass
        else:
            raise AssertionError("Une entrée invalide a été acceptée")
    print("Auto-contrôles réussis : actualisation, TRI, flux non conventionnels, taux nul, entrées.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path(__file__).resolve().parents[1] / "donnees/A11-flux.csv")
    parser.add_argument("--taux", type=float, default=0.08, help="Taux d'actualisation, fraction (0.08 = 8 %%)")
    parser.add_argument("--prix", type=float, default=20.0, help="DT/kg d'huile")
    parser.add_argument("--extraction", type=float, default=0.20, help="kg huile/kg olives")
    parser.add_argument("--volume", type=float, default=1.0, help="Coefficient appliqué aux volumes d'olives")
    parser.add_argument("--variable", type=float, default=1.20, help="DT/kg d'olives")
    parser.add_argument("--fixe", type=float, default=20000.0, help="Charges annuelles hors année 0")
    parser.add_argument("--bfr-min", type=float, default=10000.0)
    parser.add_argument("--bfr-part", type=float, default=0.10)
    parser.add_argument("--interet", type=float, default=0.06)
    parser.add_argument("--detail", action="store_true", help="Inclure les 16 lignes calculées dans la sortie JSON")
    parser.add_argument("--auto-test", action="store_true")
    args = parser.parse_args()
    if args.auto_test:
        autotest()
        return
    try:
        taux = nombre(args.taux, "taux actualisation", 0, 1)
        lignes = lire_csv(args.csv)
        annuelles = modele(lignes, args.prix, args.extraction, args.volume, args.variable,
                           args.fixe, args.bfr_min, args.bfr_part, args.interet)
        flux = [r["flux_projet_DT"] for r in annuelles]
        tri = tri_conventionnel(flux)
        creux = min(annuelles, key=lambda r: r["cumul_apres_dette_DT"])
        rapport = {
            "statut": "Simulation pédagogique ; inflation et fiscalité nulles ; BFR liquidé en fin d'horizon",
            "VAN_projet_DT": round(van(taux, flux), 2),
            "TRI_projet_pct": None if tri is None else round(tri * 100, 6),
            "TRI_portee": "Un changement de signe ; recherche entre -99 % et 102300 %, sinon null",
            "annee_creux_tresorerie": creux["annee"],
            "apports_minimaux_DT_echeances_annuelles": round(max(0, -creux["cumul_apres_dette_DT"]), 2),
            "machine_cas_distinct": {k: None if v is None else round(v, 2) for k, v in cout_machine().items()},
        }
        if args.detail:
            rapport["annees"] = [{k: round(v, 6) for k, v in r.items()} for r in annuelles]
        print(json.dumps(rapport, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"Erreur : {exc}\n")


if __name__ == "__main__":
    main()
