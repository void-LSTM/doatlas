# Results inconsistent with existing results

[中文](inconsistent_zh.md)

This page lists two kinds of results inconsistent with existing results: significant results whose direction is opposite to, or not consistent with, the published studies; and questions whose different analyses in the HPP cohort (the main analysis and its sensitivity or time-design variants) gave significant estimates in opposite directions. Published studies are profiled (designs, sample sizes, years, reported directions) without being named. These questions will be followed up and their data gaps identified.

## 1. Inconsistent with published studies

### [Stronger hand grip goes with a slightly higher liver ultrasound attenuation coefficient, opposite in sign to published studies](../discoveries/stronger-hand-grip-goes-with-a-slightly-higher-liver.md)

**Axis:** Metabolic–liver axis · **Opposite to published studies**

In Human Phenotype Project adults, each additional kilogram of hand grip strength went with a very slightly higher liver ultrasound attenuation coefficient, a marker of liver fat; this minimally adjusted association is opposite in sign to most published evidence.

**Key result:** partial r 0.02691 (q = 0.03691)

**Published literature:** 10 close published studies (designs: cross-sectional 6, cohort 2, meta-analysis 1, Mendelian randomization 1); median sample size 5,271 (range 96–333,295); published 2016–2024; reported directions: inverse 9, null 1.

### [More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md)

**Axis:** Metabolic–liver axis · **Published studies point in different directions**

In Human Phenotype Project adults, more bone mineral on whole-body DXA, especially in the ribs, trunk and spine, went with a slightly higher liver ultrasound attenuation coefficient (more liver fat), in analyses adjusted for only 2 covariates.

**Key result:** partial r 0.1402 (q = 2.395e-26)

**Published literature:** 10 close published studies (designs: cross-sectional 6, Mendelian randomization 2, meta-analysis 2); median sample size 1,784 (range 9–6,470); published 2016–2026; reported directions: positive 4, null 3, inverse 2, mixed 1.

### [Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md)

**Axis:** Metabolic–liver axis · **Published studies point in different directions**

In Human Phenotype Project adults, visceral adiposity measures and maximum nightly apnoea indices went with a higher liver ultrasound attenuation coefficient, a measure of liver fat, and a higher cholesterol-to-triglycerides ratio with a lower one; curated indicators of abdominal adiposity and hypertriglyceridaemia carried inverse signs that probably reflect how they were coded.

**Key result:** partial r 0.288 (q = 7.487e-106)

**Published literature:** 10 close published studies (designs: cross-sectional 4, meta-analysis 3, trial 1, cohort 1, Mendelian randomization 1); median sample size 1,291 (range 40–325,153); published 2013–2026; reported directions: positive 7, null 2, mixed 1.

## 2. Inconsistent with earlier analyses of the same question

Questions: 41

### Oral microbiome richness and liver fat on ultrasound: positive in lightly adjusted analyses, inverse in the fully adjusted main analysis

**Axis:** Microbiome–host axis

The in-depth analysis and the initial screen, both adjusted for few covariates, linked higher oral microbiome richness to a slightly higher liver ultrasound attenuation coefficient, a marker of liver fat; the in-depth estimate survived correction for multiple testing. The adjusted main analysis, with many more covariates and measurements taken within a set time window, gave a small inverse estimate that was only nominally significant, and several of its sensitivity analyses pointed the same inverse way. Strictly time-ordered analyses were null in their main analysis and positive in larger sensitivity analyses.

**Oral microbiome richness → Liver fat content (ultrasound attenuation coefficient)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| In-depth analysis, main analysis | 0.0003361 [9.706e-5, 0.0005752] | 1965 |
| Adjusted analysis, main analysis | -0.003115 [-0.005847, -0.0003833] | 773 |
| Adjusted analysis, sensitivity analysis | -0.005765 [-0.01066, -0.0008715] | 773 |
| Adjusted analysis, sensitivity analysis | -0.003106 [-0.005839, -0.0003738] | 772 |

**Published literature:** 10 close published studies (designs: cross-sectional 5, case–control 3, meta-analysis 1, other 1); median sample size 135 (range 14–9,431); published 2020–2026; reported directions: mixed 3, null 2, positive 2, not reported 2, inverse 1.

**Populations studied:** US adults in a national survey, with fatty liver defined by a blood-based index rather than imaging; Japanese general-population and check-up adults with liver fat or fibrosis measured by elastography; small Chinese case–control samples of patients with metabolic fatty liver disease against healthy controls; and a review of mostly small clinical studies. The oral microbiome was profiled from saliva, oral rinse or dental plaque, usually with marker-gene sequencing; an earlier study of the HPP cohort itself examined individual microbial features rather than diversity.

**Potential problems:**

- Adjustment sets, time designs and sample sizes differ widely between the analyses, so the effect of adjustment cannot be separated from the effect of who was analysed.
- The positive estimates come from analyses with few covariates, leaving confounding by adiposity, glycaemia, alcohol, smoking, oral hygiene, periodontal status and medication largely unaddressed.
- The inverse estimate was only nominally significant and did not survive correction for multiple testing.
- Effects in both directions are very small, so modest bias or chance can flip the sign.
- Diversity from buccal-swab metagenomes depends on sequencing depth and sampling choices, while published studies used saliva or plaque profiles and defined fatty liver by an index or diagnosis rather than a continuous ultrasound measure.
- Ultrasound attenuation is an indirect measure of liver fat with operator and region-of-interest variability.

### Sleep apnea severity and diastolic blood pressure through body mass index: positive in the HPP analyses, but challenged on review

**Axis:** Sleep–cardiometabolic axis

In the initial screen, a higher apnea-hypopnea index on a home sleep test was linked to higher diastolic blood pressure through higher body mass index, and an adjusted sensitivity analysis using measurements from the same visit was also positive. No HPP analysis gave a significant estimate in the opposite direction: the path is listed here because it was challenged on review, and the adjusted main analysis did not return an estimate.

**Apnea-hypopnea index → Body mass index → Diastolic blood pressure**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.112 [0.07475, 0.1493] | — |

**Published literature:** 10 close published studies (designs: cohort 3, other 3, cross-sectional 2, trial 1, meta-analysis 1); median sample size 1,500 (range 76–523,366); published 2000–2026; reported directions: positive 6, null 2, mixed 1, inverse 1.

**Populations studied:** Middle-aged and older community adults in the US and Spain studied with home sleep tests, US working adults studied with laboratory sleep studies, large European-ancestry genetic studies, adults and children attending sleep clinics, trial participants with sleep apnea and obesity, and pooled trials of continuous positive airway pressure. Most measured hypertension or office blood pressure, and several found that body weight explained much of the link between apnea severity and blood pressure.

**Potential problems:**

