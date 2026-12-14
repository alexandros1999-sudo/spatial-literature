"""Fetch aggregate publication counts without storing titles or abstracts."""
import csv
import json
from pathlib import Path
from time import sleep
from urllib.parse import urlencode
from urllib.request import urlopen

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
TERMS = {"spatial": 'TITLE_ABS:"spatial transcriptomics"',
         "single_cell": 'TITLE_ABS:"single-cell RNA sequencing"'}


def count(query):
    params = urlencode(dict(query=query, format="json", pageSize=1))
    for attempt in range(3):
        try:
            with urlopen(API + "?" + params, timeout=65) as response:
                result = json.load(response)
            return int(result["hitCount"])
        except (OSError, KeyError, ValueError):
            if attempt == 2:
                raise
            sleep(2 ** attempt)


def collect(year):
    base = f"SRC:MED AND PUB_YEAR:{year}"
    spatial, single = TERMS.values()
    queries = [base, f"{base} AND {spatial}", f"{base} AND {single}",
               f"{base} AND {spatial} AND {single}"]
    return [year] + [count(q) for q in queries]


def refresh():
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(collect, range(2018, 2026)))
    with Path("counts.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["year", "total", "spatial", "single_cell", "both"])
        writer.writerows(rows)


if __name__ == "__main__":
    refresh()
