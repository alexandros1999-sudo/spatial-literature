# Spatial transcriptomics in the biomedical literature

Between 2018 and 2025, did mentions of spatial transcriptomics outpace overall growth in the literature? How often did the same records mention single-cell RNA sequencing?

![Normalised publication counts for two methods](results/trend.svg)

In 2018, 11 of 1,173,536 records matched the spatial phrase, about **9 per million**. In 2025, 1,731 of 1,671,537 matched, about **1,036 per million**. The expansion remains visible after adjusting for the size of the annual publication pool. In 2025, 494 of the 1,731 matches (28.5%) also mentioned single-cell RNA sequencing.

## Reproduce the snapshot offline

Use Python 3.12. Run `python report.py` and `python -m unittest -v` from the project root. The code uses the standard library. Inspect [counts.csv](counts.csv) for source counts or [rates.csv](results/rates.csv) for normalised results.

## Refresh against Europe PMC

Run `python trends.py` to replace counts.csv with fresh totals and then rerun report.py. The script issues four queries for each year using the [Europe PMC REST API](https://europepmc.org/RestfulWebService). It reads hitCount directly, without downloading full papers. The committed snapshot was collected on 14 December 2026. Index updates can revise counts.

For 2025 the denominator is `SRC:MED AND PUB_YEAR:2025`. The three numerator queries append the following filters individually.

- `TITLE_ABS:"spatial transcriptomics"`
- `TITLE_ABS:"single-cell RNA sequencing"`
- Both filters joined by AND.

Divide each topic count by the annual denominator and multiply by one million. Divide the intersection by the spatial count for the overlap percentage. The two topic counts overlap, so adding them would count some papers twice.

## Limits

This is a phrase-based bibliometric analysis. Punctuation, alternative terminology and abbreviations such as scRNA-seq affect recall. A mention can be in a review, background paragraph or methods section. The results describe language in indexed records and cannot establish experimental adoption, quality or clinical impact. The final year is 2025 to avoid comparing a partial 2026 with complete years.