- Obesity is a strong cause of sleep apnea, so the assumed order (apnea raising body mass index, which raises blood pressure) may be reversed; the indirect estimate cannot separate mediation from confounding by obesity.
- The screen adjusted for a minimal set of covariates and was only partly time-ordered, and the adjusted sensitivity analysis used measurements from the same visit.
- Most adjusted analyses of this path could not be estimated, so the screening signal was not tested with fuller adjustment.
- Apnea indices come from a home sleep test, which may differ from laboratory polysomnography, and apnea severity varies from night to night.
- Antihypertensive treatment may mask true blood pressure levels.
- The apnea indices, the body-size mediators and the blood pressure measures are strongly correlated, so several screened paths re-measure the same construct.

### Triglycerides and thigh-ankle pulse wave velocity: an inverse main estimate, but positive estimates in several sensitivity analyses

**Axis:** Cardiometabolic–vascular axis

In the main adjusted analysis, with blood lipids measured before pulse wave velocity, higher triglycerides went with lower thigh-ankle pulse wave velocity, but the estimate did not survive correction for multiple testing. Several sensitivity analyses gave significant estimates in the opposite, positive direction: they used triglycerides measured by NMR at the baseline visit or kept only the core covariates. Fewer than half of all sensitivity analyses shared the inverse sign.

**Triglycerides → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.2657 [-0.514, -0.01746] | 107 |
| Adjusted analysis, sensitivity analysis | 0.4476 [0.1379, 0.7574] | 86 |
| Adjusted analysis, core adjustment only | 0.2404 [0.01838, 0.4624] | 76 |
| Adjusted analysis, core adjustment only | 0.2943 [0.07125, 0.5152] | 177 |

**Published literature:** 10 close published studies (designs: cross-sectional 6, cohort 1, Mendelian randomization 1, meta-analysis 1, other 1); median sample size 1,529 (range 22–6,717); published 2005–2026; reported directions: positive 5, mixed 3, null 1, inverse 1.

**Populations studied:** Healthy middle-aged men of several ethnic groups in the US and East Asia, older community-dwelling US adults (some with diabetes), and Chinese adults in population cohorts, together with a genetic study and a small group of statin-treated patients with diabetes. Most studies were cross-sectional and measured femoral-ankle, brachial-ankle or carotid-femoral pulse wave velocity, which differ from the thigh-ankle segment measured in HPP.

**Potential problems:**

- The adjusted analyses were small, so estimates were imprecise and could change sign with modest changes in the sample or covariates; many triglyceride analyses could not be estimated at all.
- The positive estimates came from analyses with only core covariates or with a different triglyceride assay (NMR rather than clinical chemistry), while the inverse estimate came from the fully adjusted analysis.
- Time designs differ: some analyses were strictly time-ordered, others only partly time-ordered or within a time window, so concurrent or reverse influences cannot be excluded.
- Confounding by lipid-lowering medication, adiposity, blood pressure, heart rate and diabetes is possible, and adjusting for blood pressure may remove part of a real pathway.
- The thigh-ankle segment measured in HPP is not the same as the femoral-ankle or brachial-ankle segments of published studies, and the published studies themselves disagree in direction.
- HPP volunteers are relatively healthy middle-aged adults, whereas several close published studies were in older adults or people with diabetes.

### Liver speed of sound and thigh-ankle pulse wave velocity through android fat: an inverse path in the initial screen, positive paths in several adjusted sensitivity analyses

**Axis:** Cardiometabolic–vascular axis

In the initial screen, higher liver ultrasound speed of sound (which usually indicates less liver fat) was linked to lower thigh-ankle pulse wave velocity through lower android fat mass. In the adjusted analysis, the main analysis with the fullest covariate set was null, and many sensitivity analyses gave significant positive indirect estimates, mostly in a smaller subsample measured within a set time window. A few adjusted analyses in larger samples kept the inverse sign.

**Liver ultrasound speed of sound → Android fat mass → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.09572 [-0.1117, -0.07975] | — |
| Adjusted analysis, sensitivity analysis | 0.1142 [0.03391, 0.1878] | 187 |
| Adjusted analysis, sensitivity analysis | 0.1142 [0.03391, 0.1878] | 187 |
| Adjusted analysis, sensitivity analysis | 0.1114 [0.03385, 0.1839] | 187 |

**Published literature:** 10 close published studies (designs: cross-sectional 5, meta-analysis 3, cohort 1, Mendelian randomization 1); median sample size 3,875 (range 27–102,115); published 2015–2025; reported directions: positive 7, null 2, mixed 1.

**Populations studied:** Pooled analyses of adults with fatty liver disease against controls from many countries, middle-aged US community adults without cardiovascular disease, Chinese check-up adults, and adolescents and young adults in Europe, plus a large European genetic study. Liver fat was assessed by ultrasound diagnosis, CT or controlled attenuation parameter, and arterial stiffness mostly as carotid-femoral or brachial-ankle pulse wave velocity; none measured liver speed of sound or thigh-ankle pulse wave velocity, and few formally tested mediation by body fat.

**Potential problems:**

- The initial screen adjusted for only a minimal set of covariates, so residual confounding by age, sex, smoking, diabetes and medication is likely.
- The positive adjusted estimates came mainly from a much smaller subsample than the inverse estimates, so the sign may depend on which participants were analysed.
- Thigh-ankle pulse wave velocity is less standardised than carotid-femoral pulse wave velocity and depends on body side and path length.
- Liver speed of sound is a newer quantitative ultrasound measure whose calibration against MRI fat fraction is not shown here, while published studies used other liver-fat measures.
- Mediation estimates rest on strong untestable assumptions, including no unmeasured confounding between liver fat, body fat and arterial stiffness, and the design is at best partly time-ordered.
- Missing data may matter: keeping participants with missing covariates through missing-value indicators gave a positive estimate in a larger sample, and several adjusted analyses could not be estimated.

### Liver speed of sound and thigh-ankle pulse wave velocity: a positive main estimate, but inverse estimates in time-ordered and same-visit sensitivity analyses

**Axis:** Cardiometabolic–vascular axis

In the main adjusted analysis, with liver ultrasound and pulse wave velocity measured within a set time window, higher liver speed of sound went with higher thigh-ankle pulse wave velocity, and the estimate survived correction for multiple testing. Most sensitivity analyses kept this positive sign, but analyses with only core covariates in time-ordered designs, and analyses restricted to measurements from the same visit in larger samples, gave significant inverse estimates.

**Liver ultrasound speed of sound → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | 0.1459 [0.1058, 0.1861] | 811 |
| Adjusted analysis, core adjustment only | -0.03998 [-0.0727, -0.007267] | 714 |
| Adjusted analysis, core adjustment only | -0.03899 [-0.07192, -0.006307] | 712 |
| Adjusted analysis, both measures from the same visit | -0.05111 [-0.07467, -0.02755] | 3430 |

