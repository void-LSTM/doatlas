# Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat

[中文](higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv_zh.md) · [All discoveries](README.md)

**Axis:** Metabolic–liver axis · **Evidence type:** Partly time-ordered association

In middle-aged Israeli adults, higher haemoglobin, haematocrit, platelet count and absolute neutrophil, monocyte and basophil counts each went with a higher liver attenuation coefficient on ultrasound, a marker of liver fat, and a larger mean red-cell volume (MCV) went with a lower one. All of these associations were significant after correction for multiple testing but weak, the strongest being for neutrophils (partial r 0.08222) and haemoglobin (partial r 0.07991), and the analyses were adjusted for only 2 covariates. Blood counts and ultrasound were measured within a set time window of each other, in either order, so the data do not show which came first.

## Key results

| Exposure → (mediators →) outcome | Contrast | Estimate [95% CI] | q | Partial r | n | Evidence type | Robust in sensitivity analyses |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Hemoglobin → Liver fat content (ultrasound attenuation coefficient) | Per 1 g/dL higher | 0.008948 [0.005686, 0.01221] | 4.303e-7 | 0.07991 | 4503 | Partly time-ordered association |  |
| Hematocrit → Liver fat content (ultrasound attenuation coefficient) | Per 1-unit increase | 0.003016 [0.001897, 0.004135] | 6.903e-7 | 0.07792 | 4573 | Partly time-ordered association |  |
| Absolute neutrophil count → Liver fat content (ultrasound attenuation coefficient) | Per 1-unit increase | 0.008299 [0.005199, 0.0114] | 8.321e-7 | 0.08222 | 4052 | Partly time-ordered association |  |
| Mean corpuscular volume → Liver fat content (ultrasound attenuation coefficient) | Per 1-unit increase | -0.001507 [-0.002152, -0.0008629] | 2.039e-5 | -0.06706 | 4654 | Partly time-ordered association |  |
| Platelet count → Liver fat content (ultrasound attenuation coefficient) | Per 1 10^3/µL higher | 0.0001229 [5.683e-5, 0.000189] | 9.553e-4 | 0.05525 | 4345 | Partly time-ordered association |  |
| Absolute basophil count → Liver fat content (ultrasound attenuation coefficient) | Per 1-unit increase | 0.1299 [0.03982, 0.22] | 0.01322 | 0.04141 | 4655 | Partly time-ordered association |  |
| Absolute monocyte count → Liver fat content (ultrasound attenuation coefficient) | Per 1-unit increase | 0.03024 [0.006937, 0.05353] | 0.02804 | 0.03918 | 4219 | Partly time-ordered association |  |

Each row is one tested question with its main estimate. All results are adjusted associations in observational data. Time-ordered designs strengthen the evidence but do not prove causation.

Supporting analyses:

- Haemoglobin: per g/dL higher, the liver attenuation coefficient was higher by 0.008948 (95% CI 0.005686 to 0.01221; q 4.303e-7; n 4503; partial r 0.07991).
- The initial screen of haemoglobin, which was partly time-ordered (blood count measured before or on the same day as ultrasound), gave the same direction per SD: 0.107 (95% CI 0.07486 to 0.1392; p 7.437e-11; n 6690). It largely re-analysed the same participants, so this is internal consistency, not replication.
- Haematocrit: positive association, 0.003016 per unit (95% CI 0.001897 to 0.004135; q 6.903e-7; n 4573; partial r 0.07792).
- Absolute neutrophil count: positive association, 0.008299 per unit (95% CI 0.005199 to 0.0114; q 8.321e-7; n 4052; partial r 0.08222). This was the largest partial r among these blood counts.
- Mean corpuscular volume: inverse association, -0.001507 per unit (95% CI -0.002152 to -0.0008629; q 2.039e-5; n 4654; partial r -0.06706).
- Platelet count: positive association, 0.0001229 per 10^3/uL (95% CI 5.683e-5 to 0.000189; q 9.553e-4; n 4345; partial r 0.05525).
- Absolute basophil count (0.1299, 95% CI 0.03982 to 0.22; q 0.01322) and absolute monocyte count (0.03024, 95% CI 0.006937 to 0.05353; q 0.02804) were also positively associated, significant after correction for multiple testing.
- No analysis of these blood counts gave a significant estimate in the opposite direction.

