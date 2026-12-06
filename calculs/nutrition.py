#!/usr/bin/env python3
"""A06 : budget pédagogique fictif, sans recommandation agronomique automatique."""
import argparse
import csv
import math
from pathlib import Path


def number(value, name, minimum=0, maximum=None):
    value = float(value)
    if not math.isfinite(value) or value < minimum or (maximum is not None and value > maximum):
        raise ValueError(f"{name}: valeur hors domaine")
    return value


def soil_nitrogen(rows):
    total = 0.0
    previous_end = 0.0
    for row in rows:
        start = number(row["debut_m"], "début")
        end = number(row["fin_m"], "fin")
        if abs(start - previous_end) > 1e-8 or end <= start:
            raise ValueError("Couches consécutives depuis 0 m et épaisseur positive requises")
        previous_end = end
        density = number(row["masse_volumique_terre_fine_t_m3"], "masse volumique", 0.000001)
        stones = number(row["fraction_cailloux"], "cailloux", 0, 0.999999)
        concentration = number(row["NO3_N_mg_kg"], "NO3-N")
        fine_soil_kg = 10000 * (end - start) * density * 1000 * (1 - stones)
        total += fine_soil_kg * concentration / 1e6
    if previous_end == 0:
        raise ValueError("Profil vide")
    return total


def biomass_elements(rows):
    totals = {element: 0.0 for element in ("N", "P", "K")}
    if not rows:
        raise ValueError("Table de biomasse vide")
    for row in rows:
        dry = number(row["masse_fraiche_kg_ha"], "biomasse") * number(row["fraction_matiere_seche"], "fraction MS", 0, 1)
        for element in totals:
            totals[element] += dry * number(row[f"{element}_pct_MS"], element, 0, 100) / 100
    return totals


def required_fertilizer(demand, credits, recovery):
    demand = number(demand, "demande")
    credits = [number(value, "crédit") for value in credits]
    recovery = number(recovery, "récupération", 0.000001, 1)
    return max(0, demand - sum(credits)) / recovery


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recolte-kg-ha", type=float, default=6000)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        harvest = number(args.recolte_kg_ha, "récolte")
        with (root / "donnees/A06-sol.csv").open(encoding="utf-8", newline="") as handle:
            inventory = soil_nitrogen(list(csv.DictReader(handle)))
        with (root / "donnees/A06-biomasse.csv").open(encoding="utf-8", newline="") as handle:
            biomass = list(csv.DictReader(handle))
        for row in biomass:
            if row["compartiment"] == "fruits_exportes":
                row["masse_fraiche_kg_ha"] = harvest
        totals = biomass_elements(biomass)
        soil_credit = inventory * 0.25
        mineralization = 6.0
        irrigation_n = 12.4 * 14 / 62 * 2000 / 1000
        water_credit = irrigation_n * 0.80
        compost_n = 2000 * 0.60 * 0.015
        compost_credit = compost_n * 0.05
        credits = [soil_credit, mineralization, water_credit, compost_credit]
        fertilizer = required_fertilizer(totals["N"], credits, 0.65)
        print("FICTIF / متخيّل — le programme calcule; il ne prescrit aucun apport.")
        print(f"Stock NO3-N du sol: {inventory:.6f} kg N/ha")
        print(f"Demande comptable N/P/K: {totals}")
        print(f"N eau entrant={irrigation_n:.6f}; N total compost={compost_n:.6f} kg/ha")
        print(f"Crédits sol/minéralisation/eau/compost: {credits}; somme={sum(credits):.6f} kg N/ha")
        print(f"Solde N absorbé={max(0, totals['N'] - sum(credits)):.6f}; apport N conditionnel={fertilizer:.6f} kg/ha")
        print(f"Produit fictif à 20% N={fertilizer/0.20:.6f} kg/ha")
        print(f"Après 12 kg N/ha déjà apportés, reste conditionnel={max(0, fertilizer-12):.6f} kg N/ha")
        low = required_fertilizer(totals["N"], [inventory * 0.40, 10, water_credit, compost_n * 0.10], 0.65)
        high = required_fertilizer(totals["N"], [inventory * 0.15, 2, water_credit, 0], 0.65)
        print(f"Sensibilité des hypothèses: {low:.6f} à {high:.6f} kg N/ha")
        print(f"Exports/stockage comptables équivalents: P2O5={totals['P']*2.2919:.6f}; K2O={totals['K']*1.2046:.6f} kg/ha; ce ne sont pas des doses d'engrais.")
    except (ValueError, KeyError, OSError) as error:
        parser.exit(2, f"Erreur: {error}\n")


if __name__ == "__main__":
    main()