**Published literature:** 9 close published studies (designs: meta-analysis 4, cross-sectional 4, other 1); median sample size 3,875 (range 27–85,395); published 2017–2026; reported directions: positive 7, null 1, inverse 1.

**Populations studied:** Pooled analyses of adults with fatty liver disease against healthy controls, middle-aged US community adults, asymptomatic Chinese and Korean check-up adults, young adults in the UK, and a small diagnostic study of patients assessed for fatty liver. Most used ultrasound diagnosis or controlled attenuation parameter for liver fat and carotid-femoral, brachial-ankle or heart-to-ankle indices for stiffness; only the diagnostic study measured liver speed of sound, showing that it falls as liver fat rises.

**Potential problems:**

- Higher liver speed of sound indicates less liver fat, so the positive main estimate implies that less liver fat goes with stiffer leg arteries, the reverse of what a liver-fat effect would predict; it may reflect confounding or the measurement properties of speed of sound.
- Only the analysis within a time window survived correction for multiple testing; strictly time-ordered analyses were weaker or null, so the result depends on the timing of the two measurements.
- The analyses differ at the same time in time design, sample size and covariate set, so the source of the disagreement cannot be isolated.
- Residual confounding by adiposity, blood pressure, age and sex is likely.
- Speed of sound is a newer, device-specific ultrasound measure, and thigh-ankle pulse wave velocity is less standardised than carotid-femoral pulse wave velocity; neither matches the measures of most published studies.
- One sensitivity analysis in the table rests on a very small sample and has a degenerate interval that does not contain its own estimate, so it carries no information; many other speed-of-sound analyses could not be estimated, so the available estimates may be a selected subset.

### Self-reported sleep duration and P-wave duration through body mass index: the initial screen and some adjusted sensitivity analyses disagree in sign

**Axis:** Cardiometabolic–vascular axis

In the initial screen, longer self-reported sleep was linked to shorter P-wave duration on the resting ECG through lower body mass index. In the strictly time-ordered adjusted analyses, the main analysis was null, a sensitivity analysis agreed with the screen, and other sensitivity analyses gave significant positive estimates. Those positive analyses compared shorter with longer sleep, the reverse of the comparison used elsewhere, so the apparent reversal may come from how the comparison was coded rather than from the data.

**Self-reported sleep duration per 24 hours → Body mass index → P wave duration**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.007754 [-0.01153, -0.00398] | — |
| Adjusted analysis, core adjustment only | 0.1536 [0.02042, 0.3343] | 1181 |
| Adjusted analysis, missing covariates as indicators | 0.1559 [0.01655, 0.3428] | 1181 |

**Published literature:** 10 close published studies (designs: Mendelian randomization 3, cross-sectional 3, meta-analysis 2, cohort 1, other 1); median sample size 4,566 (range 28–634,511); published 2008–2026; reported directions: positive 4, mixed 3, null 2, inverse 1.

**Populations studied:** Large genetic studies, mostly of European ancestry, on body mass index and ECG intervals; pooled studies of sleep and obesity in children and adults worldwide; a large population cohort of middle-aged and older Iranian adults and Iranian adults with hypertension; US adults in a sleep cohort; and smartwatch users. Each covered one link of the pathway (sleep and body weight, or body weight and ECG timing); none tested sleep, body mass index and P-wave duration together.

**Potential problems:**

- The positive estimates compared shorter with longer sleep, the reverse of the other analyses; read in the same direction, they also link longer sleep to shorter P-wave duration, so the disagreement may be a coding artefact.
- The initial screen was only partly time-ordered and adjusted for a minimal set of covariates, while the strictly time-ordered main analysis was null, so the screening signal may reflect confounding.
- Sleep duration is self-reported, so measurement error and reporting bias are likely.
- Residual confounding by socioeconomic status, physical activity, sleep-disordered breathing, medication and overall diet quality is plausible.
- Mediation estimates rely on strong untestable assumptions, including no unmeasured confounding between sleep, body mass index and ECG timing.
- Many adjusted analyses could not be estimated, so the time-ordered evidence is thin and possibly selected.

### Age at menarche and thigh-ankle pulse wave velocity through waist-to-hip ratio: the initial screen and a same-visit adjusted analysis disagree in sign

**Axis:** Cardiometabolic–vascular axis

In the initial screen of women, later age at menarche was linked to lower thigh-ankle pulse wave velocity through a lower waist-to-hip ratio. The strictly time-ordered main adjusted analysis was null in a very small sample, and a sensitivity analysis using measurements from the same visit in a much larger sample gave a significant estimate of the opposite sign. That analysis compared an earlier with a later age at menarche, whereas the screen measured later menarche per standard deviation, so the apparent reversal may come from how the comparison was coded.

**Age at menarche → Waist-to-hip ratio → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.01184 [-0.01764, -0.006029] | — |
| Adjusted analysis, both measures from the same visit | 0.01157 [0.003654, 0.02087] | 2004 |

**Published literature:** 10 close published studies (designs: cross-sectional 6, cohort 3, Mendelian randomization 1); median sample size 800 (range 301–2,935); published 2009–2026; reported directions: null 4, inverse 3, mixed 2, positive 1.

**Populations studied:** Women in large genetic studies of European ancestry; older British women followed from birth; young adults in the UK; Korean, German, Japanese and US women in cross-sectional studies, mostly middle-aged or postmenopausal; and Brazilian women followed from birth. Most measured carotid intima-media thickness, carotid-femoral or estimated pulse wave velocity, or peripheral artery disease; only a small study measured an ankle-based pulse wave velocity, and none measured thigh-ankle pulse wave velocity.

**Potential problems:**

- The screen measured later menarche per standard deviation, while the adjusted analyses compared two specific ages; whether the sign truly reverses cannot be confirmed from the exported results.
- The strictly time-ordered subset was very small, so the time-ordered test was underpowered and cannot be read as evidence of no effect.
- The screen adjusted for a minimal set of covariates and was only partly time-ordered: the mediator and the outcome were measured at the same visit.
- Age at menarche was recalled decades later, usually in whole years, which invites misclassification.
- Mediation assumes no unmeasured confounding by childhood adiposity, menopause, parity, smoking, medication or socioeconomic position.
- Thigh-ankle pulse wave velocity depends on blood pressure and is less standardised than carotid-femoral pulse wave velocity, which limits comparison with published work.

### Systolic blood pressure and later resting ECG heart rate: an inverse estimate in a small subsample, positive estimates in larger sensitivity analyses

**Axis:** Cardiometabolic–vascular axis