## How it fits the published literature

The direction agrees with published studies. In US adults (NHANES) with fatty liver defined by the controlled attenuation parameter (CAP), Zhu 2024 found positive associations for haemoglobin, haematocrit and neutrophil, monocyte, basophil and platelet counts, and an inverse association for MCV that did not reach significance; here the inverse MCV association was significant after correction for multiple testing. The haemoglobin association has also been reported with CAP in NHANES (Yao 2024), prospectively with ultrasound in Chinese adults (Yu 2012), prospectively in UK Biobank (Li RN 2025) and in Mendelian randomization studies (Hu 2024; Li RN 2025; Qu 2026, where only one of the methods supported it). Haematocrit was linked with fatty liver in Chinese Han adults (Li G 2012), the white-cell count with fatty liver on ultrasound in Korean adults (Lee 2010), and white-cell and platelet counts with fatty liver on ultrasound in Taiwan (Chao 2022). Genetic evidence for a causal effect is weaker: Zhu 2024 found one only for reticulocyte count, Huang 2025 found none for platelet count, and the haemoglobin effect weakened after adjustment for waist-hip ratio and type 2 diabetes (Hu 2024). This analysis adds a continuous ultrasound measure of liver fat and per-unit linear estimates for many blood-count measures in one panel. The review found no earlier work in this cohort reporting these associations, but it could not read the full text of the cohort's flagship paper (Reicher 2025), which covers both blood tests and liver ultrasound.

Closest published studies:

