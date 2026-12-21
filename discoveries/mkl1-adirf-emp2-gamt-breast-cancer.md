# DoAtlas identifies a three-gene module associated with MKL1 activity in breast cancer

[中文](mkl1-adirf-emp2-gamt-breast-cancer_zh.md) · [Daily discoveries](README.md)

**Day 43 · Breast cancer** · **Evidence type** Observational and cell-line evidence

DoAtlas found positive pairwise correlations among ADIRF, EMP2 and GAMT expression in three breast tumour datasets. In MCF7 breast cancer cells expressing constitutively active MKL1, RNA levels for all three genes were 52–70% lower and ribosome footprint signals were 62–88% lower across comparisons with two controls.

## Key results

Column headings give the GEO series and sample size. Entries are adjusted partial correlations between gene expression levels.

| Gene pair | GSE20685 · 327 | GSE2034 · 286 | GSE3494 · 251 | Largest nominal P |
| --- | ---: | ---: | ---: | ---: |
| ADIRF · EMP2 | 0.381 | 0.374 | 0.412 | 1.23e-10 |
| EMP2 · GAMT | 0.343 | 0.337 | 0.377 | 8.38e-09 |
| ADIRF · GAMT | 0.409 | 0.385 | 0.383 | 6.8e-10 |

All three series used eight expression scores for adjustment. The nominal probabilities refer to individual correlations and do not account for prior network selection.

### Constitutively active MKL1 cells versus two controls

| Gene | RNA vs vector | Footprints vs vector | RNA vs ΔC301 | Footprints vs ΔC301 |
| --- | ---: | ---: | ---: | ---: |
| ADIRF | −62.5% | −73.7% | −51.7% | −76.6% |
| EMP2 | −63.0% | −62.5% | −58.4% | −64.9% |
| GAMT | −70.1% | −88.0% | −52.2% | −74.1% |

Both comparisons use the same MKL1 ΔN200 cell model. Changes come from supplementary tables 22 and 23 of the published study. Ribosome footprints measure fragments of RNA occupied by ribosomes. They do not measure cell-surface protein.

### Pathological complete response after neoadjuvant chemotherapy

| Neoadjuvant series | pCR / analysed | Adjusted OR [95% CI] | Nominal P |
| --- | ---: | ---: | ---: |
| [GSE25066](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE25066) | 98 / 482 | 0.64 [0.47, 0.86] | 0.00366 |
| [GSE32646](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE32646) | 27 / 115 | 0.49 [0.26, 0.91] | 0.0231 |
| [GSE41998](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE41998) | 69 / 253 | 0.82 [0.55, 1.22] | 0.318 |

The score averages standardised expression of the three genes and is rescaled within each series. Odds ratios refer to one standard deviation higher score. The first two models adjusted for age, oestrogen receptor status and stage. The third used age, receptor status, tumour size and treatment arm. The primary analysis gave Holm-adjusted P = 0.040 across 12 comparisons. The other two series were exploratory.

## What is new

The three genes tracked together in breast tumours and decreased together in cells with constitutively active MKL1. Higher pretreatment scores were associated with lower estimated odds of pathological complete response in all three chemotherapy series.

## How it fits the published literature

Earlier work reported [MKL1-associated expression changes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368990/) and tested [EMP2 antibodies in breast cancer models](https://pmc.ncbi.nlm.nih.gov/articles/PMC4034757/). This analysis connects the joint expression pattern with pathological response after chemotherapy.

## Clinical impact

A key question in developing EMP2-targeted antibodies is how much of the target is available for binding on the tumour cell surface. This finding suggests testing whether changes in MKL1 activity are accompanied by changes in cell-surface EMP2 abundance and antibody sensitivity in breast cancer models.

Antibodies need access to EMP2 on the tumour cell surface. If target availability changes with cell state, a single biopsy may not capture later changes. Comparing biopsies before treatment and at progression could show whether the target needs reassessment. These chemotherapy cohorts did not test an EMP2 antibody.

## Possible mechanisms (hypotheses)

The three genes may reflect a shared state of differentiation or proliferation associated with MKL1 activity. Direct regulation and changes in membrane protein remain hypotheses.

## Caveats

After adjustment for proliferation, luminal and basal expression markers in the primary series, the OR was 0.89 [0.62, 1.29]. The interval in the third series also included 1. Added value beyond subtype remains uncertain. These results cannot guide a choice of chemotherapy.

## Next studies

Within a single breast cancer subtype, compare surface EMP2, antibody binding and drug response. Then test whether the three-gene score improves predictions in an independent patient cohort.

**Sources**

[GSE20685](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE20685) · [GSE2034](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE2034) · [GSE3494](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3494) · [MCF7 cell study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7368990/) · [EMP2 antibody study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11048488/)
