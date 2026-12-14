"""Rebuild the publication trend from a local Europe PMC snapshot."""
from pathlib import Path
import csv
import math


def summarise(row):
    year, total, spatial, single, both = map(int, row)
    if not (0 <= both <= min(spatial, single) and spatial + single - both <= total and total > 0):
        raise ValueError(f"Inconsistent counts in {year}")
    return year, spatial * 1e6 / total, single * 1e6 / total, 100 * both / spatial if spatial else None


def plot(rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 910 445" width="910" height="445">',
           '<rect width="910" height="445" fill="#fff"/>',
           '<g font-family="sans-serif" fill="#16334a">',
           '<text x="32" y="39" font-size="23" font-weight="bold">How often do abstracts or titles name these methods?</text>',
           '<text x="32" y="70" font-size="15">Matching records per million MED records in Europe PMC</text>']
    for j, (label, color) in enumerate([("Spatial transcriptomics", "#00796b"),
                                           ("Single-cell RNA sequencing", "#345b86")], 1):
        left = 72 + (j - 1)*440
        top = max(500, math.ceil(max(row[j] for row in rows)/500)*500)
        svg.append(f'<text x="{left}" y="120" font-size="18" fill="{color}" font-weight="bold">{label}</text>')
        for tick in (0, top/2, top):
            y = 355 - 200*tick/top
            svg.append(f'<path d="M{left} {y}h344" stroke="#cedce5"/>')
            svg.append(f'<text x="{left-7}" y="{y+5}" font-size="13" text-anchor="end">{tick:g}</text>')
        for i, row in enumerate(rows):
            x = left + i*43 + 6
            h = row[j]*200/top
            svg.append(f'<rect x="{x}" y="{355-h}" height="{h}" width="31" fill="{color}"/>')
            svg.append(f'<text x="{x+15}" y="378" text-anchor="middle" font-size="12">{row[0]}</text>')
            svg.append(f'<text x="{x+15}" y="{349-h}" text-anchor="middle" font-size="12">{row[j]:.0f}</text>')
    svg.append('<text x="32" y="420" font-size="13">The panels use different scales. A record can match both phrases.</text></g></svg>')
    return "\n".join(svg)


def main():
    with open("counts.csv", newline="") as f:
        reader = csv.reader(f)
        next(reader)
        rows = [summarise(row) for row in reader]
    if [r[0] for r in rows] != list(range(2018, 2026)):
        raise ValueError("Expected one row per year from 2018 to 2025")
    out = Path("results")
    out.mkdir(exist_ok=True)
    with (out / "rates.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "spatial_per_million", "single_cell_per_million", "spatial_also_single_pct"])
        w.writerows(rows)
    (out / "trend.svg").write_text(plot(rows), encoding="utf-8")


if __name__ == "__main__":
    main()