- Zhu N (2024), *BMC Med Genomics*: Cross-sectional (NHANES, US adults): weighted logistic regression of blood-cell indicators against CAP-defined non-alcoholic fatty liver disease (NAFLD), plus two-sample Mendelian randomization; n 4198 (1845 NAFLD); direction: mixed. [PMID 38654378](https://pubmed.ncbi.nlm.nih.gov/38654378/)
- Yao K (2024), *Prev Med Rep*: Cross-sectional (NHANES, US adults): weighted logistic regression of haemoglobin against CAP-defined NAFLD, with mediation analysis; n 6516; direction: positive. [PMID 38983448](https://pubmed.ncbi.nlm.nih.gov/38983448/)
- Qu Y (2026), *Medicine (Baltimore)*: Cross-sectional (NHANES, US adults): haemoglobin against an ultrasound-based fatty liver index, plus two-sample Mendelian randomization (FinnGen); n 6165 (observational); direction: positive. [PMID 42116409](https://pubmed.ncbi.nlm.nih.gov/42116409/)
- Li RN (2025), *Ann Hepatol*: Prospective cohort (UK Biobank): haemoglobin and red-cell count against incident NAFLD from health records, plus two-sample Mendelian randomization; n 237016 (2894 incident NAFLD); direction: positive. [PMID 39892618](https://pubmed.ncbi.nlm.nih.gov/39892618/)
- Hu B (2024), *World J Hepatol*: Two-sample and multivariable Mendelian randomization of blood-cell traits against NAFLD from health records (European ancestry); n ~779000 (outcome GWAS); direction: positive. [PMID 39221100](https://pubmed.ncbi.nlm.nih.gov/39221100/)
- Chao YL (2022), *Biomedicines*: Cross-sectional community survey (southern Taiwan): ultrasound steatosis grade against white-cell and platelet counts; n 1969; direction: positive. [PMID 35453642](https://pubmed.ncbi.nlm.nih.gov/35453642/)
- Yu C (2012), *J Hepatol*: Prospective cohort with 3-year follow-up (Chinese adults): serum haemoglobin against incident NAFLD on ultrasound; n 6944; direction: positive. [PMID 21756851](https://pubmed.ncbi.nlm.nih.gov/21756851/)
- Lee YJ (2010), *Dig Liver Dis*: Cross-sectional health check-up study (Korean adults): white-cell count against NAFLD on ultrasound; n 3681; direction: positive. [PMID 20472517](https://pubmed.ncbi.nlm.nih.gov/20472517/)
- Li G (2012), *Clin Hemorheol Microcirc*: Cross-sectional (Chinese Han adults): haematocrit against NAFLD; n 1821; direction: positive. [PMID 22240370](https://pubmed.ncbi.nlm.nih.gov/22240370/)
- Huang H (2025), *Eur J Gastroenterol Hepatol*: Two-sample and reverse Mendelian randomization of platelet indices against NAFLD and non-alcoholic steatohepatitis (NASH) (European ancestry); n GWAS summary statistics; direction: null. [PMID 40631492](https://pubmed.ncbi.nlm.nih.gov/40631492/)

## What it may mean medically

Several routine blood-count measures track slightly with liver fat. Red-cell mass (haemoglobin, haematocrit), the absolute neutrophil, monocyte and basophil counts and the platelet count go up with liver fat, while red-cell size (MCV) goes down. The total white-cell count gave no estimate, so a general white-cell association is not shown. Each effect is small and explains only a very small share of the variation in liver fat, so a blood count cannot stand in for liver imaging. The pattern fits the view that fatty liver sits within a wider metabolic and low-grade inflammatory state that also shows in the blood count. These are minimally adjusted linear slopes across the whole cohort, from measurements taken close together in time; they were not tested within any particular range of values, they do not support using haemoglobin or any white-cell count to decide who needs assessment for fatty liver, and they are not a diagnostic or screening tool.

## Possible mechanisms (hypotheses)

- Insulin resistance and high insulin levels stimulate red-cell production, raising haemoglobin and haematocrit, while also promoting fat production in the liver. On this view the red-cell association marks a shared cause rather than a direct effect.
- Iron handling links the two. Fatty liver is accompanied by raised ferritin and liver iron; more available iron could support haemoglobin synthesis, and iron-driven oxidative stress could worsen liver fat.
- Higher haematocrit raises blood viscosity and may cause relative hypoxia in the liver, which can switch on fat-producing and inflammatory pathways. This is speculative.
- Higher absolute neutrophil, monocyte and basophil counts reflect low-grade systemic inflammation from visceral fat and from the fatty liver itself, so causation may run from liver fat to white cells.
- Platelet count rises with inflammation and with the liver's thrombopoietin output in early steatosis, before fibrosis lowers it. This would give a positive association in a cohort with little fibrosis.
- The inverse MCV association runs opposite to what alcohol would produce, since alcohol both enlarges red cells and fattens the liver. This points to a metabolic rather than alcohol-related pathway, such as iron-restricted red-cell production driven by inflammation, or more numerous, smaller red cells in the metabolic syndrome. Residual confounding by age, which raises MCV, is also possible.

## Caveats

- Each association is weak: all partial r values were below the effect-size threshold.
- The analyses were adjusted for only 2 covariates. Adiposity, insulin resistance, diabetes, sex hormones, alcohol intake, smoking and iron status were not adjusted for, and each could drive both the blood count and liver fat.
- No sensitivity analyses were run for these questions, so robustness to other analysis choices is untested.
- This is an observational study, and blood counts and ultrasound were measured close together in time without a time order, so the results show neither causation nor direction. Reverse causation, with fatty liver driving inflammation or red-cell production, cannot be excluded. Only the initial screen of haemoglobin was partly time-ordered.
- Support after correction for multiple testing comes from one set of analyses only. The initial screen of haemoglobin analysed largely the same participants and has no q value.
- Percentages did not follow the absolute counts. Lymphocyte percentage (partial r -0.01168) and basophil percentage (-0.003736) gave precise null results, as did mean platelet volume (-0.01054), and neutrophil percentage (q 0.1855) and monocyte percentage (q 0.2487) were inconclusive. The associations are with absolute cell numbers, not with the share of each cell type, and whether they reflect the total white-cell count cannot be checked because that question gave no estimate.
- Only part of the blood count showed an association. Absolute lymphocyte and eosinophil counts were only screened, and red blood cell count, mean corpuscular haemoglobin (MCH), mean corpuscular haemoglobin concentration (MCHC), red-cell distribution width (RDW) and eosinophil percentage could not be estimated. A general white-cell or red-cell-count association is therefore not shown, and the pattern across red-cell indices and white-cell types cannot be fully judged.
- The weaker associations have confidence limits close to zero, for example the monocyte count (lower limit of partial r 0.008994) and the basophil count (0.0127), and sit close to the significance threshold. q values were controlled within each set of analyses, not across all the exposure–outcome pairs tested.
- The exposures are strongly correlated: haemoglobin with haematocrit, and absolute counts with percentages and the total white-cell count. The associations are therefore not independent findings.
- Genetic studies support a causal effect for haemoglobin only in part and not for platelet count or most other blood-count traits, which points to confounding or reverse causation for several of these associations.
- The outcome is a B-mode ultrasound attenuation coefficient, an indirect, device-dependent measure of liver fat that was not checked here against MRI proton density fat fraction or biopsy. Measurement error would bias the associations toward zero.
- Blood counts come from a single measurement and vary mostly within the normal range. Day-to-day variation and hydration (for haemoglobin and haematocrit) add noise.
- Results were not shown separately for men and women, although haemoglobin and liver fat both differ strongly by sex.
- Single cohort of middle-aged Israeli adults who volunteered for deep phenotyping. They are likely healthier and more health-engaged than the general population, which limits generalisability.

<a id="next-studies"></a>

## Next studies

- Within HPP: refit all blood-count models with adjustment for BMI, waist circumference, HOMA-IR or HbA1c, alcohol intake, smoking, ferritin and transferrin saturation. Add analyses by sex and obtain an estimate for the total white-cell count, to test whether the cell-specific associations reduce to adiposity or to a total-count effect.
- Within HPP: obtain estimates for red blood cell count, MCH, MCHC, RDW and eosinophil percentage, so the red-cell indices can be judged together with MCV and haemoglobin.
- Within HPP: use follow-up visits to relate baseline blood counts to later change in the liver attenuation coefficient, which would give the analysis a time order.
- NHANES 2017 to March 2020: per-unit linear models of the blood-count panel against continuous CAP, mirroring this analysis, as replication in an independent sample.
- UK Biobank imaging subcohort: baseline blood counts against MRI proton density fat fraction, adjusted for age, sex, BMI and alcohol, with attention to the inverse MCV association and the basophil and monocyte counts.
- Two-sample and multivariable Mendelian randomization: genome-wide association studies (GWAS) of blood-cell traits (Blood Cell Consortium, UK Biobank) against UK Biobank MRI liver-fat GWAS and FinnGen metabolic dysfunction-associated steatotic liver disease (MASLD), adjusting for BMI, waist-hip ratio and type 2 diabetes, with reverse Mendelian randomization to test whether liver fat drives the blood counts.
- Framingham Heart Study and MESA: blood counts against liver attenuation on CT, an independent imaging method, to check that the association does not depend on ultrasound.
- Large Asian health-check cohorts with repeated ultrasound or CAP: blood counts over time against new-onset steatosis and against regression of steatosis after weight loss.

**Candidate replication cohorts**

- **NHANES 2017 to March 2020**: Per-unit linear models of haemoglobin, haematocrit, MCV, differential white-cell counts and platelets against continuous CAP would mirror this analysis; earlier NHANES studies used only a yes-or-no NAFLD outcome.
- **UK Biobank imaging subcohort**: Baseline blood counts, including basophil and monocyte counts and MCV, could be tested against MRI proton density fat fraction with adjustment for age, sex, BMI and alcohol.
- **Two-sample Mendelian randomization**: Blood-cell trait GWAS (Blood Cell Consortium, UK Biobank) against UK Biobank MRI liver-fat GWAS and NAFLD or MASLD GWAS (Ghodsian 2021, FinnGen), with multivariable models adjusting for BMI, waist-hip ratio and type 2 diabetes.
- **Framingham Heart Study and MESA**: Blood counts against liver attenuation on CT would test the association with an independent imaging measure of liver fat.
- **Rotterdam Study and Asian health-check cohorts**: Repeated blood counts with ultrasound or CAP would test whether the blood counts precede new-onset steatosis.

**Data that would settle it**: A large independent cohort with repeated blood counts and imaging-based liver fat (CAP or MRI), analysed per unit with adjustment for adiposity, insulin resistance, alcohol, smoking and iron status and with results by sex, would show whether the associations survive confounding and which comes first. Multivariable and reverse Mendelian randomization would test whether blood-count traits raise liver fat or liver fat changes the blood count.

---

Source: [DoAtlas HPP discovery results v2](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries).
