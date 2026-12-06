#!/usr/bin/env python3
"""Exercice A05, valeurs fictives : bilan journalier, DU, pertes de charge.

Aucune bibliothèque externe. Le modèle est un réservoir homogène, sans remontée
capillaire, sans stress admis et sans représentation spatiale du bulbe humide.
Une météo en entrée n'est pas une prévision. Ne pilote pas une installation.
"""
import argparse
import csv
import math
from pathlib import Path


def finite_number(value, name, minimum=0.0, maximum=None):
    number = float(value)
    if not math.isfinite(number) or number < minimum:
        raise ValueError(f"{name}: valeur finie >= {minimum} attendue")
    if maximum is not None and number > maximum:
        raise ValueError(f"{name}: valeur <= {maximum} attendue")
    return number


def available_water(theta_fc, theta_wp, depth_m, stones):
    fc = finite_number(theta_fc, "theta_fc", 0, 1)
    wp = finite_number(theta_wp, "theta_wp", 0, 1)
    depth = finite_number(depth_m, "depth_m", 0.000001)
    stones = finite_number(stones, "stones", 0, 0.999999)
    if fc <= wp:
        raise ValueError("theta_fc doit dépasser theta_wp")
    return 1000 * (fc - wp) * depth * (1 - stones)


def balance(weather, *, taw=81.0, p=0.45, initial_depletion=25.0,
            target=20.0, maximum_net=8.0, kc=0.65, infiltration=0.8,
            efficiency=0.9):
    taw = finite_number(taw, "TAW", 0.000001)
    p = finite_number(p, "p", 0.000001, 1)
    depletion = finite_number(initial_depletion, "déficit initial", 0, taw)
    target = finite_number(target, "déficit cible", 0, p * taw)
    maximum_net = finite_number(maximum_net, "apport maximal net", 0.000001)
    kc = finite_number(kc, "Kc", 0)
    infiltration = finite_number(infiltration, "fraction infiltrée", 0, 1)
    efficiency = finite_number(efficiency, "efficience", 0.000001, 1)
    rows = []
    previous_day = 0
    for item in weather:
        day = int(item["jour"])
        if str(day) != str(item["jour"]).strip() or day != previous_day + 1:
            raise ValueError("jours entiers consécutifs, commençant par 1, requis")
        previous_day = day
        eto = finite_number(item["eto_mm"], "ET0")
        rain = finite_number(item["pluie_mm"], "pluie")
        initial = depletion
        infiltrated = rain * infiltration
        drainage = max(0.0, infiltrated - depletion)
        depletion = max(0.0, depletion - infiltrated)
        etc = eto * kc
        irrigation = 0.0
        if depletion + etc > p * taw:
            irrigation = min(maximum_net, max(0.0, depletion - target))
        depletion = depletion - irrigation + etc
        if depletion > p * taw + 1e-9:
            raise ValueError(f"J{day}: capacité insuffisante; le modèle sans stress n'est plus valable")
        residual = (taw - depletion) - (taw - initial) - infiltrated - irrigation + etc + drainage
        if abs(residual) > 1e-8:
            raise ArithmeticError("Le bilan de masse ne ferme pas")
        rows.append(dict(jour=day, eto_mm=eto, pluie_mm=rain,
                         pluie_infiltre_mm=infiltrated, deficit_debut_mm=initial,
                         etc_mm=etc, irrigation_nette_mm=irrigation,
                         irrigation_brute_mm=irrigation / efficiency,
                         drainage_mm=drainage, deficit_fin_mm=depletion))
    if not rows:
        raise ValueError("météo vide")
    return rows


def distribution_uniformity(flows):
    values = sorted(finite_number(x, "débit") for x in flows)
    if not values or len(values) % 4:
        raise ValueError("échantillon non vide avec effectif multiple de quatre requis")
    mean = sum(values) / len(values)
    if mean == 0:
        raise ValueError("débit moyen nul")
    low = sum(values[:len(values) // 4]) / (len(values) // 4)
    return mean, low, 100 * low / mean


def friction(flow_m3_h, length_m, diameter_m, darcy_f=0.025):
    flow = finite_number(flow_m3_h, "débit") / 3600
    length = finite_number(length_m, "longueur")
    diameter = finite_number(diameter_m, "diamètre intérieur", 0.000001)
    factor = finite_number(darcy_f, "facteur Darcy", 0.000001)
    velocity = flow / (math.pi * diameter ** 2 / 4)
    return factor * length / diameter * velocity ** 2 / (2 * 9.81), velocity


def main():
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--meteo", type=Path, default=root / "donnees/A05-meteo.csv")
    parser.add_argument("--sortie", type=Path, help="CSV facultatif du bilan; fichier existant refusé")
    args = parser.parse_args()
    try:
        with args.meteo.open(encoding="utf-8", newline="") as handle:
            weather = list(csv.DictReader(handle))
        taw = available_water(0.28, 0.13, 0.6, 0.1)
        rows = balance(weather, taw=taw)
        fields = list(rows[0])
        if args.sortie:
            with args.sortie.open("x", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows({k: round(v, 6) for k, v in row.items()} for row in rows)
        print("DONNEES FICTIVES / أرقام للتعلّم فقط")
        print(f"TAW={taw:.3f} mm; RAW={0.45*taw:.3f} mm")
        for row in rows:
            print(f"J{row['jour']:02d} ETc={row['etc_mm']:.3f}; I_net={row['irrigation_nette_mm']:.3f}; "
                  f"drainage={row['drainage_mm']:.3f}; déficit_fin={row['deficit_fin_mm']:.3f} mm")
        for key in ("pluie_infiltre_mm", "etc_mm", "irrigation_nette_mm", "irrigation_brute_mm", "drainage_mm"):
            print(f"Somme {key}: {sum(r[key] for r in rows):.6f}")
        head_loss, velocity = friction(25.6, 400, 0.09)
        local = 3 * velocity ** 2 / (2 * 9.81)
        head = 25 + 8 + 12 + 5 + 3 + head_loss + local
        power_kw = 1000 * 9.81 * (25.6 / 3600) * head / 0.62 / 1000
        print(f"Hydraulique: v={velocity:.6f} m/s; hf={head_loss:.6f} m; local={local:.6f} m; HMT={head:.6f} m; électrique={power_kw:.6f} kW")
        with (root / "donnees/A05-goutteurs.csv").open(encoding="utf-8", newline="") as handle:
            emitters = list(csv.DictReader(handle))
        for column in ("debit_avant_L_h", "debit_apres_L_h"):
            mean, low, du = distribution_uniformity([r[column] for r in emitters])
            print(f"{column}: moyenne={mean:.6f}; quart bas={low:.6f} L/h; DU={du:.6f}%")
    except (ValueError, KeyError, OSError, ArithmeticError) as error:
        parser.exit(2, f"Erreur: {error}\n")


if __name__ == "__main__":
    main()
