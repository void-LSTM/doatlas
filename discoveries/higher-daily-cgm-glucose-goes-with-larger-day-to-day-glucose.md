# Higher daily CGM glucose goes with larger day-to-day glucose differences (MODD)

[中文](higher-daily-cgm-glucose-goes-with-larger-day-to-day-glucose_zh.md) · [All discoveries](README.md)

**Axis:** Glucose regulation · **Evidence type:** Partly time-ordered association · Robust in sensitivity analyses

Adults whose continuous glucose monitoring (CGM) showed a higher hourly glucose area under the curve (AUC) or a higher daily mean glucose also had larger day-to-day glucose differences, measured as the mean of daily differences (MODD). The associations were modest (partial r 0.2418 for AUC and 0.1271 for mean glucose in the main adjusted analyses) and kept the same direction in all 15 and in 32 of 33 sensitivity analyses respectively. Exposure and outcome are both CGM summaries measured within a set window of days, so the time order is not established, and much of the link may follow from how the metrics are built.

## Key results

| Exposure → (mediators →) outcome | Contrast | Estimate [95% CI] | q | Partial r | n | Evidence type | Robust in sensitivity analyses |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Daily CGM hourly glucose area under the curve → CGM mean of daily glucose differences | 110 vs 100 mg·h/dL | 2.152 [1.653, 2.652] | 2.566e-9 | 0.2418 | 1233 | Partly time-ordered association | ✓ |
| Daily CGM glucose → CGM mean of daily glucose differences | 110 vs 100 mg/dL | 1.605 [1.035, 2.175] | 1.872e-6 | 0.1271 | 1887 | Partly time-ordered association | ✓ |

Each row is one tested question with its main estimate. All results are adjusted associations in observational data. Time-ordered designs strengthen the evidence but do not prove causation.

Supporting analyses:

- Hourly glucose AUC and MODD, main adjusted analysis (exposure and outcome measured within a set window of days; covariates included HbA1c): a difference of 2.152 mg/dL in MODD (95% CI 1.653 to 2.652) per fixed step in hourly AUC; partial r 0.2418 (95% CI 0.188 to 0.2935); q 2.566e-9; n 1233.
- A second adjusted analysis of the same question, with a different covariate set, gave a difference of 2.382 (95% CI 1.105 to 3.659); partial r 0.1185; q 0.004159; n 1027. It analysed overlapping participants, so it shows consistency across model specifications, not replication.
- The initial screen (minimally adjusted), which was partly time-ordered (exposure measured before or on the same day as the outcome), agreed: 0.3462 per SD of hourly AUC (95% CI 0.2884 to 0.4039); partial r 0.1209; n 9305.
- For AUC and MODD, all 15 sensitivity analyses had the same direction and none was significant in the opposite direction. With core covariates only: partial r 0.2343, n 4443. In the same sample without HbA1c adjustment: partial r 0.2451. In an alternative formulation of the same question: partial r 0.3174.
- Daily mean glucose and MODD, main adjusted analysis: a difference of 1.605 mg/dL in MODD (95% CI 1.035 to 2.175) per fixed step in mean glucose; partial r 0.1271; q 1.872e-6; n 1887. A second adjusted analysis gave 1.578 (95% CI 1.092 to 2.128; q 0.004159; partial r 0.1287; n 1836). The initial screen agreed: partial r 0.1204, n 9305.
- For mean glucose and MODD, 32 of 33 sensitivity analyses had the same direction, none was significant in the opposite direction, and one time-ordered analysis (exposure measured at least one day before the outcome) was significant in the same direction. With core covariates only: partial r 0.1191, n 9002. Restricted to the same visit: partial r 0.33, n 1120.
- Several questions in this area that were only screened were positive in the initial screen, some strongly, although each rests on a single minimally adjusted analysis (n around 9431): SD with coefficient of variation (CV) (partial r 0.4477); GRADE euglycaemia contribution with time in range (0.5253); hourly-window SD with interquartile range (IQR) (0.3444); daily glucose range with MODD (0.2094); CGM-estimated HbA1c with SD (0.1478); J-index with mean glucose (0.2085).

## How it fits the published literature

The direction agrees with published studies, and correlations among CGM summary metrics are well documented. In adults without diabetes, variability indices including MODD correlate positively with one another (Hill 2011); MODD and other spread indices track total SD (Rodbard 2009); and in a general population, higher fasting glucose goes with higher variability indices, including MODD (Gude 2017). Studies in diabetes found heavy redundancy among variability indices (Fabris 2014), blocks of strongly intercorrelated CGM metrics (Montaser 2022) and near-collinear level metrics such as time in range and mean glucose (Beck 2019); in adults without diabetes, CV and time in range were strongly inversely correlated (Bermingham 2023, ZOE PREDICT). Several relations follow from definitions: CV is SD divided by the mean (Monnier 2017), and the GRADE euglycaemia share tracks time in range. Earlier Human Phenotype Project work (Keshet 2023) computed the same CGM metrics in the same cohort.

