# E2F1 and E2F3 respond in opposite directions in a candidate ASCL2 regulatory network in colorectal cancer

[中文](ascl2-e2f1-e2f3-colorectal-cancer_zh.md) · [Daily discoveries](README.md)

**Day 45 · Colorectal cancer** · **Evidence type** Tumour expression and cell-line perturbation

DoAtlas found positive pairwise correlations among ASCL2, E2F1 and ANKRD16 expression in five colorectal tumour datasets. Two perturbations of the ASCL2–WiNTRLINC1 feedback loop in the human colon cancer cell line LS174T showed the same split response. Compared with their respective controls, E2F1 RNA levels fell by 45–53%, while those of its family member E2F3 rose by 22–39%.

## Key results

Column headings give the GEO series and sample size. Entries are adjusted partial correlations between gene expression levels.

| Gene pair | GSE14333 · 290 | GSE39582 · 565 | GSE87211 · 202 | GSE17536 · 177 | GSE33113 · 89 | Extension Holm P |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ANKRD16 · ASCL2 | 0.400 | 0.369 | 0.419 | 0.460 | 0.280 | 0.562 |
| ANKRD16 · E2F1 | 0.337 | 0.327 | 0.550 | 0.343 | 0.304 | 0.294 |
| ASCL2 · E2F1 | 0.375 | 0.292 | 0.399 | 0.367 | 0.357 | 0.0609 |

The first series used clinical and sample covariates. The other four also included seven cell and proliferation scores. The last column applies Holm correction across 58 pairs to the larger two-sided P value from the last two series.

### Two perturbations in one cell line

| RNA measure | A vs control | B vs control |
| --- | ---: | ---: |
| ASCL2 | −82.0% | −67.2% |
| ANKRD16 | −26.9% | −24.9% |
| E2F1 | −53.4% | −45.1% |
| E2F3 | +39.3% | +21.8% |
| E2F1 / E2F3 | −66.8% | −55.0% |

Each comparison included two control and two induced libraries. Percent changes use the published normalised RNA means. The last row compares mean within-library ratios. The file and metadata labels disagree on target identity, so the contrasts are labelled A and B.

## What is new

ASCL2, E2F1 and ANKRD16 tracked together in tumours. E2F1 and E2F3 moved in opposite directions in the cell model, with the E2F1 / E2F3 ratio falling by 66.8% and 55.0% in the two comparisons.

## How it fits the published literature

Earlier work established the [ASCL2–WiNTRLINC1 feedback loop](https://pubmed.ncbi.nlm.nih.gov/27292638/). This analysis highlights the divergent E2F response alongside the tumour co-expression pattern.

## Clinical impact

In colorectal cancer drug studies, a single score for the E2F family could mask opposing molecular responses. Measuring E2F1 and E2F3 separately in paired biopsies before and after treatment would allow researchers to test whether these changes track patient response.

For example, if E2F1 falls while E2F3 rises after drug exposure, a combined score may change very little. Separate measurements could be compared with imaging and surgical pathology to test whether the split response tracks drug activity.

## Possible mechanisms (hypotheses)

A shift in the cell-cycle distribution or separate upstream signals could explain the pattern. The measurements cannot distinguish direct regulation from an indirect response.

## Caveats

Both perturbations used one cell line. Adjusted P values for all three tissue pairs exceeded 0.05 in the extension. In 453 stage II–III cases from GSE39582, the adjusted hazard ratio for recurrence was 0.91 [0.76, 1.08] for the baseline ASCL2, E2F1 and ANKRD16 score. The score is the rescaled mean of standardised gene expression. Hazard ratios are per standard deviation adjusted for age, sex and stage. Brackets show 95% confidence intervals. There were 136 recorded events.

## Next studies

Repeat the comparison in other colorectal models with an inducer-only control, distinguish E2F3 transcripts and evaluate paired samples before and after treatment.

**Tumour tissue datasets**

[GSE14333](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE14333) · [GSE39582](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39582) · [GSE87211](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE87211) · [GSE17536](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE17536) · [GSE33113](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE33113)

**LS174T**

[GSE69036](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE69036) · [ASCL2–WiNTRLINC1 feedback loop](https://pubmed.ncbi.nlm.nih.gov/27292638/)