In a small subsample, the strictly time-ordered main adjusted analysis linked higher systolic blood pressure to a lower resting heart rate at a later ECG, but this did not survive correction for multiple testing. A larger main analysis of the same question was close to null, and sensitivity analyses in larger samples (core covariates only, both measures from the same visit, or without the baseline values of the two measures) gave significant positive estimates.

**Systolic blood pressure → Resting ECG heart rate**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -1.625 [-3.163, -0.08739] | 74 |
| Adjusted analysis, core adjustment only | 0.5593 [0.2249, 0.8824] | 1551 |
| Adjusted analysis, sensitivity analysis | 0.6201 [0.2179, 1.009] | 1015 |
| Adjusted analysis, both measures from the same visit | 0.4967 [0.2073, 0.7867] | 1988 |

**Published literature:** 9 close published studies (designs: cohort 4, cross-sectional 2, meta-analysis 2, Mendelian randomization 1); median sample size 15,207 (range 1,103–506,211); published 2006–2023; reported directions: positive 7, mixed 1, null 1.

**Populations studied:** Very large population samples of middle-aged and older adults in China, the UK and the Netherlands combining observational and genetic analyses; a multinational study of middle-aged adults; Israeli adults without cardiovascular disease followed over a few years; young US adults followed for decades; and patients with untreated mild hypertension or referred for exercise testing. They used office blood pressure and resting heart rate, and most examined heart rate predicting later blood pressure rather than the reverse.

**Potential problems:**

- The inverse estimate rests on a small subsample whose selection is unclear; the larger analyses were null or positive.
- The sensitivity analyses differ in sample size, time design and covariates, so changes in the estimate mix design effects with changes in who was analysed.
- Office blood pressure and a single short resting ECG are noisy and vary with time of day, caffeine, anxiety and white-coat effects.
- Antihypertensive and heart-rate-lowering medication may be incompletely captured, which matters especially for heart rate.
- Blood pressure and heart rate share determinants such as sympathetic tone and adiposity, so their association need not reflect an effect of one on the other.
- Published studies mostly tested heart rate as the predictor of blood pressure, and genetic studies disagree on whether blood pressure affects heart rate.

### Vitamin D and thigh-ankle pulse wave velocity through lean mass: an inverse path in the initial screen, a positive one in a small time-ordered adjusted analysis

**Axis:** Cardiometabolic–vascular axis

In the initial screen, higher serum vitamin D was linked to lower thigh-ankle pulse wave velocity through whole-body lean mass. The only adjusted analysis of this path that returned an estimate, a strictly time-ordered analysis with core covariates in a small sample, gave a significant positive indirect estimate; almost all other adjusted analyses of the path could not be estimated.

**Vitamin D → Whole-body lean mass → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.006881 [-0.01188, -0.001883] | — |
| Adjusted analysis, core adjustment only | 0.1383 [0.02031, 0.3207] | 108 |

**Published literature:** 10 close published studies (designs: cross-sectional 5, Mendelian randomization 2, trial 1, meta-analysis 1, other 1); median sample size 2,229 (range 554–127,121); published 2011–2026; reported directions: inverse 5, null 4, mixed 1.

**Populations studied:** Healthy and older community-dwelling US adults, Chinese and Korean adults at health check-ups or in rural communities, participants of placebo-controlled vitamin D trials, and European-ancestry adults in genetic studies. They measured carotid-femoral, aortic or brachial-ankle pulse wave velocity or a finger-pulse stiffness index rather than thigh-ankle pulse wave velocity, and none tested lean mass as a mediator.

**Potential problems:**

- The screen adjusted for a minimal set of covariates and was only partly time-ordered, so season of blood draw, supplement use, physical activity and smoking may confound it.
- The opposite estimate rests on a single small adjusted analysis; almost all other adjusted analyses of the path could not be estimated.
- The screen measured vitamin D per standard deviation and the adjusted analysis compared two absolute concentrations, so only the signs can be compared.
- Genetic studies indicate that higher body mass lowers vitamin D rather than the reverse, and trials found no effect of vitamin D supplements on pulse wave velocity, so body-composition paths may reflect confounding rather than mediation.
- Serum vitamin D varies with season and over time, and a single measurement may not reflect long-term status.
- Thigh-ankle pulse wave velocity is less standardised than carotid-femoral pulse wave velocity and is not directly comparable with most published outcomes.

### Body fat and thigh-ankle pulse wave velocity through diastolic blood pressure: positive paths in the initial screen, challenged on review and not confirmed by adjusted analyses

**Axis:** Cardiometabolic–vascular axis

In the initial screen, higher whole-body fat mass, visceral fat area and android fat (the last also through triglycerides) were each linked to higher thigh-ankle pulse wave velocity through higher diastolic blood pressure. No HPP analysis gave a significant estimate in the opposite direction: these paths are listed here because the screening result was challenged on review, and almost none of the adjusted analyses that could have confirmed them returned an estimate.

**Visceral adipose tissue area → Diastolic blood pressure → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.1705 [0.1555, 0.1855] | — |

**Android fat mass → Triglycerides → Diastolic blood pressure → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.1716 [0.154, 0.1893] | — |

**Whole-body fat mass → Diastolic blood pressure → Thigh-ankle pulse wave velocity**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.147 [0.1343, 0.1597] | — |

**Published literature:** 10 close published studies (designs: cross-sectional 7, trial 1, Mendelian randomization 1, meta-analysis 1); median sample size 429 (range 10–11,384); published 2003–2025; reported directions: positive 6, mixed 4.

**Populations studied:** Mostly Chinese adults in cross-sectional studies (people with diabetes, patients with heart failure with preserved ejection fraction, community adults and healthy adults), healthy middle-aged men in the US and East Asia, young overweight adults in a weight-loss trial, UK adults, and pooled studies of adults without cardiovascular disease. Most measured brachial-ankle, carotid-femoral or aortic pulse wave velocity; only a few measured the femoral-ankle segment, the closest to thigh-ankle pulse wave velocity.

**Potential problems:**

- The screen adjusted for a minimal set of covariates, so confounding by antihypertensive treatment, diabetes, smoking and fitness is likely.
- Blood pressure and pulse wave velocity were mostly measured at the same visit, and stiffer arteries can raise blood pressure, so the order of mediator and outcome is uncertain.
- Pulse wave velocity depends on the blood pressure at the moment of measurement, so a pressure-mediated path may partly reflect measurement rather than biology.
- Almost all adjusted analyses of these paths could not be estimated, and follow-up samples were small, which suggests selection into the subset with repeat measurements.
- In published work the femoral-ankle segment was inversely related to body mass index and did not change with weight loss, so leg-segment stiffness may behave differently from central stiffness.
- The fat measures are highly correlated and come from the same participants, so the many screened paths form one signal rather than independent support.

### Liver speed of sound and android fat mass: a strong positive main estimate, but inverse estimates in same-visit and time-ordered sensitivity analyses

