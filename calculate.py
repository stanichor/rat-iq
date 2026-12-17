"""Reproduce the two survey tables from published aggregates."""
import argparse
import csv
from decimal import Decimal, ROUND_HALF_UP
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "results/estimates.csv"


def nearest(x):
    return x.quantize(Decimal(1), rounding=ROUND_HALF_UP)


def calculate(row):
    iq = Decimal(row["iq"])
    adjusted = nearest(iq - (131 - 114))
    result = dict(survey=row["survey"], reported_iq=nearest(iq) if row["survey"] == "LW 2009" else iq,
                  adjusted_iq=adjusted, sat=row["sat"], sat_z="", iq_z="",
                  predicted_iq="", rounded_iq="", adjusted_sat_iq="", estimate=adjusted)
    if row["sat"]:
        sat_z = (Decimal(row["sat"]) - 1020) / 194
        iq_z = Decimal("0.80") * sat_z
        predicted = 100 + 15 * iq_z
        rounded = nearest(predicted)
        corrected = rounded - (116 - 110)
        result.update(sat_z=f"{sat_z:.8f}", iq_z=f"{iq_z:.8f}",
                      predicted_iq=f"{predicted:.8f}", rounded_iq=rounded,
                      adjusted_sat_iq=corrected, estimate=(adjusted + corrected) / 2)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    with (ROOT / "data/surveys.csv").open(newline="", encoding="utf-8") as source:
        rows = [calculate(row) for row in csv.DictReader(source)]
    buffer = StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    if args.check:
        if OUTPUT.read_text(encoding="utf-8") != buffer.getvalue():
            raise SystemExit("Recalculation differs from results/estimates.csv")
        print(f"All {len(rows)} survey rows match.")
    else:
        OUTPUT.write_text(buffer.getvalue(), encoding="utf-8")


if __name__ == "__main__":
    main()
