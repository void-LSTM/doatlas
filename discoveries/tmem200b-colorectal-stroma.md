# DoAtlas identifies a four-gene TMEM200B co-expression module in colorectal cancer stroma

[中文](tmem200b-colorectal-stroma_zh.md) · [Daily discoveries](README.md)

**Day 44 · Tumour stroma** · **Evidence type** Tumour and single-cell expression associations

All six pairwise correlations among TMEM200B, PTGER3, RSPO3 and GREM2 were positive in five colorectal tumour datasets. In three single-cell datasets, all four genes showed higher aggregate expression in tumour-associated fibroblasts than in epithelial cells. These findings suggest that stromal cell composition may help explain the pattern.

## Key results

Column headings give the GEO series and sample size. Entries are adjusted partial correlations between gene expression levels.

| Gene pair | GSE14333 · 290 | GSE39582 · 565 | GSE87211 · 202 | GSE17536 · 177 | GSE33113 · 89 | Extension Holm P |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GREM2 · PTGER3 | 0.441 | 0.255 | 0.482 | 0.472 | 0.451 | 0.00156 |
| GREM2 · RSPO3 | 0.414 | 0.370 | 0.523 | 0.396 | 0.670 | 8.38e-06 |
| GREM2 · TMEM200B | 0.332 | 0.378 | 0.450 | 0.248 | 0.388 | 0.0658 |
| PTGER3 · RSPO3 | 0.434 | 0.221 | 0.382 | 0.225 | 0.402 | 0.179 |
| PTGER3 · TMEM200B | 0.529 | 0.266 | 0.440 | 0.255 | 0.431 | 0.0498 |
| RSPO3 · TMEM200B | 0.428 | 0.319 | 0.436 | 0.324 | 0.404 | 0.0114 |

The first series used clinical and sample covariates. The other four also included seven cell and proliferation scores. The last column applies Holm correction across 58 pairs to the larger two-sided P value from the last two series.

### Where TMEM200B is expressed

| Series | Fibroblasts | Epithelial cells | Fibroblast CPM | Epithelial CPM |
| --- | ---: | ---: | ---: | ---: |
| GSE178341 | 3,031 | 113,216 | 8.62 | 0.08 |
| GSE132465 | 1,501 | 17,469 | 11.39 | 0.09 |
| GSE144735 | 1,282 | 2,212 | 6.53 | 0.26 |

CPM measures TMEM200B counts per million pooled transcript counts. Fibroblasts had higher values in all 12 comparisons across four genes and three series. The counts refer to cells. The last two series come from one publication.

## What is new

All 30 correlations across six pairs and five series were positive. Four pairs met the multiplicity criterion in the two additional series. Three single-cell datasets connect the pattern to fibroblast-rich stroma.

## How it fits the published literature

Previous work linked [TMEM200B to a stage-associated colon cancer module](https://pmc.ncbi.nlm.nih.gov/articles/PMC5961473/) and described GREM2 and RSPO3 in [human colon fibroblasts](https://pmc.ncbi.nlm.nih.gov/articles/PMC9719516/). Here the focus is the specific quartet and its tissue context.

## Clinical impact

A stronger four-gene signal in a colorectal cancer biopsy may reflect a higher proportion of fibroblasts. Estimating stromal content on pathology slides would help test whether the signal adds information about recurrence risk beyond tissue composition.

Two biopsies from one tumour could give different scores if they contain different amounts of stroma. Comparing specimens with similar stromal content would help test whether the score distinguishes recurrence risk.

## Possible mechanisms (hypotheses)

A change in the number of fibroblasts could raise all four measurements together. A shared programme within a fibroblast state could also contribute. The distinction requires comparisons within the same cell type.

## Caveats

Within fibroblasts, some correlations varied in direction between studies. Among 453 stage II–III cases in GSE39582, the adjusted hazard ratio for recurrence was 1.08 [0.91, 1.28] for the four-gene score. Its value for pathological risk assessment remains uncertain. The score is the rescaled mean of standardised gene expression. Hazard ratios are per standard deviation adjusted for age, sex and stage. Brackets show 95% confidence intervals. There were 136 recorded events.

## Next studies

Compare matched regions from the same tumour using stromal fractions from pathology, gene expression within fibroblasts and recurrence follow-up.

**Tumour tissue datasets**

[GSE14333](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE14333) · [GSE39582](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39582) · [GSE87211](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE87211) · [GSE17536](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE17536) · [GSE33113](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE33113)

**Single-cell datasets and related work**

[GSE178341](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE178341) · [GSE132465](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE132465) · [GSE144735](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE144735) · [Earlier colon cancer study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5961473/)