**Axis:** Body composition, bone and muscle

In the main adjusted analysis, with liver ultrasound and body composition measured within a set time window, higher liver speed of sound went with more android (central) fat, and the estimate survived correction for multiple testing. A same-visit sensitivity analysis in a larger sample and partly time-ordered sensitivity analyses gave significant inverse estimates, on a markedly different numerical scale. Because speed of sound falls as liver fat rises, and liver fat usually goes with central fat, a positive association is unexpected and may reflect how the measure was coded or acquired.

**Liver ultrasound speed of sound → Android fat mass**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | 0.2333 [0.2079, 0.2587] | 811 |
| Adjusted analysis, core adjustment only | -107.8 [-133.8, -81.69] | 771 |
| Adjusted analysis, no baseline adjustment | -29.72 [-54.18, -5.255] | 351 |
| Adjusted analysis, both measures from the same visit | -62.47 [-70.34, -54.6] | 3194 |

**Published literature:** 10 close published studies (designs: cross-sectional 9, Mendelian randomization 1); median sample size 2,228 (range 53–4,870); published 2015–2026; reported directions: positive 7, inverse 3.

**Populations studied:** Small clinical samples of patients with chronic or fatty liver disease in Japan and Romania and of children in Germany, which related liver speed of sound to liver fat or body size; adults with diabetes; and large population studies of US, older European and UK adults relating ultrasound, attenuation-based or MRI liver fat to DXA body fat. Only the small clinical studies measured speed of sound, and they found it lower with more liver fat and higher body mass index.

**Potential problems:**

- Liver speed of sound falls as liver fat rises, so a positive association with central fat implies less liver fat with more central fat; the sign, units and export of the speed-of-sound measure need auditing.
- The positive and inverse estimates are on markedly different numerical scales, which suggests that the analyses may have used different units or codings.
- Fat in the abdominal wall may itself alter the measured speed of sound, linking the two measures through the device rather than through biology.
- The strong positive signal appears only where both measures were taken within the same period; a partly time-ordered main analysis with fuller adjustment was null.
- Adjustment sets differ and may include baseline body-size measures, which can over-adjust, while analyses with few covariates may stay confounded by age, sex and overall body size.
- Time-ordered analyses need repeat visits, which leaves smaller and possibly unrepresentative subsets.

### Serum glucosylceramide d18:1/C22:0 and total hip bone density: a small positive screen, with adjusted analyses null or in opposite directions

**Axis:** Body composition, bone and muscle

In the initial screen, adjusted for few covariates, higher serum glucosylceramide d18:1/C22:0 went with slightly higher total hip bone mineral density. The fully adjusted main analyses were null and disagreed in sign; a sensitivity analysis with only core covariates was positive, while a sensitivity analysis restricted to the most recent reports gave a significant inverse estimate.

**Glucosylceramide d18:1/C22:0 (serum lipidomics) → Total hip (proximal femur) bone mineral density**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.05023 [0.01936, 0.08109] | 3692 |
| Adjusted analysis, most recent reports only | -0.02451 [-0.04868, -0.0003455] | 313 |

**Published literature:** 10 close published studies (designs: cross-sectional 3, other 3, cohort 2, case–control 2); median sample size 492 (range 69–1,552); published 2018–2026; reported directions: mixed 7, positive 1, not reported 1, inverse 1.

**Populations studied:** Adults in China, the US, Australia, Finland, Singapore and Saudi Arabia, including community cohorts of middle-aged and older adults, postmenopausal women, and older people with osteoporosis compared with controls, plus large European-ancestry genetic studies and a review of Gaucher disease, an inherited disorder of glucosylceramide storage. Bone was measured by DXA at the hip and spine in most studies and by heel ultrasound or peripheral CT in some; lipids were measured by mass spectrometry, rarely at the level of these exact species.

**Potential problems:**

- Screen effects are very small, and the screen adjusted for few covariates, so shared determinants such as age, sex, menopausal status and body size could explain them.
- The fully adjusted samples were much smaller than the screen, so their null results are imprecise and differ partly because of lower power and different subsets.
- Time designs differ: the screen is only partly time-ordered and some analyses pair lipids and DXA from nearby visits; no analysis shows lipid levels preceding a change in bone.
- Comparisons differ between analyses (per standard deviation against steps in log intensity), so estimates are comparable only through partial correlations.
- Lipidomics gives relative intensities from a single serum sample, with possible batch and fasting effects.
- Hundreds of lipid species were tested against many correlated bone outcomes, so some discordant results are expected by chance.

### Body mass index and femoral neck T-score: positive in the initial screen, with adjusted analyses imprecise and apparently opposite estimates only in a very small subsample

**Axis:** Body composition, bone and muscle

In the initial screen, adjusted for age and sex in a large sample, higher body mass index went with a higher femoral neck T-score. The strictly time-ordered main adjusted analysis, run in a very small subsample with adjustment for earlier bone density, was imprecise and included zero, and a same-visit sensitivity analysis was positive. The sensitivity analyses that appear to point the other way come from the same very small subsample; their point estimates lie outside their own confidence intervals and their p-values are far from significant, so they do not show a real reversal.

**Body mass index → Femoral neck T-score**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.2575 [0.2375, 0.2776] | 8454 |

**Published literature:** 10 close published studies (designs: cross-sectional 4, Mendelian randomization 4, meta-analysis 2); median sample size 3,674 (range 1,132–20,226); published 1993–2025; reported directions: positive 7, mixed 3.

**Populations studied:** Adults across a wide age range in pooled cross-sectional studies, postmenopausal women in many countries, older US adults, middle-aged US adults in a national survey, UK adults with DXA and MRI, UK children, and large European-ancestry genetic studies. Most measured bone density by DXA at the femoral neck, hip and spine; genetic studies often used heel ultrasound bone density.

**Potential problems:**

- The apparently opposite estimates come from a very small subsample and have intervals that exclude their own point estimates, which points to unstable interval estimation rather than a real inverse association.
- The adjusted analyses adjust for earlier bone density, which turns the question into change in bone density over follow-up; DXA bone density changes slowly, and its measurement error may be as large as real change.
- The adjusted samples were small and carried many covariates, so null estimates are imprecise, and lack of power cannot be separated from absence of an effect.
- The screen adjusted only for age and sex, so it cannot separate body size from height, sex hormones, menopause or physical activity.
- Areal bone density depends on bone size and soft-tissue thickness, and T-scores depend on the reference population.
- Time-ordered analyses are limited to participants with repeat measurements, who may differ from the full cohort.

### Mean LDL particle diameter and femoral neck bone density: positive in the initial screen, inverse in a very small fully adjusted time-ordered analysis

**Axis:** Body composition, bone and muscle

