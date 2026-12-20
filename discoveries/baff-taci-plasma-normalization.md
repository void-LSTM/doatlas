# The BAFF–TACI correlation changes sign after plasma assay normalization

[中文](baff-taci-plasma-normalization_zh.md) · [Daily discoveries](README.md)

**Day 43 · Plasma proteomics**

In the same 500 HELIOS plasma samples, DoAtlas found that the rank correlation between BAFF and TACI assay signals changed from +0.47 before ANML normalization to −0.21 afterward. Accounting for the shared scaling factor gave estimates of −0.15 and −0.16.

## Why can the same pair change sign?

SomaScan applies adaptive normalization by maximum likelihood (ANML) using a scaling factor that varies by sample. BAFF and TACI share that factor because they belong to the same dilution group. For each version, DoAtlas removed the linear association of each signal’s rank with the factor’s rank and correlated the residuals.

Even two aptamers designed to measure the same protein, CCDC134, showed a sign change, from +0.52 to −0.11.

Both versions use the same specimens and scaling factor, so close agreement after adjustment is largely expected mathematically. The comparison shows how processing can change the sign of a network link. Assessing TACI activity requires separate functional evidence.

[Bahai et al. (Figure 5)](https://doi.org/10.1186/s13059-026-04246-0) described the wider effects of normalization on protein measurements. DoAtlas calculated these rank and partial rank correlations using the [HELIOS data published by Bahai et al.](https://doi.org/10.5281/zenodo.21811302) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