Closest published studies:

- Hill NR (2011), *Diabetes Technol Ther*: Cross-sectional CGM reference-range study with correlations among variability indices; n 70; direction: positive. [PMID 21714681](https://pubmed.ncbi.nlm.nih.gov/21714681/)
- Rodbard D (2009), *Diabetes Technol Ther*: Methods paper with an empirical correlation analysis of variability indices; n 85; direction: positive. [PMID 19764834](https://pubmed.ncbi.nlm.nih.gov/19764834/)
- Rodbard D (2009), *Diabetes Technol Ther*: Methodological review of CGM data interpretation; n not applicable (review); direction: positive. [PMID 19469679](https://pubmed.ncbi.nlm.nih.gov/19469679/)
- Beck RW (2019), *J Diabetes Sci Technol*: Pooled secondary analysis of 4 randomised trials; n 545; direction: inverse. [PMID 30636519](https://pubmed.ncbi.nlm.nih.gov/30636519/)
- Montaser E (2022), *Diabetes Technol Ther*: Correlation and principal component analysis of CGM metrics; n 790 (75,563 two-week profiles); direction: positive. [PMID 35714355](https://pubmed.ncbi.nlm.nih.gov/35714355/)
- Fabris C (2014), *Diabetes Technol Ther*: Sparse principal component analysis of 25 variability indices; n 33; direction: not reported. [PMID 24956070](https://pubmed.ncbi.nlm.nih.gov/24956070/)
- Bermingham KM (2023), *Research Square (preprint; later Nat Commun 2026, PMID 41896538)*: Cross-sectional analysis of the ZOE PREDICT 1-3 cohorts; n 4,135 with CGM (correlations in PREDICT 1, n 807); direction: inverse. [PMID 37961419](https://pubmed.ncbi.nlm.nih.gov/37961419/)
- Gude F (2017), *J Diabetes Sci Technol*: Cross-sectional population-based CGM study (AEGIS); n 622; direction: positive. [PMID 28317402](https://pubmed.ncbi.nlm.nih.gov/28317402/)
- Monnier L (2017), *Diabetes Care*: Cross-sectional CGM study of CV and hypoglycaemia; n 376; direction: positive. [PMID 28039172](https://pubmed.ncbi.nlm.nih.gov/28039172/)

## What it may mean medically

This is mainly a result about how CGM metrics are built, not a new biological finding. In a cohort of middle-aged adults mostly without diabetes, people with higher average glucose also had glucose profiles that were less alike from one day to the next. Glucose level and day-to-day variability are therefore not independent: absolute variability indices such as MODD and SD should be read alongside mean glucose, or scaled to it as CV is. Reporting many overlapping CGM metrics adds little information. The data do not show that lowering average glucose would reduce day-to-day variability.

## Possible mechanisms (hypotheses)

- Measurement structure: glucose has a physiological floor, so its spread tends to grow with its mean. Any absolute variability index, including SD, IQR, range and MODD, then rises with mean glucose even without a separate biological process.
- Insulin sensitivity and beta-cell function: impaired insulin sensitivity or reduced beta-cell function raises average glucose and also produces larger post-meal excursions whose size depends more on what was eaten, which makes days less alike.
- Diet and behaviour: higher and more irregular carbohydrate intake, and day-to-day differences in meal timing, sleep and activity, could raise mean glucose and between-day differences together.
- Sensor error: measurement error that grows with glucose level could inflate between-day differences at higher readings.

## Caveats

- Much of the association is structural. All the metrics are summaries of CGM glucose, and many pairs are linked by definition: CV is SD divided by the mean; IQR, median absolute deviation, range, SD and MODD all measure spread; and the GRADE euglycaemia share tracks time in range. Mathematical coupling between metric definitions inflates correlations, so strong statistics do not imply a distinct biological link.
- The two significant questions are close to the same question asked twice: hourly glucose AUC and daily mean glucose are almost the same quantity, so they add little independent support.
- Where exposure and outcome come from overlapping recordings, shared measurement error and mathematical coupling cannot be separated from biology, and the data do not show how far the main analyses overlap in recording. The same-visit sensitivity analysis for mean glucose used a different sample (n 1120 versus 1887 in the main analysis) and gave a larger partial r (0.33 versus 0.1271), so the degree of overlap may matter.
- CGM wear duration and the number of day pairs behind MODD are not reported; if wear was short, between-day indices such as MODD would be imprecise.
- Time order is weak, and the design is observational. The adjusted analyses used measurements within a set window of days, and the initial screens were only partly time-ordered. Only the mean-glucose question has a significant same-direction time-ordered analysis, and it rests on n 15; the AUC question has none. The results are associations and do not show that one metric drives another.
- Effect sizes are modest and vary with the model: for AUC and MODD, partial r was 0.2418 in one set of analyses and 0.1185 in the other.
- Many adjusted analyses could not be estimated: 20 for the AUC question and 30 for the mean-glucose question, so the robustness checks rest on fewer analyses than were planned. One of 33 sensitivity analyses for mean glucose and MODD had the opposite sign, although it was not significant.
- The area does not point in one direction. A substantial share of the questions that were only screened are inverse relations: time below the standard (level 1) hypoglycaemia threshold was weakly and inversely related to MODD (partial r -0.05856), and the low blood glucose index (LBGI) with MODD (partial r -0.1034) and the first glucose quartile with CV (-0.1934) were also inverse. The positive label describes the two main questions, not every metric pair.
- Some questions are null. Time below the clinically significant (level 2) hypoglycaemia threshold showed no clear relation to glucose SD (partial r 0.008826, 95% CI -0.01136 to 0.02901; p 0.3915), and glucose range versus time in range gave partial r -0.008965 (95% CI -0.02915 to 0.01123).
- Only 2 of the 97 questions tested in this area met the significance, effect-size and robustness criteria; the other 95 rest on minimally adjusted initial screens. Many related metrics were tested, so picking out the strongest pairs inflates apparent support even though q is controlled within each set of analyses.
- Adjustment sets differ between the sets of analyses, and residual confounding by diet, medication or sensor wear time is possible.
- Participants who completed CGM wear with enough days to compute MODD may differ from the whole cohort.
- All analyses use overlapping HPP participants, so there is no independent replication.
- Single cohort of Israeli volunteers, middle-aged and mostly without diabetes; results may not apply to people with diabetes or to other populations.

<a id="next-studies"></a>

## Next studies

- Independent replication in CGM cohorts without diabetes (the Framingham Heart Study CGM substudy, ZOE PREDICT, AEGIS, AI-READI and the Jaeb healthy non-diabetic dataset): recompute mean glucose against MODD and the other correlations among CGM metrics.
- Test whether the association goes beyond scaling: model MODD divided by mean glucose, or log-transformed MODD, against mean glucose, and test whether MODD adds information beyond SD and mean glucose for predicting HbA1c change or new dysglycaemia.
- Within-person analysis of repeat CGM wears at HPP follow-up visits: test whether a change in mean glucose tracks a change in MODD, which reduces confounding between people.
- Use HPP meal logs to test whether day-to-day differences in carbohydrate intake and meal timing account for the link between mean glucose and MODD.
- Controlled-feeding crossover with identical meals on consecutive days, to test whether between-day differences fall even when mean glucose is held constant, separating dietary from physiological sources of variability.
- Report CGM wear duration and the number of day pairs per participant, and test whether the link between mean glucose and MODD changes with longer wear.
- Estimate genetic correlations between CGM traits from published CGM GWAS; Mendelian randomization between metrics of the same construct is not informative.

**Candidate replication cohorts**

- **Framingham Heart Study**: Its CGM substudy (Dexcom G6 Pro, about 1,356 adults without diabetes; Bakhshi 2026, Diabetes Care) allows recomputing the correlations among MODD, CV, SD, IQR, GRADE and time in range.
- **ZOE PREDICT and AEGIS**: ZOE PREDICT 1-3 (about 4,000 adults without diabetes with CGM) and the AEGIS general-population CGM cohort in Spain (622 adults) offer independent populations in which mean glucose against MODD can be tested.
- **AI-READI and Jaeb datasets**: Public CGM datasets, AI-READI (Dexcom G7, people with and without type 2 diabetes), the Jaeb Center healthy non-diabetic dataset (Shah 2019) and Jaeb type 1 diabetes trial datasets, allow the metric correlations to be recomputed independently.
- **Genetic correlation (CGM GWAS)**: Published GWAS of CGM traits (for example Yu 2026, Cell Discovery) allow genetic correlation analysis between CGM metrics; Mendelian randomization is not meaningful for metrics of the same construct.

**Data that would settle it**: Repeated CGM wears in the same people, testing whether a change in mean glucose predicts a change in MODD, together with analyses of MODD scaled to mean glucose and a controlled-feeding study with identical meals on consecutive days, would show how much of the link is physiological rather than built into the metrics.

---

Source: [DoAtlas HPP discovery results v2](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries).