In the initial screen, adjusted for few covariates, larger mean LDL particle diameter went with slightly higher femoral neck bone mineral density, and the result survived correction for multiple testing. A strictly time-ordered main adjusted analysis in a very small subsample with extensive adjustment gave an inverse estimate that did not survive correction for multiple testing; other adjusted main analyses were null, and some sensitivity analyses with fewer covariates in larger samples were positive.

**Mean LDL particle diameter (NMR metabolomics) → Femoral neck bone mineral density**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.09444 [0.04182, 0.1471] | 1234 |
| Adjusted analysis, main analysis | -0.02772 [-0.04868, -0.006756] | 53 |
| Adjusted analysis, sensitivity analysis | -0.02772 [-0.04868, -0.006756] | 53 |
| Adjusted analysis, sensitivity analysis | -0.02772 [-0.04868, -0.006756] | 53 |

**Published literature:** 10 close published studies (designs: cross-sectional 4, cohort 3, Mendelian randomization 3); median sample size 2,472 (range 480–414,302); published 2012–2025; reported directions: inverse 4, positive 4, mixed 1, null 1.

**Populations studied:** Large population studies of middle-aged and older UK adults, older US adults, German adults and older Chinese adults, plus large European-ancestry genetic studies; for fatty acids, older US adults and Finnish children. They measured lipoprotein subclass concentrations or lipid content, or conventional cholesterol, rather than mean particle diameter, and bone as DXA density at various sites, fracture, osteopenia categories or heel ultrasound.

**Potential problems:**

- The inverse main estimate rests on a very small subsample with many covariates relative to its size, which risks overfitting; several sensitivity analyses simply reproduce it and add no independent check.
- A subset with clinical test data gave a much larger positive estimate in a tiny sample; small subsets swinging in both directions point to instability rather than a stable signal.
- The screen adjusted for few covariates and was only partly time-ordered, so body size, menopause, physical activity, smoking and lipid-lowering or bone-active drugs may confound it.
- Many adjusted analyses could not be estimated, so the deeper analyses rest on small and possibly selected subsets.
- Mean particle diameter is a derived NMR measure from a single blood sample, and femoral neck DXA has notable measurement error; published studies used subclass concentrations, not diameter.

### Left–right difference in femoral neck bone content and waist circumference through arm bone mass: a tiny positive screening path, with apparently opposite estimates only in numerically unstable small analyses

**Axis:** Body composition, bone and muscle

In the initial screen, a larger left–right difference in femoral neck bone mineral content was linked to a slightly larger waist circumference through combined arm bone mass. The adjusted sensitivity analyses that appear to point the other way ran in a very small subsample with nearly as many covariates as participants; their point estimates lie outside their own confidence intervals and their p-values are far from significant. A same-visit sensitivity analysis in a larger sample was null.

**Femoral neck bone mineral content difference between sides → Combined arms bone mass → Waist circumference**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.00476 [0.002044, 0.007477] | — |

**Published literature:** 10 close published studies (designs: meta-analysis 3, other 3, cross-sectional 3, Mendelian randomization 1); median sample size 9,086 (range 5,221–224,459); published 2007–2025; reported directions: positive 6, mixed 3, null 1.

**Populations studied:** Postmenopausal women in many countries, adults with obesity compared with normal-weight adults, US adults in a national survey, UK children, East Asian adults in a large biobank, Chinese and white adults in family studies, and large European-ancestry genetic studies. They measured DXA bone density at the hip and spine or heel ultrasound bone density, almost always with body size as the exposure and bone as the outcome; none studied left–right differences in bone content.

**Potential problems:**

- The apparently opposite estimates come from a very small subsample with nearly as many covariates as participants and intervals that exclude their own point estimates, so they look numerically unreliable and do not establish an inverse association.
- A left–right difference in bone content is the difference of two noisy DXA readings and is sensitive to positioning error.
- The screen adjusted for few covariates, while sex, age, height, lean mass and menopausal status strongly confound both bone and body size.
- The design is only partly time-ordered, and genetic studies indicate that body size drives bone density rather than the reverse, so the assumed direction of the path is doubtful.
- Arm bone mass and waist circumference both track overall body size, so the path partly links overlapping measures.
- Many adjusted analyses of this path could not be estimated.

### CGM mean glucose and hip bone density: slightly positive in the initial screen, null when fully adjusted, and inverse in several subset analyses

**Axis:** Body composition, bone and muscle

In the initial screen, adjusted for few covariates, higher mean glucose on continuous glucose monitoring (the glucose management indicator or CGM-estimated HbA1c) went with slightly higher hip bone density and T-scores. The fully adjusted main analyses were null, with point estimates near zero or slightly negative. Sensitivity analyses with only core covariates stayed positive, while several others (for example in the subset with clinical laboratory data, using only recent reports, or in men only) were significant in the inverse direction.

**CGM glucose management indicator → Femoral neck T-score**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.06694 [0.02047, 0.1134] | 1842 |
| Adjusted analysis, sensitivity analysis | -0.5493 [-0.9179, -0.1808] | 226 |
| Adjusted analysis, sensitivity analysis | -0.5384 [-0.9003, -0.1765] | 226 |
| Adjusted analysis, another form of the exposure measure | -0.752 [-1.454, -0.04976] | 90 |

**CGM glucose management indicator → Total femur T-score**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.08995 [0.04256, 0.1373] | 1842 |
| Adjusted analysis, sensitivity analysis | -0.441 [-0.8532, -0.03877] | 225 |
| Adjusted analysis, sensitivity analysis | -0.4438 [-0.8389, -0.04529] | 225 |
| Adjusted analysis, sensitivity analysis | -0.2713 [-0.534, -0.01529] | 563 |

**CGM-estimated HbA1c → Total hip (proximal femur) bone mineral density**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.08995 [0.04256, 0.1373] | 1842 |
| Adjusted analysis, sensitivity analysis | -0.04236 [-0.07601, -0.008715] | 237 |

**CGM glucose management indicator → Total hip (proximal femur) bone mineral density**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.08995 [0.04256, 0.1373] | 1842 |
| Adjusted analysis, sensitivity analysis | -0.03873 [-0.07422, -0.003234] | 383 |

**Published literature:** 10 close published studies (designs: cross-sectional 4, Mendelian randomization 3, meta-analysis 2, cohort 1); median sample size 5,652 (range 124–45,788); published 2012–2026; reported directions: positive 5, inverse 3, null 2.

**Populations studied:** Chinese adults with diabetes and young people with diabetes studied with continuous glucose monitoring and DXA, postmenopausal women with diabetes studied with fingerstick glucose profiles, large US national survey samples of adults with and without prediabetes or diabetes, older Dutch adults followed for over a decade, pooled studies of prediabetes and diabetes, and European-ancestry genetic studies. Only the small diabetes studies used continuous glucose monitoring; the others used fasting glucose, HbA1c or diabetes status, with bone density by DXA at the hip and spine or by heel ultrasound.

**Potential problems:**

- Only the number of covariates is known for each analysis; if the full adjustment includes adiposity, which may lie on the pathway, it may over-adjust, while minimal adjustment leaves confounding by body size.
- The inverse estimates come from smaller subsets (participants with clinical laboratory data, recent reports or men only) that may be unrepresentative, and they carry no correction for multiple testing.
- HPP participants are mostly without diabetes, so the range of glucose is narrow, whereas the published continuous-monitoring studies were in people with diabetes.
- Continuous glucose monitoring covers a short wear period and may not reflect long-term glycaemia, and the glucose management indicator and CGM-estimated HbA1c are both derived from mean glucose, so these questions largely repeat one another.
- DXA is a single scan, areal bone density is influenced by body size and soft tissue, and T-scores depend on the reference database.
- Residual confounding by diet, physical activity, medication and menopausal status remains possible.

### Liver speed of sound and femoral neck bone density: inverse in a time-ordered analysis, positive in a larger same-visit analysis

**Axis:** Body composition, bone and muscle

In the strictly time-ordered main adjusted analysis, with liver ultrasound before the DXA scan, higher liver speed of sound went with slightly lower femoral neck bone mineral density, but the estimate did not survive correction for multiple testing; most sensitivity analyses in the same participants kept the inverse sign. A sensitivity analysis using measurements from the same visit in a much larger sample gave a small significant positive estimate.

**Liver ultrasound speed of sound → Femoral neck bone mineral density**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.002037 [-0.003487, -0.0005859] | 346 |
| Adjusted analysis, both measures from the same visit | 0.002802 [0.0008379, 0.004766] | 3211 |

**Published literature:** 10 close published studies (designs: cross-sectional 7, meta-analysis 2, Mendelian randomization 1); median sample size 2,031 (range 156–21,294); published 2017–2026; reported directions: positive 5, null 2, inverse 2, mixed 1.

**Populations studied:** Mostly middle-aged and older US adults in national surveys and a community cohort, Korean hospital patients, adults with diabetes and fatty liver, young Indian women after gestational diabetes, UK and US adults in combined observational and genetic analyses, and pooled studies mainly from Asia. They measured liver fat or stiffness by elastography, CT, MRI or a fatty-liver diagnosis rather than speed of sound, and bone by DXA at the hip and spine or by CT of the spine.

**Potential problems:**

- The time-ordered analysis uses a small subset with ultrasound before DXA, which may be selected, while the same-visit analysis is cross-sectional and much larger, so the analyses differ in both design and participants.
- The inverse main estimate did not survive correction for multiple testing, and effects in both directions are very small.
- Speed of sound is a newer, vendor-specific ultrasound measure with limited validation, whereas published studies used other liver-fat or stiffness measures.
- In published work, links between liver fat and bone weaken or vanish after adjustment for body size or visceral fat, and a genetic study found no causal effect, so confounding by adiposity is likely.
- Residual confounding by diabetes, menopause, medication and physical activity is possible.

### Height and GlycA, and waist circumference and VLDL cholesterol: inverse main estimates, with sensitivity analyses that appear to point the other way

**Axis:** Lipid metabolism

For height and GlycA, an inflammation marker, the main adjusted analysis linked greater height to slightly lower GlycA and survived correction for multiple testing; the sensitivity analysis counted as opposite analysed GlycA on a log scale and reports a ratio below one, which also means lower GlycA, so this disagreement appears to be an artefact of scale. For waist circumference and VLDL cholesterol, the strictly time-ordered main analysis in a very small sample gave an inverse estimate that did not survive correction for multiple testing, while analyses with only core covariates in larger samples gave positive estimates.

**Height → Glycoprotein acetyls (GlycA) (NMR metabolomics)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.01815 [-0.03004, -0.006254] | 1355 |

**Waist circumference → VLDL cholesterol (NMR metabolomics)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.1917 [-0.2779, -0.1054] | 35 |
| Adjusted analysis, core adjustment only | 0.03211 [0.004329, 0.05989] | 195 |
| Adjusted analysis, core adjustment only | 0.03211 [0.004329, 0.05989] | 195 |
| Adjusted analysis, core adjustment only | 0.06787 [0.03742, 0.09987] | 90 |

**Published literature:** 10 close published studies (designs: cross-sectional 5, Mendelian randomization 3, cohort 2); median sample size 7,872 (range 302–193,449); published 2013–2025; reported directions: positive 4, inverse 3, mixed 2, not reported 1.

**Populations studied:** Middle-aged and older UK adults and adults in Mexico in large NMR metabolomics studies, Finnish young adults, UK children followed into adulthood and their parents, healthy Japanese adults, and large genetic studies; for height, genetic studies of blood lipids, a Finnish twin study and Japanese working men. Most used the same NMR metabolomics platform as HPP; none reported GlycA against height directly.

**Potential problems:**

- The GlycA sensitivity estimate counted as opposite is on a ratio scale, where values below one mean lower GlycA; read on that scale it agrees with the main analysis.
- The inverse waist–VLDL cholesterol estimate rests on a very small time-ordered subsample with many covariates, which risks overfitting; its effect is several times larger than in the other analyses, and several sensitivity analyses merely reproduce it.
- The larger positive analyses kept only the core covariates and analysed different participants, so they answer a less adjusted question than the main analysis.
- Lipid-lowering, glucose-lowering and weight-loss medication may not be fully accounted for, and these drugs lower VLDL lipids directly.
- NMR metabolites come from single blood draws with variable fasting state, and the size of the comparison differs between analyses.
- The height–GlycA association is small, and adult height may mark early-life conditions that also shape inflammation.

### Mean LDL particle diameter and mean corpuscular haemoglobin: a positive signal in a small initial screen, not reproduced in adjusted analyses

**Axis:** Blood and inflammation

In a small initial screen, adjusted for few covariates, larger mean LDL particle diameter went with higher mean corpuscular haemoglobin. Adjusted analyses with core covariates in a larger sample were null. The analyses with a different time window that are counted as opposite ran in a very small subsample with many covariates; both have point estimates outside their own intervals, one of which has zero width, and neither is significant, so they do not show a real reversal.

**Mean LDL particle diameter (NMR metabolomics) → Mean corpuscular hemoglobin**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.4056 [0.1196, 0.6916] | 47 |

**Published literature:** 10 close published studies (designs: cross-sectional 5, Mendelian randomization 2, meta-analysis 1, cohort 1, other 1); median sample size 3,318 (range 302–274,241); published 2011–2026; reported directions: mixed 4, not reported 3, inverse 2, positive 1.

**Populations studied:** Very large population studies of UK adults and multi-ethnic US cohorts using NMR or mass-spectrometry metabolomics, healthy Japanese and German adults, US adults in a national survey and Japanese adults without cardiovascular disease using conventional cholesterol, Danish adults in a large observational and genetic study, Dutch middle-aged adults and Finnish population cohorts. Most related lipids or metabolites to platelet or white cell counts; only one mapped metabolites to mean corpuscular haemoglobin, and none reported LDL particle size against red-cell indices.

**Potential problems:**

- The screen was very small and adjusted for few covariates, so its estimate is likely inflated by selection and open to confounding by sex, adiposity, alcohol, smoking, lipid-lowering drugs, iron status and inflammation.
- The analyses counted as opposite are numerically unreliable (a tiny subsample, many covariates and degenerate intervals), so the inconsistency rests on unstable estimates.
- Most adjusted analyses of this question could not be estimated.
- The screen compared a standard-deviation difference while the adjusted analyses compared a fixed difference in diameter, so only partial correlations are directly comparable.
- Many intercorrelated NMR lipoprotein measures were tested against related blood counts, so chance findings are expected.
- Single blood samples carry biological and analytical variability; fasting state, sample handling and acute illness could affect both measures.

### Other questions inconsistent with existing results

These questions belong to other findings and also have significant estimates in opposite directions.

**Lumbar spine L1-L4 young-adult bone density percentage → Liver ultrasound speed of sound**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | 0.8883 [0.2567, 1.52] | 3091 |
| Initial screen, main analysis | -0.07648 [-0.09971, -0.05324] | 7313 |
| Adjusted analysis, core adjustment only | -1.369 [-1.771, -0.968] | 7529 |
| Adjusted analysis, core adjustment only | -1.875 [-3.488, -0.2607] | 427 |

**CGM glucose management indicator → Liver fat content (ultrasound attenuation coefficient)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.09894 [0.04732, 0.1506] | 1467 |
| Adjusted analysis, another form of the exposure measure | -0.02293 [-0.03805, -0.007822] | 3895 |
| Adjusted analysis, sensitivity analysis | -0.2424 [-0.4257, -0.05903] | 63 |

**Cholesteryl ester 22:6 (serum lipidomics) → Body mass index**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.4803 [-0.8344, -0.1261] | 815 |
| Adjusted analysis, missing covariates as indicators | 0.08612 [0.01782, 0.1544] | 2373 |

**Sphingomyelins (NMR metabolomics) → CGM glucose**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.1106 [0.04537, 0.1759] | 1333 |
| Adjusted analysis, main analysis | -1.707 [-3.396, -0.0179] | 274 |
| Adjusted analysis, sensitivity analysis | -1.993 [-3.673, -0.3125] | 262 |
| Adjusted analysis, sensitivity analysis | -1.993 [-3.673, -0.3125] | 262 |

**Combined legs projected bone area → CGM mean amplitude of glycemic excursions**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| In-depth analysis, main analysis | -0.9452 [-1.53, -0.3605] | 3675 |
| In-depth analysis, sensitivity analysis | 0.9747 [0.9618, 0.9877] | 3675 |
| In-depth analysis, sensitivity analysis | 0.9747 [0.9618, 0.9877] | 3675 |

**Glucosylceramide d18:1/C24:1 (serum lipidomics) → Body mass index**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -0.6194 [-0.9944, -0.2444] | 503 |
| Adjusted analysis, main analysis | 0.2535 [0.02268, 0.4844] | 259 |
| Adjusted analysis, sensitivity analysis | 0.2535 [0.02157, 0.4855] | 259 |
| Adjusted analysis, another form of the exposure measure | 0.2372 [0.001706, 0.4727] | 259 |

**Phosphatidylserine 44:7 (serum lipidomics) → Liver ultrasound speed of sound**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.09668 [0.06882, 0.1245] | 4476 |
| Adjusted analysis, main analysis | -2.61 [-5.026, -0.006671] | 206 |
| Adjusted analysis, sensitivity analysis | -2.61 [-5.023, -0.05376] | 206 |
| Adjusted analysis, sensitivity analysis | -2.61 [-5.003, -0.05257] | 206 |

**Triglycerides in small VLDL (NMR metabolomics) → Body mass index**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | 2.09 [1.684, 2.495] | 896 |
| Adjusted analysis, sensitivity analysis | -0.3708 [-0.6665, -0.07504] | 347 |

**Total femur bone mineral content → Liver fat content (ultrasound attenuation coefficient)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| In-depth analysis, main analysis | 0.001851 [0.001362, 0.00234] | 6013 |
| Adjusted analysis, sensitivity analysis | -0.004495 [-0.008196, -0.0007942] | 200 |

**Femoral shaft bone mineral density → Liver fat content (ultrasound attenuation coefficient)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| In-depth analysis, main analysis | 0.04607 [0.03001, 0.06214] | 6013 |
| Adjusted analysis, another form of the exposure measure | -0.04572 [-0.07124, -0.0202] | 200 |
| Adjusted analysis, sensitivity analysis | -0.01178 [-0.02348, -7.145e-5] | 200 |

**Visceral adipose tissue mass → CGM glucose standard deviation**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | 0.1369 [0.08471, 0.189] | 5668 |
| Adjusted analysis, sensitivity analysis | -0.9852 [-1.846, -0.1141] | 378 |
| Adjusted analysis, sensitivity analysis | -0.9852 [-1.854, -0.1151] | 378 |
| Adjusted analysis, sensitivity analysis | -1.668 [-3.331, -0.005041] | 180 |

**3-hydroxybutyrate (NMR metabolomics) → CGM mean of daily glucose differences**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.1582 [-0.2061, -0.1102] | 1176 |

**Total lipoprotein particle concentration (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient)**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| In-depth analysis, main analysis | -7.425 [-10.85, -3.997] | 993 |
| Adjusted analysis, sensitivity analysis | 0.03359 [0.003226, 0.06395] | 31 |

**Diacylglycerol 34:2 (serum lipidomics) → HDL cholesterol**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | -2.094 [-2.958, -1.23] | 1141 |

**Lumbar spine L1-L2 age-matched bone density percentage → Liver ultrasound speed of sound**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Adjusted analysis, main analysis | 1.443 [0.6035, 2.282] | 1791 |
| Initial screen, main analysis | -0.1007 [-0.1239, -0.07743] | 7314 |
| Adjusted analysis, core adjustment only | -1.52 [-1.98, -1.059] | 5875 |
| Adjusted analysis, core adjustment only | -1.977 [-3.612, -0.3427] | 427 |

**Whole-body lean mass → CGM glucose coefficient of variation**

| Analysis | Estimate [95% CI] | n |
| --- | --- | ---: |
| Initial screen, main analysis | -0.09735 [-0.1476, -0.04713] | 5744 |
