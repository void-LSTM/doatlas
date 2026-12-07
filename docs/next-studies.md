# Data gaps and next studies

[中文](next-studies_zh.md)

Which questions could not be estimated and why, how to close each gap, and which suggestive results deserve more data.

<a id="gaps"></a>

## Why questions were not estimable

| Gap | Questions | Meaning | What would close it |
| --- | ---: | --- | --- |
| Data gap: the two measures were never taken in the same participants | 228 | No participant had both measurements in the time frame the design required. | Measure both in the same participants, or find a cohort that measured both. |
| Data gap: too little variation or too few cases | 3,094 | A measure barely varied, or a category or outcome had too few participants to compare. | Larger or enriched samples, such as disease or case–control cohorts. |
| Data gap: too few participants for the adjusted model | 107 | The participants with both measures were too few for the number of adjustment variables. | More participants, or a smaller adjustment set. |
| Data gap: timing or follow-up missing | 56 | Measurement dates or follow-up visits needed for the time order were missing. | Dated repeat visits and follow-up. |
| Data gap: estimate withheld because it rested on fewer than 10 participants | 465 | The analysis ran, but its estimate rested on fewer than 10 participants and was not exported. | Larger or enriched samples, such as disease or case–control cohorts. |
| No usable result returned | 111 | No usable result of the question was returned. | Rerun the analysis. |
| **Total** | **4,061** |  |  |

<a id="missing-co-measurements"></a>

## Missing co-measurements

Among the 228 questions whose two measures were never taken in the same participants, these exposure and outcome families are the most frequent pairs (top 25).

| Exposure family | Outcome family | Questions |
| --- | --- | ---: |
| Questionnaire/other | Blood haematology | 20 |
| Questionnaire/other | NMR metabolomics | 16 |
| Questionnaire/other | Diagnosed conditions | 14 |
| Oral microbiome | Blood pressure | 12 |
| Questionnaire/other | Questionnaire/other | 11 |
| Questionnaire/other | Blood lipids | 10 |
| Questionnaire/other | CGM glycaemic profile | 8 |
| Questionnaire/other | Blood other | 8 |
| Questionnaire/other | Blood renal | 8 |
| Questionnaire/other | Liver ultrasound | 6 |
| Sleep (home sleep test) | NMR metabolomics | 4 |
| Adiposity & body size | Diagnosed conditions | 3 |
| Blood haematology | ECG | 3 |
| Blood haematology | NMR metabolomics | 3 |
| Blood hormones | Adiposity & body size | 3 |
| Lifestyle & diet | Arterial stiffness/vascular | 3 |
| Oral microbiome | Questionnaire/other | 3 |
| Questionnaire/other | ECG | 3 |
| Questionnaire/other | Arterial stiffness/vascular | 3 |
| Questionnaire/other | Blood liver enzymes | 3 |
| ECG | NMR metabolomics | 2 |
| ECG | Adiposity & body size | 2 |
| Adiposity & body size | NMR metabolomics | 2 |
| Adiposity & body size | Adiposity & body size | 2 |
| Adiposity & body size | Blood haematology | 2 |

<a id="suggestive"></a>

## Is the existing evidence meaningful?

479 suggestive results are nominally significant but not yet confirmed by the adjusted analyses. The next step for each is a confirmatory sample: the participants needed for 80% power at two-sided α = 0.05 and α = 0.001, from the observed partial r by Fisher's z, n = ((z<sub>1−α/2</sub> + z<sub>0.8</sub>) / atanh(r))² + 3 + k, where k is the number of adjustment covariates the analysis exported. These are rough planning figures from an observed effect, not power analyses of a designed study; observed effects tend to be inflated, so real needs may be larger. 349 results have a usable r; the others show “—”. Rows are sorted by the participants needed at α = 0.05.

| Exposure → (mediators →) outcome | Axis | Evidence type | Partial r | n | k | Needed (α = 0.05) | Needed (α = 0.001) |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → Blood urea | Kidney and hormones | Partly time-ordered association † | 0.4829 | 47 | 2 | 34 | 67 |
| Large LDL particle concentration (NMR metabolomics) → Glycated hemoglobin | Lipid–glucose axis | Partly time-ordered association † | 0.4467 | 57 | 2 | 39 | 79 |
| Visceral adipose tissue area → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.4486 | 7255 | 2 | 39 | 79 |
| Free cholesterol in very large HDL (NMR metabolomics) → Hematocrit | Blood and inflammation | Partly time-ordered association † | -0.4179 | 41 | 2 | 45 | 92 |
| Mean HDL particle diameter (NMR metabolomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | -0.4174 | 60 | 2 | 45 | 92 |
| Phospholipids in large VLDL (NMR metabolomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.3713 | 1439 | 2 | 57 | 118 |
| Android fat mass → Diastolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.3574 | 6513 | 2 | 62 | 128 |
| Small VLDL particle concentration (NMR metabolomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | 0.3444 | 60 | 2 | 66 | 138 |
| Visceral adipose tissue volume → Diastolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.3443 | 6433 | 2 | 66 | 138 |
| Serum uric acid → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Time-ordered association | -0.377 | 54 | 16 | 69 | 128 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → HDL cholesterol | Lipid metabolism | Partly time-ordered association † | -0.3337 | 158 | 2 | 71 | 147 |
| Daily CGM hyperglycemia index → Blood urea | Kidney and hormones | Partly time-ordered association † | -0.3318 | 163 | 2 | 72 | 149 |
| Diacylglycerol 34:1 (serum lipidomics) → White blood cell count | Blood and inflammation | Partly time-ordered association † | 0.3248 | 133 | 2 | 75 | 156 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → HDL cholesterol | Lipid metabolism | Partly time-ordered association † | 0.3053 | 147 | 2 | 84 | 177 |
| Diacylglycerol 36:2 (serum lipidomics) → HDL cholesterol | Lipid metabolism | Partly time-ordered association † | -0.3042 | 172 | 2 | 85 | 178 |
| Trunk total mass → Femoral neck bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.2881 | 8370 | 2 | 95 | 200 |
| Resting ECG heart rate → Alanine aminotransferase | Metabolic–liver axis | Time-ordered association | 0.3055 | 73 | 17 | 99 | 192 |
| Whole-body lean mass → Lumbar spine L1-L4 T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.282 | 8273 | 2 | 99 | 209 |
| Lysophosphatidylethanolamine 18:0 (serum lipidomics) → HDL cholesterol | Lipid metabolism | Partly time-ordered association † | 0.2761 | 161 | 2 | 103 | 218 |
| Visceral adipose tissue area → Systolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.2711 | 6431 | 2 | 107 | 226 |
| Body mass index → Femoral neck bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.2634 | 8454 | 2 | 113 | 240 |
| Gut species Ruminococcus gnavus → Red cell distribution width | Microbiome–host axis | Partly time-ordered association † | -0.2606 | 170 | 2 | 116 | 245 |
| Combined arms fat mass → Triglycerides | Lipid metabolism | Partly time-ordered association † | 0.252 | 82 | 2 | 124 | 263 |
| Lysophosphatidylethanolamine 16:0 (serum lipidomics) → HDL cholesterol | Lipid metabolism | Partly time-ordered association † | 0.2434 | 161 | 2 | 133 | 282 |
| Subcutaneous adipose tissue area → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Time-ordered association | 0.2567 | 127 | 16 | 133 | 267 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → Red blood cell count | Blood and inflammation | Partly time-ordered association † | 0.2421 | 194 | 2 | 134 | 285 |
| Whole-body lean mass → Ankle-brachial index | Cardiometabolic–vascular axis | Time-ordered association | -0.2544 | 92 | 17 | 137 | 273 |
| Whole-body fat mass → Total hip (proximal femur) bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.2359 | 8370 | 2 | 141 | 301 |
| Phosphatidylserine 36:0 (serum lipidomics) → Triglycerides | Lipid metabolism | Partly time-ordered association † | 0.2347 | 160 | 2 | 143 | 304 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Alanine aminotransferase | Metabolic–liver axis | Partly time-ordered association † | -0.2329 | 151 | 2 | 145 | 309 |
| Lysophosphatidylethanolamine 18:0 (serum lipidomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | -0.2316 | 204 | 2 | 147 | 312 |
| Half-trunk (left/right) fat mass, total-body DXA → Triglycerides | Lipid metabolism | Partly time-ordered association † | 0.2287 | 82 | 2 | 150 | 320 |
| Lysophosphatidylcholine 18:0 (serum lipidomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | -0.2268 | 179 | 2 | 153 | 326 |
| Diacylglycerol 34:1 (serum lipidomics) → Red blood cell count | Blood and inflammation | Partly time-ordered association † | 0.2248 | 165 | 2 | 156 | 332 |
| Gut species Eggerthella lenta → CGM time in range 70-180 mg/dL | Microbiome–host axis | Partly time-ordered association † | 0.2243 | 208 | 2 | 156 | 333 |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.2235 | 1333 | 2 | 157 | 336 |
| Phosphatidylcholine ether 34:1 (serum lipidomics) → Alanine aminotransferase | Metabolic–liver axis | Partly time-ordered association † | -0.2217 | 174 | 2 | 160 | 342 |
| Body mass index → Lumbar spine L1-L4 T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.2166 | 8357 | 2 | 168 | 358 |
| Small HDL particle concentration (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.2158 | 1333 | 2 | 169 | 361 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Serum uric acid | Kidney and hormones | Partly time-ordered association † | -0.2142 | 180 | 2 | 171 | 366 |
| Diacylglycerol 34:2 (serum lipidomics) → Ferritin | Blood and inflammation | Partly time-ordered association † | 0.2129 | 201 | 2 | 173 | 371 |
| Subcutaneous adipose tissue area → Systolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.2179 | 145 | 15 | 179 | 367 |
| Gut species Hungatella hathewayi → Triglycerides | Microbiome–host axis | Partly time-ordered association † | 0.2062 | 172 | 2 | 185 | 396 |
| Neck circumference → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.2049 | 1805 | 2 | 187 | 401 |
| Half-trunk (left/right) fat mass, total-body DXA → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.2038 | 6974 | 2 | 189 | 405 |
| Phosphatidylcholine 34:1 (serum lipidomics) → CGM time in range 63-140 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.2 | 177 | 2 | 196 | 421 |
| CGM continuous overall net glycemic action → White blood cell count | Blood and inflammation | Partly time-ordered association † | 0.1999 | 190 | 2 | 197 | 421 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Glycated hemoglobin | Lipid–glucose axis | Partly time-ordered association † | -0.1991 | 188 | 2 | 198 | 425 |
| Diacylglycerol 34:1 (serum lipidomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | 0.1984 | 182 | 2 | 200 | 428 |
| Spine bone mineral content on whole-body DXA → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.1976 | 7398 | 2 | 201 | 431 |
| Acetoacetate (NMR metabolomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | -0.1966 | 1314 | 2 | 203 | 436 |
| Gut species Methanobrevibacter smithii → Red blood cell count | Microbiome–host axis | Partly time-ordered association † | -0.1906 | 211 | 2 | 216 | 464 |
| Triglycerides in LDL (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.1895 | 1241 | 2 | 219 | 469 |
| Visceral adipose tissue mass → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.1893 | 6891 | 2 | 219 | 471 |
| CGM between-day standard deviation adjusted for daily means → White blood cell count | Blood and inflammation | Partly time-ordered association † | 0.1892 | 190 | 2 | 220 | 471 |
| Half-body (left/right) fat mass, total-body DXA → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.1878 | 6974 | 2 | 223 | 478 |
| Gut genus Alistipes → Hyperlipoproteinaemia (ICD-11 5C80 record) | Microbiome–host axis | Partly time-ordered association † | 0.1869 | 312 | 2 | 225 | 483 |
| Large HDL particle concentration (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | 0.1865 | 1241 | 2 | 226 | 485 |
| VLDL particle concentration (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.1834 | 1241 | 2 | 234 | 502 |
| Lysophosphatidylcholine 20:0 (serum lipidomics) → Platelet count | Blood and inflammation | Partly time-ordered association † | -0.1823 | 221 | 2 | 236 | 508 |
| Body mass index → Resting ECG heart rate | Cardiometabolic–vascular axis | Time-ordered association | 0.1853 | 180 | 19 | 246 | 508 |
| CGM time above 180 mg/dL → Serum uric acid | Kidney and hormones | Partly time-ordered association † | -0.1742 | 250 | 2 | 259 | 557 |
| Oxygen desaturation index → Liver ultrasound speed of sound | Sleep–cardiometabolic axis | Partly time-ordered association † | -0.1722 | 930 | 2 | 265 | 570 |
| Gynoid fat mass → Systolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.1727 | 206 | 15 | 276 | 579 |
| Whole-body tissue fat percentage → Hyperlipoproteinaemia (ICD-11 5C80 record) | Diagnosed conditions | Partly time-ordered association † | 0.1653 | 640 | 2 | 288 | 619 |
| Whole-body fat mass → Lumbar spine L1-L4 bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.1629 | 8273 | 2 | 296 | 637 |
| Acetoacetate (NMR metabolomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | -0.1626 | 1333 | 2 | 297 | 640 |
| Trunk fat mass → Systolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.166 | 209 | 15 | 298 | 627 |
| Acetoacetate (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.1616 | 1333 | 2 | 301 | 648 |
| Phosphatidylcholine ether 34:1 (serum lipidomics) → Hypertensive disease (ICD-11 BA00-BA04 record) | Diagnosed conditions | Partly time-ordered association † | -0.1592 | 432 | 2 | 310 | 668 |
| Apolipoprotein B (NMR metabolomics) → Diastolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.158 | 1438 | 2 | 315 | 678 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.158 | 4878 | 2 | 315 | 678 |
| Respiratory disturbance index → Liver ultrasound speed of sound | Sleep–cardiometabolic axis | Partly time-ordered association † | -0.1565 | 928 | 2 | 321 | 691 |
| Cholesteryl ester 22:6 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.1526 | 5385 | 2 | 337 | 727 |
| Combined arms fat mass → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.1519 | 6974 | 2 | 340 | 734 |
| Pyruvate (NMR metabolomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | 0.1494 | 1331 | 2 | 352 | 759 |
| Whole-body region fat percentage → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.1484 | 6974 | 2 | 357 | 769 |
| Mean VLDL particle diameter (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.144 | 1333 | 2 | 379 | 817 |
| Vitamin D → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | 0.1418 | 3453 | 2 | 390 | 843 |
| Cholesteryl esters as a percentage of total lipids in medium VLDL (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | -0.1406 | 1333 | 2 | 397 | 858 |
| Hip circumference → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Time-ordered association | 0.1426 | 236 | 21 | 405 | 853 |
| Cholesterol as a percentage of total lipids in medium VLDL (NMR metabolomics) → Diastolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | -0.139 | 1438 | 2 | 406 | 877 |
| Diacylglycerol 32:1 (serum lipidomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.1377 | 1495 | 2 | 414 | 895 |
| Total lipoprotein particle concentration (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.1358 | 1333 | 2 | 426 | 920 |
| Total lipids in small HDL (NMR metabolomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | 0.135 | 1333 | 2 | 431 | 931 |
| Acetoacetate (NMR metabolomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | -0.1345 | 1333 | 2 | 434 | 938 |
| White blood cell count → Waist-to-hip ratio → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Pathway test † | 0.134 | 6717 | 2 | 438 | 945 |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.1331 | 1314 | 2 | 443 | 958 |
| Triglycerides as a percentage of total lipids in very large HDL (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.1314 | 1333 | 2 | 455 | 984 |
| Cholesterol as a percentage of total lipids in large VLDL (NMR metabolomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | -0.1293 | 1333 | 2 | 470 | 1,015 |
| Total lipids in large VLDL (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.1285 | 1333 | 2 | 476 | 1,029 |
| Body weight → Systolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.1277 | 505 | 13 | 492 | 1,052 |
| Trunk fat mass → Diastolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.1275 | 354 | 18 | 499 | 1,060 |
| Pyruvate (NMR metabolomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.1246 | 1312 | 2 | 506 | 1,094 |
| Small LDL particle concentration (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.1241 | 1333 | 2 | 510 | 1,103 |
| Apolipoprotein B to apolipoprotein A1 ratio (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.1236 | 1333 | 2 | 514 | 1,112 |
| Apolipoprotein B (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.1234 | 1333 | 2 | 516 | 1,115 |
| Monounsaturated fatty acids as a percentage of total fatty acids (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.1224 | 1333 | 2 | 524 | 1,135 |
| Total femur mean age-matched bone density percentage → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.121 | 7383 | 2 | 537 | 1,161 |
| Daily CGM time above 140 mg/dL → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.1204 | 1467 | 2 | 541 | 1,171 |
| Mean HDL particle diameter (NMR metabolomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.1201 | 1333 | 2 | 544 | 1,177 |
| Gynoid tissue fat percentage → Hyperlipoproteinaemia (ICD-11 5C80 record) | Diagnosed conditions | Partly time-ordered association † | 0.1196 | 640 | 2 | 549 | 1,188 |
| Diacylglycerol 32:1 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.1188 | 1495 | 2 | 556 | 1,203 |
| Diacylglycerol 34:1 (serum lipidomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.1184 | 4492 | 2 | 560 | 1,211 |
| Lysophosphatidylethanolamine 20:4 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | -0.1179 | 3490 | 2 | 565 | 1,223 |
| Diacylglycerol 32:1 (serum lipidomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | 0.1176 | 1495 | 2 | 568 | 1,228 |
| Phosphatidylcholine 40:5 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.1173 | 2103 | 2 | 571 | 1,236 |
| Lysophosphatidylethanolamine 18:2 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.1171 | 5451 | 2 | 572 | 1,239 |
| Phosphatidylcholine 32:1 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.1167 | 5547 | 2 | 576 | 1,248 |
| Phosphatidylcholine ether 34:1 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.1166 | 5069 | 2 | 577 | 1,249 |
| Half-body (left/right) total mass, total-body DXA → Hyperlipoproteinaemia (ICD-11 5C80 record) | Diagnosed conditions | Partly time-ordered association † | 0.1164 | 640 | 2 | 580 | 1,255 |
| Hand grip strength → Femoral neck bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.1156 | 8440 | 2 | 588 | 1,273 |
| Total cholines (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.115 | 1333 | 2 | 594 | 1,286 |
| Subcutaneous adipose tissue volume → Ankle systolic pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.1157 | 343 | 16 | 601 | 1,284 |
| CGM hyperglycemia index → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.1138 | 1467 | 2 | 606 | 1,312 |
| Cholesteryl ester 22:6 (serum lipidomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.1137 | 5385 | 2 | 607 | 1,315 |
| Gut species Methanobrevibacter smithii → Liver ultrasound speed of sound | Microbiome–host axis | Partly time-ordered association † | 0.1135 | 1481 | 2 | 610 | 1,320 |
| 3-hydroxybutyrate (NMR metabolomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | -0.1122 | 1191 | 2 | 624 | 1,351 |
| Cholesteryl esters as a percentage of total lipids in small VLDL (NMR metabolomics) → Diastolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | -0.1113 | 1438 | 2 | 634 | 1,372 |
| Phosphatidylcholine 38:2 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.1111 | 3622 | 2 | 636 | 1,377 |
| Pyruvate (NMR metabolomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | 0.111 | 1331 | 2 | 638 | 1,380 |
| Cholesterol as a percentage of total lipids in small LDL (NMR metabolomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | 0.1108 | 1333 | 2 | 639 | 1,385 |
| Phosphatidylcholine ether 34:1 (serum lipidomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | -0.1102 | 5069 | 2 | 647 | 1,400 |
| Remnant cholesterol (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.107 | 1333 | 2 | 686 | 1,485 |
| Diacylglycerol 34:1 (serum lipidomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | 0.1062 | 4552 | 2 | 696 | 1,508 |
| Hip circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.1063 | 417 | 15 | 708 | 1,519 |
| Mean LDL particle diameter (NMR metabolomics) → Femoral neck T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.1038 | 1234 | 2 | 729 | 1,580 |
| Trunk total mass → Phospholipids as a percentage of total lipids in medium LDL (NMR metabolomics) → Femoral neck bone mineral density | Body composition, bone and muscle | Pathway test † | -0.1031 | 1229 | 2 | 738 | 1,600 |
| Mean LDL particle diameter (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | -0.103 | 1333 | 2 | 739 | 1,602 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.1027 | 4805 | 2 | 744 | 1,612 |
| VLDL cholesterol (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.1027 | 1333 | 2 | 745 | 1,614 |
| Lactate (NMR metabolomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.102 | 1313 | 2 | 754 | 1,635 |
| Triglycerides as a percentage of total lipids in large VLDL (NMR metabolomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.1003 | 1439 | 2 | 780 | 1,690 |
| Large LDL particle concentration (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.09893 | 1333 | 2 | 802 | 1,739 |
| Total branched-chain amino acids (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.09895 | 1333 | 2 | 802 | 1,738 |
| Phosphatidylcholine 34:0 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.09807 | 2015 | 2 | 816 | 1,769 |
| VLDL particle concentration (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.09761 | 1333 | 2 | 824 | 1,786 |
| Cholesteryl esters as a percentage of total lipids in large LDL (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.09714 | 1333 | 2 | 832 | 1,804 |
| Acetoacetate (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.09688 | 1333 | 2 | 837 | 1,813 |
| Phosphatidylcholine ether 34:1 (serum lipidomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | -0.09662 | 5069 | 2 | 841 | 1,823 |
| Body weight → Apnea-hypopnea index | Sleep–cardiometabolic axis | Partly time-ordered association | 0.09744 | 398 | 18 | 843 | 1,809 |
| Triglycerides in VLDL (NMR metabolomics) → CGM mean of daily glucose differences | Lipid–glucose axis | Partly time-ordered association † | 0.09642 | 1314 | 2 | 845 | 1,831 |
| Weekly cereal intake → Body mass index → Femoral neck T-score | Body composition, bone and muscle | Pathway test † | -0.09579 | 6118 | 2 | 856 | 1,855 |
| Absolute neutrophil count → Lumbar spine L1-L4 T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.09537 | 6249 | 2 | 863 | 1,871 |
| Total lipids in very small VLDL (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.09392 | 1241 | 2 | 890 | 1,930 |
| Phospholipids in small HDL (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.0932 | 1241 | 2 | 904 | 1,960 |
| Cholesterol in IDL (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.09282 | 1333 | 2 | 911 | 1,976 |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | 0.09056 | 1333 | 2 | 957 | 2,076 |
| Mean HDL particle diameter (NMR metabolomics) → Total femur T-score | Body composition, bone and muscle | Partly time-ordered association † | -0.09052 | 1234 | 2 | 958 | 2,078 |
| Mean HDL particle diameter (NMR metabolomics) → Total hip (proximal femur) bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.09052 | 1234 | 2 | 958 | 2,078 |
| Cholesterol in IDL (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.08946 | 1333 | 2 | 981 | 2,128 |
| Diacylglycerol 32:1 (serum lipidomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | 0.08934 | 1495 | 2 | 984 | 2,133 |
| Phosphatidylethanolamine 36:1 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.08926 | 5805 | 2 | 985 | 2,137 |
| Pulmonary function test result normality → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.08927 | 487 | 2 | 985 | 2,137 |
| Apolipoprotein A1 (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | 0.08868 | 1241 | 2 | 998 | 2,165 |
| Vitamin D → Waist-to-hip ratio → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Pathway test † | -0.08791 | 3444 | 2 | 1,016 | 2,203 |
| Phosphatidylethanolamine 34:2 (serum lipidomics) → CGM time in range 70-180 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.08765 | 5596 | 2 | 1,022 | 2,217 |
| Medium LDL particle concentration (NMR metabolomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | -0.08725 | 1239 | 2 | 1,031 | 2,237 |
| Phosphatidylethanolamine 36:4 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.08716 | 5795 | 2 | 1,033 | 2,242 |
| Phosphatidylglycerol 34:0 (serum lipidomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.08693 | 2871 | 2 | 1,039 | 2,254 |
| Glycosphingolipid d18:1/C12:0 (serum lipidomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.08619 | 4903 | 2 | 1,057 | 2,293 |
| VLDL particle concentration (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.08597 | 1333 | 2 | 1,062 | 2,304 |
| Apolipoprotein B to apolipoprotein A1 ratio (NMR metabolomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | -0.08452 | 1333 | 2 | 1,099 | 2,384 |
| Triglycerides in very large VLDL (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.08384 | 1333 | 2 | 1,117 | 2,423 |
| Small VLDL particle concentration (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.0821 | 1333 | 2 | 1,165 | 2,528 |
| Phospholipids as a percentage of total lipids in IDL (NMR metabolomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.08066 | 1439 | 2 | 1,207 | 2,618 |
| Sphingomyelins (NMR metabolomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.07976 | 1333 | 2 | 1,234 | 2,678 |
| Triglycerides in VLDL (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.07932 | 1333 | 2 | 1,248 | 2,708 |
| Mean HDL particle diameter (NMR metabolomics) → Whole-body bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.07925 | 1234 | 2 | 1,250 | 2,713 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Total femur T-score | Body composition, bone and muscle | Partly time-ordered association † | -0.07907 | 3372 | 2 | 1,256 | 2,725 |
| Small LDL particle concentration (NMR metabolomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.07899 | 1241 | 2 | 1,258 | 2,731 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → CGM glucose standard deviation | Lipid–glucose axis | Partly time-ordered association † | 0.07866 | 4878 | 2 | 1,269 | 2,754 |
| Triglyceride to phosphoglyceride ratio (NMR metabolomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.07864 | 1333 | 2 | 1,269 | 2,755 |
| Cholesteryl esters in small LDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.07855 | 1241 | 2 | 1,272 | 2,761 |
| Mean LDL particle diameter (NMR metabolomics) → Whole-body bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.0783 | 1234 | 2 | 1,280 | 2,779 |
| Oxygen desaturation index → CGM mean of daily glucose differences | Sleep–cardiometabolic axis | Partly time-ordered association † | 0.07831 | 1289 | 2 | 1,280 | 2,779 |
| Large LDL particle concentration (NMR metabolomics) → Liver elasticity within Q-box | Metabolic–liver axis | Partly time-ordered association † | -0.07811 | 1239 | 2 | 1,287 | 2,793 |
| Apolipoprotein B to apolipoprotein A1 ratio (NMR metabolomics) → Liver elasticity within Q-box | Metabolic–liver axis | Partly time-ordered association † | -0.07805 | 1239 | 2 | 1,289 | 2,797 |
| Apolipoprotein B to apolipoprotein A1 ratio (NMR metabolomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | -0.0779 | 1239 | 2 | 1,294 | 2,808 |
| Large LDL particle concentration (NMR metabolomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | -0.0779 | 1239 | 2 | 1,294 | 2,808 |
| Waist-to-hip ratio → Diastolic blood pressure | Cardiometabolic–vascular axis | Time-ordered association | 0.0782 | 1492 | 13 | 1,295 | 2,797 |
| CGM mean of daily glucose differences → Total femur T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.0778 | 1820 | 2 | 1,297 | 2,815 |
| Diacylglycerol 32:1 (serum lipidomics) → CGM time in range 63-140 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.07758 | 1495 | 2 | 1,304 | 2,831 |
| Total sleep duration in supine position → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association † | -0.07633 | 937 | 2 | 1,348 | 2,925 |
| CGM mean of daily glucose differences → Lumbar spine L1-L4 bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.07586 | 1819 | 2 | 1,364 | 2,961 |
| CGM mean of daily glucose differences → Lumbar spine L1-L4 T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.07586 | 1819 | 2 | 1,364 | 2,961 |
| Oral microbiome Shannon diversity → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association † | 0.07583 | 1299 | 2 | 1,365 | 2,963 |
| Large HDL particle concentration (NMR metabolomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | -0.07535 | 1333 | 2 | 1,383 | 3,002 |
| Subcutaneous adipose tissue mass → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | -0.07457 | 7261 | 2 | 1,412 | 3,065 |
| Phosphatidylethanolamine 34:2 (serum lipidomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | 0.07448 | 5596 | 2 | 1,415 | 3,072 |
| Liver ultrasound speed of sound → Lumbar spine L1-L4 bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.07437 | 7591 | 2 | 1,419 | 3,081 |
| Lysophosphatidylcholine 17:1 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.07424 | 4303 | 2 | 1,424 | 3,092 |
| Rapid eye movement sleep percentage → CGM mean amplitude of glycemic excursions | Sleep–cardiometabolic axis | Partly time-ordered association † | -0.07386 | 1329 | 2 | 1,439 | 3,124 |
| CGM glucose management indicator → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.07382 | 1466 | 2 | 1,441 | 3,128 |
| CGM-estimated HbA1c → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.07382 | 1466 | 2 | 1,441 | 3,128 |
| CGM hourly glucose area under the curve → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.07357 | 1466 | 2 | 1,451 | 3,149 |
| Phosphatidylserine 36:0 (serum lipidomics) → Total hip (proximal femur) bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.07291 | 4050 | 2 | 1,477 | 3,206 |
| Free cholesterol in large LDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.07212 | 993 | 2 | 1,509 | 3,277 |
| Free tricosylic acid 23:0 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.07208 | 5700 | 2 | 1,511 | 3,280 |
| Phosphatidylinositol 36:4 (serum lipidomics) → CGM glucose | Lipid–glucose axis | Partly time-ordered association † | 0.07068 | 3611 | 2 | 1,571 | 3,412 |
| Vitamin D → Lumbar spine L1-L4 bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.07041 | 3568 | 2 | 1,584 | 3,438 |
| Free cholesterol in small HDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.06949 | 993 | 2 | 1,626 | 3,530 |
| Cholesteryl esters in IDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.06927 | 993 | 2 | 1,636 | 3,552 |
| Liver fat content (ultrasound attenuation coefficient) → CGM glucose coefficient of variation | Glucose regulation | Partly time-ordered association † | 0.06921 | 5930 | 2 | 1,639 | 3,559 |
| Free cholesterol as a percentage of total lipids in large VLDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.06888 | 993 | 2 | 1,654 | 3,593 |
| Phosphatidylcholine 34:3 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.06875 | 5179 | 2 | 1,661 | 3,606 |
| Cholesterol in IDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.06814 | 993 | 2 | 1,691 | 3,672 |
| CGM glucose management indicator → Femoral neck bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | 0.06751 | 1842 | 2 | 1,722 | 3,741 |
| Very small VLDL particle concentration (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0674 | 993 | 2 | 1,728 | 3,752 |
| Phosphatidylserine 39:1 (serum lipidomics) → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | 0.06732 | 3670 | 2 | 1,732 | 3,762 |
| Free cholesterol in LDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.06637 | 993 | 2 | 1,782 | 3,870 |
| Android tissue fat percentage → CGM mean of daily glucose differences | Glucose regulation | Partly time-ordered association † | 0.06598 | 5664 | 2 | 1,803 | 3,916 |
| Linoleic acid (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0658 | 993 | 2 | 1,813 | 3,937 |
| Lysophosphatidylethanolamine 18:0 (serum lipidomics) → Total femur T-score | Body composition, bone and muscle | Partly time-ordered association † | -0.06524 | 3862 | 2 | 1,844 | 4,006 |
| Lysophosphatidylethanolamine 18:0 (serum lipidomics) → Total hip (proximal femur) bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.06524 | 3862 | 2 | 1,844 | 4,006 |
| Gut species Eubacterium siraeum → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association † | -0.06467 | 1482 | 2 | 1,877 | 4,077 |
| Obesity class (curated component) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.06435 | 1169 | 2 | 1,896 | 4,118 |
| Liver fat content (ultrasound attenuation coefficient) → CGM glucose standard deviation | Glucose regulation | Partly time-ordered association † | 0.06422 | 5930 | 2 | 1,903 | 4,134 |
| Systolic blood pressure → Waist circumference | Body composition, bone and muscle | Time-ordered association | 0.06445 | 1297 | 16 | 1,904 | 4,119 |
| Omega-6 fatty acids (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.06409 | 993 | 2 | 1,911 | 4,151 |
| Polyunsaturated fatty acids (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.06406 | 993 | 2 | 1,913 | 4,155 |
| Free cholesterol in IDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | -0.06397 | 1241 | 2 | 1,918 | 4,167 |
| Cholesterol as a percentage of total lipids in large VLDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.06377 | 993 | 2 | 1,930 | 4,193 |
| Sphingomyelin d18:1/C24:0 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.06367 | 3353 | 2 | 1,937 | 4,207 |
| Free fatty acid 18:1 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.06327 | 5182 | 2 | 1,961 | 4,259 |
| Mean LDL particle diameter (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | -0.0629 | 1241 | 2 | 1,984 | 4,310 |
| Free lignoceric acid 24:0 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | -0.06288 | 4242 | 2 | 1,986 | 4,313 |
| Total esterified cholesterol (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.0628 | 993 | 2 | 1,991 | 4,324 |
| Triacylglycerol 56:9 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.06269 | 3875 | 2 | 1,997 | 4,338 |
| Phosphatidylethanolamine 34:2 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.0625 | 5596 | 2 | 2,010 | 4,365 |
| Ceramide d18:1/C12:0 (serum lipidomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | 0.06187 | 2892 | 2 | 2,051 | 4,454 |
| Phosphatidylcholine 32:3 (serum lipidomics) → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.06173 | 5318 | 2 | 2,060 | 4,474 |
| Sphingomyelin d18:1/C18:0 (serum lipidomics) → CGM glucose coefficient of variation | Lipid–glucose axis | Partly time-ordered association † | -0.06114 | 5335 | 2 | 2,100 | 4,561 |
| Total lipids in small LDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.06095 | 1241 | 2 | 2,113 | 4,590 |
| Daily coffee intake → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.06037 | 7054 | 2 | 2,154 | 4,680 |
| Combined arms lean mass → CGM glucose coefficient of variation | Glucose regulation | Partly time-ordered association † | -0.06008 | 5744 | 2 | 2,175 | 4,724 |
| Apolipoprotein B (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.05995 | 1241 | 2 | 2,184 | 4,745 |
| Phosphatidylserine 36:0 (serum lipidomics) → Femoral neck T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.05975 | 4050 | 2 | 2,198 | 4,776 |
| LDL cholesterol → Systolic blood pressure | Cardiometabolic–vascular axis | Partly time-ordered association † | 0.05909 | 7710 | 2 | 2,248 | 4,884 |
| Absolute neutrophil count → Femoral neck T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.05832 | 6308 | 2 | 2,308 | 5,014 |
| Total lipids in lipoprotein particles (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.05793 | 1241 | 2 | 2,339 | 5,082 |
| Total lipids in medium LDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.05793 | 1241 | 2 | 2,339 | 5,081 |
| Lysophosphatidylethanolamine 16:0 (serum lipidomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | 0.05781 | 3954 | 2 | 2,349 | 5,103 |
| Gut genus GGB9707 → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association | -0.05765 | 1482 | 2 | 2,362 | 5,131 |
| Gut genus Microbacterium → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association † | -0.05763 | 1482 | 2 | 2,363 | 5,135 |
| Gut genus GGB9644 → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association | -0.05754 | 1482 | 2 | 2,371 | 5,152 |
| Sphingomyelin d18:1/C18:0 (serum lipidomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | -0.05735 | 5335 | 2 | 2,387 | 5,186 |
| Small LDL particle concentration (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.05679 | 1241 | 2 | 2,434 | 5,288 |
| Triglycerides in large HDL (NMR metabolomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.05674 | 1241 | 2 | 2,438 | 5,297 |
| Gut genus Methanobrevibacter → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association † | -0.05668 | 1482 | 2 | 2,443 | 5,309 |
| Visceral adipose tissue area → Liver ultrasound speed of sound → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | 0.05658 | 6267 | 2 | 2,452 | 5,328 |
| Lysophosphatidylethanolamine 18:0 (serum lipidomics) → Liver elasticity: across-Q-box summary of the per-Q-box mean | Metabolic–liver axis | Partly time-ordered association † | 0.0564 | 3954 | 2 | 2,468 | 5,362 |
| Combined legs tissue mass → CGM glucose coefficient of variation | Glucose regulation | Partly time-ordered association † | -0.05612 | 5744 | 2 | 2,493 | 5,416 |
| Gut genus GGB9635 → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association | -0.0554 | 1482 | 2 | 2,557 | 5,557 |
| Visceral adipose tissue volume → Liver ultrasound speed of sound → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | 0.05496 | 6267 | 2 | 2,599 | 5,647 |
| HDL cholesterol → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Partly time-ordered association † | -0.05451 | 7182 | 2 | 2,642 | 5,741 |
| Gut species Dorea formicigenerans → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association † | 0.05428 | 1482 | 2 | 2,664 | 5,789 |
| Liver elasticity within Q-box → CGM glucose interquartile range | Glucose regulation | Partly time-ordered association † | 0.0534 | 5931 | 2 | 2,752 | 5,981 |
| Coenzyme Q10 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.05299 | 5450 | 2 | 2,796 | 6,075 |
| Hand grip strength → Body mass index | Body composition, bone and muscle | Partly time-ordered association † | 0.05293 | 10322 | 2 | 2,802 | 6,088 |
| Phosphatidylserine 36:1 (serum lipidomics) → CGM mean amplitude of glycemic excursions | Lipid–glucose axis | Partly time-ordered association † | 0.05286 | 5580 | 2 | 2,809 | 6,105 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Femoral neck bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.05267 | 3372 | 2 | 2,829 | 6,148 |
| Glucosylceramide d18:1/C22:0 (serum lipidomics) → Total femur T-score | Body composition, bone and muscle | Partly time-ordered association † | 0.05248 | 3692 | 2 | 2,850 | 6,195 |
| Whole-body tissue fat percentage → CGM mean of daily glucose differences | Glucose regulation | Partly time-ordered association † | 0.05202 | 5664 | 2 | 2,900 | 6,303 |
| Upper femoral neck Z-score → Liver ultrasound speed of sound | Metabolic–liver axis | Partly time-ordered association † | -0.05163 | 7414 | 2 | 2,944 | 6,398 |
| Abdominal pain restricted to menstrual bleeding → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.05111 | 1618 | 1 | 3,004 | 6,530 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | -0.05112 | 4437 | 2 | 3,004 | 6,528 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Lumbar spine L1-L4 bone mineral density | Body composition, bone and muscle | Partly time-ordered association † | -0.04988 | 3339 | 2 | 3,155 | 6,856 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → Lumbar spine L1-L4 T-score | Body composition, bone and muscle | Partly time-ordered association † | -0.04988 | 3339 | 2 | 3,155 | 6,856 |
| Whole-body fat mass → CGM mean of daily glucose differences | Glucose regulation | Partly time-ordered association † | 0.0493 | 5664 | 2 | 3,230 | 7,020 |
| Combined legs lean mass → CGM glucose coefficient of variation | Glucose regulation | Partly time-ordered association † | -0.04914 | 5744 | 2 | 3,250 | 7,064 |
| Phosphatidylinositol 38:5 (serum lipidomics) → CGM glucose interquartile range | Lipid–glucose axis | Partly time-ordered association † | 0.04901 | 4351 | 2 | 3,268 | 7,102 |
| Gut genus Clostridium → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association | 0.04852 | 2076 | 2 | 3,335 | 7,248 |
| Gut species Akkermansia muciniphila → Liver fat content (ultrasound attenuation coefficient) | Microbiome–host axis | Partly time-ordered association | -0.04529 | 2091 | 2 | 3,827 | 8,318 |
| Diacylglycerol 34:1 (serum lipidomics) → CGM time in range 63-140 mg/dL | Lipid–glucose axis | Partly time-ordered association † | -0.04367 | 4552 | 2 | 4,116 | 8,947 |
| Phosphatidylserine 44:3 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.0436 | 3971 | 2 | 4,129 | 8,976 |
| Triacylglycerol 58:11 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.04263 | 2569 | 2 | 4,319 | 9,389 |
| Number of close relatives with hypertension → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.04255 | 2538 | 2 | 4,335 | 9,423 |
| Ongoing menstruation → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.04242 | 2832 | 2 | 4,363 | 9,485 |
| Lactosylceramide d18:1/C16:0 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | -0.04224 | 4194 | 2 | 4,399 | 9,564 |
| Red blood cell count → CGM glucose interquartile range | Glucose regulation | Partly time-ordered association † | 0.04224 | 7628 | 2 | 4,400 | 9,566 |
| Resting ECG heart rate → Alanine aminotransferase → Liver elasticity within Q-box | Metabolic–liver axis | Pathway test † | 0.0421 | 5162 | 2 | 4,428 | 9,626 |
| Phosphatidylserine 38:3 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.04208 | 2737 | 2 | 4,432 | 9,636 |
| Current menstrual cycle status (women, supplementary health questionnaire) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.04142 | 2832 | 2 | 4,576 | 9,948 |
| Hyperlipoproteinaemia (ICD-11 5C80 record) → CGM glucose standard deviation | Glucose regulation | Partly time-ordered association † | 0.04077 | 8847 | 2 | 4,721 | 10,265 |
| Phosphatidylcholine 34:4 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.04023 | 2713 | 2 | 4,851 | 10,546 |
| Free fatty acid 18:2 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.04015 | 2989 | 2 | 4,868 | 10,584 |
| Triacylglycerol 54:9 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.04001 | 2651 | 2 | 4,903 | 10,659 |
| Triacylglycerol 60:3 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.03968 | 2572 | 2 | 4,986 | 10,840 |
| Free pentacosanoic acid 25:0 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.03934 | 4148 | 2 | 5,073 | 11,029 |
| Coenzyme Q10 (serum lipidomics) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.0385 | 2833 | 2 | 5,297 | 11,516 |
| Contraception use at initial medical questionnaire → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.03792 | 2815 | 2 | 5,460 | 11,871 |
| Age at first menstrual period → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.03701 | 2814 | 2 | 5,731 | 12,461 |
| Aspartate aminotransferase → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03616 | 3612 | 2 | 6,002 | 13,050 |
| Estimated glomerular filtration rate (curated CKD component) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0352 | 3359 | 2 | 6,334 | 13,772 |
| Weekly white wine or champagne intake → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.03519 | 4028 | 2 | 6,339 | 13,784 |
| Tiredness or low energy frequency in the past 2 weeks → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03481 | 4016 | 2 | 6,476 | 14,083 |
| Daily time spent outdoors in summer → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.03434 | 3998 | 2 | 6,654 | 14,469 |
| MLHFQ: difficulty with housework → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03366 | 4431 | 2 | 6,927 | 15,063 |
| Retinal artery distance tortuosity → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0328 | 4276 | 2 | 7,295 | 15,863 |
| Heart rate asymmetry slope index → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | -0.03274 | 4867 | 2 | 7,321 | 15,919 |
| Katz's fractal dimension of RR intervals → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | 0.03207 | 4867 | 2 | 7,633 | 16,599 |
| MLHFQ: difficulty working → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03146 | 4425 | 2 | 7,929 | 17,243 |
| GP consultation history for nerves, anxiety, tension or depression → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03101 | 4012 | 2 | 8,164 | 17,754 |
| Total sleep time → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | -0.03095 | 4941 | 2 | 8,192 | 17,815 |
| Ever offered or sought treatment for depression → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03086 | 4601 | 2 | 8,240 | 17,919 |
| Past treatment for depression (IBS questionnaire item) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.03086 | 4601 | 2 | 8,240 | 17,919 |
| Lumbar spine L2-L4 bone mineral density → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.03019 | 7406 | 2 | 8,612 | 18,729 |
| Retinal vein fractal dimension → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | -0.02971 | 5643 | 2 | 8,890 | 19,333 |
| Percentage of NN intervals in alternation segments → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | 0.02952 | 4867 | 2 | 9,006 | 19,586 |
| Lumbar spine L3-L4 age-matched bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0294 | 6012 | 2 | 9,080 | 19,747 |
| Unintentional daytime dozing frequency → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02934 | 5185 | 2 | 9,115 | 19,824 |
| Daily CGM hyperglycemia index → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02906 | 5843 | 2 | 9,298 | 20,220 |
| Lean mass difference between trunk sides → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02898 | 5970 | 2 | 9,343 | 20,319 |
| Normalized low-frequency HRV spectral power → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | 0.02859 | 5933 | 2 | 9,603 | 20,885 |
| Daily CGM GRADE score contribution from hyperglycemia → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02854 | 5843 | 2 | 9,637 | 20,958 |
| Daily CGM time above 140 mg/dL → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02853 | 5765 | 2 | 9,645 | 20,976 |
| Short-term multifractal spectrum asymmetry of RR intervals → Liver fat content (ultrasound attenuation coefficient) | Sleep–cardiometabolic axis | Partly time-ordered association | 0.02834 | 4867 | 2 | 9,773 | 21,253 |
| Lumbar spine L4 bone mineral density → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.02831 | 7409 | 2 | 9,791 | 21,293 |
| Lumbar spine L4 T-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.02831 | 7409 | 2 | 9,791 | 21,293 |
| Lumbar spine L4 young-adult bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.02831 | 7409 | 2 | 9,791 | 21,293 |
| Lumbar spine L1-L3 bone mineral density → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02813 | 5920 | 2 | 9,919 | 21,571 |
| Lumbar spine L1-L3 T-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02813 | 5920 | 2 | 9,919 | 21,572 |
| Lumbar spine L1-L3 young-adult bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02813 | 5920 | 2 | 9,919 | 21,572 |
| Lumbar spine L3-L4 Z-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02798 | 6012 | 2 | 10,029 | 21,811 |
| Region fat percentage difference between arms → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02796 | 5970 | 2 | 10,038 | 21,830 |
| Lumbar spine L2-L4 T-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02791 | 6010 | 2 | 10,075 | 21,910 |
| Lumbar spine L2-L4 young-adult bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02791 | 6010 | 2 | 10,075 | 21,910 |
| Angiotensin receptor blocker (ARB) use → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0278 | 5914 | 2 | 10,153 | 22,081 |
| Lumbar spine L3 projected bone area → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02772 | 6013 | 2 | 10,216 | 22,218 |
| Hypertension (self-reported) → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02757 | 6482 | 2 | 10,325 | 22,454 |
| Lumbar spine L3-L4 bone mineral content → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02741 | 6012 | 2 | 10,450 | 22,727 |
| Lumbar spine L2-L3 bone mineral density → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02731 | 6010 | 2 | 10,523 | 22,885 |
| Lumbar spine L2-L3 T-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02731 | 6010 | 2 | 10,523 | 22,885 |
| Lumbar spine L2-L3 young-adult bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02731 | 6010 | 2 | 10,523 | 22,885 |
| Lumbar spine L2-L3 projected bone area → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02723 | 6010 | 2 | 10,583 | 23,017 |
| Lumbar spine L1-L4 bone mineral density → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0272 | 5920 | 2 | 10,613 | 23,080 |
| Lumbar spine L1-L4 T-score → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02719 | 5920 | 2 | 10,616 | 23,089 |
| Lumbar spine L1-L4 young-adult bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02718 | 5920 | 2 | 10,623 | 23,103 |
| Daily CGM glucose M-value → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02716 | 5843 | 2 | 10,643 | 23,146 |
| Tissue fat percentage difference between arms → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.0271 | 7339 | 2 | 10,688 | 23,244 |
| CGM GRADE score contribution from euglycemia → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | -0.02687 | 5842 | 2 | 10,870 | 23,640 |
| Lumbar spine L4 bone mineral content → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02667 | 6013 | 2 | 11,039 | 24,008 |
| Ward's triangle projected bone area → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.0266 | 6013 | 2 | 11,092 | 24,124 |
| CGM glucose M-value → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02641 | 5764 | 2 | 11,255 | 24,478 |
| Proton pump inhibitor (PPI) use → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02638 | 5736 | 2 | 11,275 | 24,522 |
| Lumbar spine L3 bone mineral content → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02621 | 6013 | 2 | 11,430 | 24,858 |
| QRS duration → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association † | 0.02543 | 6521 | 2 | 12,141 | 26,405 |
| Lumbar spine L3 age-matched bone density percentage → Liver fat content (ultrasound attenuation coefficient) | Metabolic–liver axis | Partly time-ordered association | 0.02541 | 6013 | 2 | 12,152 | 26,429 |
| Age at menarche → Triglycerides → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Age at menarche → Waist-to-hip ratio → Hand grip strength | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Age at menarche → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Age at menarche → Whole-body region fat percentage → Hand grip strength | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Alanine aminotransferase → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Alanine aminotransferase → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Alanine aminotransferase → Waist circumference → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Apnea-hypopnea index → Waist circumference → Resting ECG heart rate | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Apnea-hypopnea index → Diastolic blood pressure → Waist circumference | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Apnea-hypopnea index → Waist circumference → Systolic blood pressure | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Apnea-hypopnea index → Waist circumference → Diastolic blood pressure | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Apnea-hypopnea index → Waist circumference → Hand grip strength | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Arm fat mass → Neck circumference → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body mass index → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body mass index → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Hand grip strength → Glycoprotein acetyls (GlycA) (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Body weight → Systolic blood pressure → Serum uric acid → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Total cholesterol → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Apolipoprotein B (NMR metabolomics) → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Whole-body region fat percentage → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Hemoglobin → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Whole-body region fat percentage → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Femoral neck bone mineral density → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Subcutaneous adipose tissue area → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Systolic blood pressure → Triglycerides → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Apnea-hypopnea index → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → LDL cholesterol → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → HDL cholesterol → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Body weight → Subcutaneous adipose tissue area → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Daily coffee intake → Body weight → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Daily coffee intake → Waist circumference → VLDL cholesterol (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Daily coffee intake → Body mass index → Ankle-brachial index | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Fatty liver → Visceral adipose tissue area → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Fatty liver → Visceral adipose tissue area → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Fatty liver → Body mass index → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Fatty liver → Whole-body fat mass → VLDL cholesterol (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Fatty liver → Triglycerides → Body mass index | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Femoral neck bone mineral density → Body mass index → P wave duration | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Femoral neck bone mineral density → Body mass index → Leucine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Femoral neck bone mineral density → Body mass index → Corrected QT interval | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Femoral neck mean bone mineral density → Whole-body fat mass → QT interval | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glucose → Body mass index → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glucose → Waist circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glucose → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glucose → Waist circumference → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → Systolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → Systolic blood pressure → Ankle-brachial index | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Gynoid fat mass → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Gynoid fat mass → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hand grip strength → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hand grip strength → Femoral neck bone mineral density → Body mass index | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Hand grip strength → Systolic blood pressure → Waist circumference | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Hand grip strength → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| HDL cholesterol → Visceral adipose tissue area → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| HDL cholesterol → Body weight → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Height → Hand grip strength → Glycoprotein acetyls (GlycA) (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Hemoglobin → Waist circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hemoglobin → Diastolic blood pressure → Waist circumference | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Hemoglobin → Body weight → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hip circumference → Apolipoprotein B (NMR metabolomics) → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hip circumference → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hip circumference → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hip circumference → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Hormone replacement therapy use at initial medical questionnaire → Visceral adipose tissue area → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| L2 average vertebral width → Arm tissue mass → Total phospholipids in lipoprotein particles (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| L4 average vertebral width → Medium LDL particle concentration (NMR metabolomics) → Brachial systolic pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Liver ultrasound speed of sound → Femoral neck bone mineral density → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Lumbar spine L2-L4 projected bone area → Trunk fat mass → Total lipids in large LDL (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Mean platelet volume → Body mass index → Leucine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Mean platelet volume → Body mass index → Valine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Neck circumference → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Oxygen desaturation index → Triglycerides → Waist circumference | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Oxygen desaturation index → HDL cholesterol → Waist circumference | Sleep–cardiometabolic axis | Pathway test † | — | — | 2 | — | — |
| Phospholipids as a percentage of total lipids in large HDL (NMR metabolomics) → Half-body (left/right) tissue mass, total-body DXA → T wave amplitude | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Resting ECG heart rate → Diastolic blood pressure → Waist circumference | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Resting ECG heart rate → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Self-reported sleep duration per 24 hours → Body mass index → Leucine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Serum uric acid → Whole-body fat mass → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Serum uric acid → Waist circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Subcutaneous adipose tissue area → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Subcutaneous adipose tissue area → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Subcutaneous adipose tissue area → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Subcutaneous adipose tissue volume → Lumbar spine L1-L3 Z-score → Ankle systolic pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Systolic blood pressure → Waist circumference → VLDL cholesterol (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Systolic blood pressure → Waist circumference → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Thigh-ankle pulse wave velocity → Vitamin D → Hip circumference | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Thigh-ankle pulse wave velocity → Vitamin D → Waist circumference | Body composition, bone and muscle | Pathway test † | — | — | 2 | — | — |
| Total femur bone mineral content → Half-trunk (left/right) tissue fat percentage, total-body DXA → Glutamine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Total hip (proximal femur) bone mineral density → Body mass index → Valine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Total hip (proximal femur) bone mineral density → Body mass index → P wave duration | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Triacylglycerol 49:3 (serum lipidomics) → Trunk fat mass → Omega-6 to omega-3 fatty acid ratio (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Triacylglycerol 50:5 (serum lipidomics) → Android total mass → Triglycerides as a percentage of total lipids in small VLDL (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Triglycerides → Waist circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Triglycerides → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Trunk fat mass → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Visceral adipose tissue mass → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Visceral adipose tissue mass → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Visceral adipose tissue mass → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Vitamin D → Hip circumference → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Vitamin D → Waist circumference → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Vitamin D → Liver ultrasound speed of sound → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist circumference → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist circumference → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist circumference → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist-to-hip ratio → Triglycerides → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist-to-hip ratio → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist-to-hip ratio → Apnea-hypopnea index → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Waist-to-hip ratio → Alanine aminotransferase → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Ankle-brachial index | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Leucine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Alanine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Apolipoprotein B (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Isoleucine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Corrected QT interval | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Weekly cereal intake → Body mass index → Valine (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Waist-to-hip ratio → Glycoprotein acetyls (GlycA) (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Waist circumference → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Body mass index → Systolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Waist-to-hip ratio → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Body mass index → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| White blood cell count → Combined arms total mass → Cholesteryl esters as a percentage of total lipids in small VLDL (NMR metabolomics) | Lipid metabolism | Pathway test † | — | — | 2 | — | — |
| Whole-body fat mass → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Whole-body fat mass → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Whole-body region fat percentage → Diastolic blood pressure → Resting ECG heart rate | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Whole-body region fat percentage → Diastolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Whole-body region fat percentage → Systolic blood pressure → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |
| Whole-body region fat percentage → Resting ECG heart rate → Diastolic blood pressure | Cardiometabolic–vascular axis | Pathway test † | — | — | 2 | — | — |

† The estimate comes from the initial screen, adjusted for age and sex only. Full estimates are on the [results by medical axis](results.md).

<a id="replication-cohorts"></a>

## Candidate replication cohorts

Cohorts and resources named by the literature review of the significant findings, where these results could be tested in independent people.

| Cohort or resource | Findings | Findings it would test |
| --- | ---: | --- |
| Two-sample Mendelian randomization | 37 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md)<br/>[Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md)<br/>[Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md)<br/>[Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md)<br/>[Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md)<br/>[Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md)<br/>[Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md)<br/>[Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](../discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md)<br/>[NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md)<br/>[Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md)<br/>[Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md)<br/>[More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md)<br/>[Higher sleep heart rate and more sleep-disordered breathing go with more liver fat on ultrasound](../discoveries/higher-sleep-heart-rate-and-more-sleep-disordered-breathing.md)<br/>[Body weight tracks fat percentage, and arm fat tracks neck circumference](../discoveries/body-weight-tracks-fat-percentage-and-arm-fat-tracks-neck.md)<br/>[Taller adults have stronger hand grip; adiposity measures show no consistent link](../discoveries/taller-adults-have-stronger-hand-grip-adiposity-measures.md)<br/>[More visceral, central and trunk fat goes with a higher liver ultrasound attenuation coefficient](../discoveries/more-visceral-central-and-trunk-fat-goes-with-a-higher-liver.md)<br/>[Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md)<br/>[Higher triglycerides and lower HDL cholesterol go with more liver fat on ultrasound](../discoveries/higher-triglycerides-and-lower-hdl-cholesterol-go-with-more.md)<br/>[More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md)<br/>[Higher systolic blood pressure and pulse rate go with more liver fat on ultrasound](../discoveries/higher-systolic-blood-pressure-and-pulse-rate-go-with-more.md)<br/>[Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md)<br/>[Higher serum uric acid goes with more liver fat on ultrasound](../discoveries/higher-serum-uric-acid-goes-with-more-liver-fat-on.md)<br/>[Higher CGM glucose exposure and variability go with more ultrasound liver fat; time order not shown](../discoveries/higher-cgm-glucose-exposure-and-variability-go-with-more.md)<br/>[More weekly days of moderate or vigorous activity go with less liver fat on ultrasound](../discoveries/more-weekly-days-of-moderate-or-vigorous-activity-go-with.md)<br/>[Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat](../discoveries/higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv.md)<br/>[Higher serum ether phosphatidylcholine PC O-34:1 goes with higher HDL cholesterol](../discoveries/higher-serum-ether-phosphatidylcholine-pc-o-34-1-goes-with.md)<br/>[Sparser, narrower retinal arteries go with slightly more liver fat on ultrasound](../discoveries/sparser-narrower-retinal-arteries-go-with-slightly-more.md)<br/>[Higher systolic and diastolic blood pressure go with higher thigh-ankle pulse wave velocity](../discoveries/higher-systolic-and-diastolic-blood-pressure-go-with-higher.md)<br/>[Frequent cereal eating goes with a slightly lower BMI in middle-aged Israeli adults](../discoveries/frequent-cereal-eating-goes-with-a-slightly-lower-bmi-in.md)<br/>[Higher serum ferritin goes with slightly more liver fat on ultrasound](../discoveries/higher-serum-ferritin-goes-with-slightly-more-liver-fat-on.md)<br/>[Higher body weight and BMI go with higher later diastolic pressure, and BMI with systolic pressure](../discoveries/higher-body-weight-and-bmi-go-with-higher-later-diastolic.md)<br/>[Higher serum vitamin D goes with slightly lower ultrasound liver fat](../discoveries/higher-serum-vitamin-d-goes-with-slightly-lower-ultrasound.md)<br/>[More ultrasound liver fat goes with slightly less stable day-to-day CGM glucose (MODD)](../discoveries/more-ultrasound-liver-fat-goes-with-slightly-less-stable-day.md)<br/>[Higher medium LDL particle concentration goes with higher later systolic pressure](../discoveries/higher-medium-ldl-particle-concentration-goes-with-higher.md)<br/>[Higher body mass index goes with a slightly longer P wave on the ECG](../discoveries/higher-body-mass-index-goes-with-a-slightly-longer-p-wave-on.md)<br/>[Earlier menarche goes with a very slightly higher waist-to-hip ratio in mid-life](../discoveries/earlier-menarche-goes-with-a-very-slightly-higher-waist-to.md)<br/>[Stronger hand grip goes with a slightly higher liver ultrasound attenuation coefficient, opposite in sign to published studies](../discoveries/stronger-hand-grip-goes-with-a-slightly-higher-liver.md) |
| UK Biobank | 28 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md)<br/>[Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md)<br/>[Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md)<br/>[Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md)<br/>[Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md)<br/>[Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md)<br/>[Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](../discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md)<br/>[NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md)<br/>[Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md)<br/>[Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md)<br/>[Higher sleep heart rate and more sleep-disordered breathing go with more liver fat on ultrasound](../discoveries/higher-sleep-heart-rate-and-more-sleep-disordered-breathing.md)<br/>[Body weight tracks fat percentage, and arm fat tracks neck circumference](../discoveries/body-weight-tracks-fat-percentage-and-arm-fat-tracks-neck.md)<br/>[Taller adults have stronger hand grip; adiposity measures show no consistent link](../discoveries/taller-adults-have-stronger-hand-grip-adiposity-measures.md)<br/>[More visceral, central and trunk fat goes with a higher liver ultrasound attenuation coefficient](../discoveries/more-visceral-central-and-trunk-fat-goes-with-a-higher-liver.md)<br/>[Older age, earlier birth year and sex go with the liver ultrasound attenuation coefficient](../discoveries/older-age-earlier-birth-year-and-sex-go-with-the-liver.md)<br/>[Higher triglycerides and lower HDL cholesterol go with more liver fat on ultrasound](../discoveries/higher-triglycerides-and-lower-hdl-cholesterol-go-with-more.md)<br/>[Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md)<br/>[Higher serum uric acid goes with more liver fat on ultrasound](../discoveries/higher-serum-uric-acid-goes-with-more-liver-fat-on.md)<br/>[More weekly days of moderate or vigorous activity go with less liver fat on ultrasound](../discoveries/more-weekly-days-of-moderate-or-vigorous-activity-go-with.md)<br/>[Sparser, narrower retinal arteries go with slightly more liver fat on ultrasound](../discoveries/sparser-narrower-retinal-arteries-go-with-slightly-more.md)<br/>[Frequent cereal eating goes with a slightly lower BMI in middle-aged Israeli adults](../discoveries/frequent-cereal-eating-goes-with-a-slightly-lower-bmi-in.md)<br/>[Higher body weight and BMI go with higher later diastolic pressure, and BMI with systolic pressure](../discoveries/higher-body-weight-and-bmi-go-with-higher-later-diastolic.md)<br/>[Higher free cholesterol share in small VLDL goes with lower BMI](../discoveries/higher-free-cholesterol-share-in-small-vldl-goes-with-lower.md)<br/>[Higher serum vitamin D goes with slightly lower ultrasound liver fat](../discoveries/higher-serum-vitamin-d-goes-with-slightly-lower-ultrasound.md)<br/>[Higher medium LDL particle concentration goes with higher later systolic pressure](../discoveries/higher-medium-ldl-particle-concentration-goes-with-higher.md)<br/>[Higher body mass index goes with a slightly longer P wave on the ECG](../discoveries/higher-body-mass-index-goes-with-a-slightly-longer-p-wave-on.md)<br/>[Earlier menarche goes with a very slightly higher waist-to-hip ratio in mid-life](../discoveries/earlier-menarche-goes-with-a-very-slightly-higher-waist-to.md)<br/>[Stronger hand grip goes with a slightly higher liver ultrasound attenuation coefficient, opposite in sign to published studies](../discoveries/stronger-hand-grip-goes-with-a-slightly-higher-liver.md) |
| NHANES | 11 | [Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md)<br/>[Higher sleep heart rate and more sleep-disordered breathing go with more liver fat on ultrasound](../discoveries/higher-sleep-heart-rate-and-more-sleep-disordered-breathing.md)<br/>[Body weight tracks fat percentage, and arm fat tracks neck circumference](../discoveries/body-weight-tracks-fat-percentage-and-arm-fat-tracks-neck.md)<br/>[Taller adults have stronger hand grip; adiposity measures show no consistent link](../discoveries/taller-adults-have-stronger-hand-grip-adiposity-measures.md)<br/>[More visceral, central and trunk fat goes with a higher liver ultrasound attenuation coefficient](../discoveries/more-visceral-central-and-trunk-fat-goes-with-a-higher-liver.md)<br/>[Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md)<br/>[Higher systolic and diastolic blood pressure go with higher thigh-ankle pulse wave velocity](../discoveries/higher-systolic-and-diastolic-blood-pressure-go-with-higher.md)<br/>[Frequent cereal eating goes with a slightly lower BMI in middle-aged Israeli adults](../discoveries/frequent-cereal-eating-goes-with-a-slightly-lower-bmi-in.md)<br/>[Higher body weight and BMI go with higher later diastolic pressure, and BMI with systolic pressure](../discoveries/higher-body-weight-and-bmi-go-with-higher-later-diastolic.md)<br/>[Higher serum vitamin D goes with slightly lower ultrasound liver fat](../discoveries/higher-serum-vitamin-d-goes-with-slightly-lower-ultrasound.md)<br/>[Earlier menarche goes with a very slightly higher waist-to-hip ratio in mid-life](../discoveries/earlier-menarche-goes-with-a-very-slightly-higher-waist-to.md) |
| NHANES 2017–2020 | 8 | [Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md)<br/>[Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](../discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md)<br/>[Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](../discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md)<br/>[Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md)<br/>[More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md)<br/>[Higher serum uric acid goes with more liver fat on ultrasound](../discoveries/higher-serum-uric-acid-goes-with-more-liver-fat-on.md)<br/>[More weekly days of moderate or vigorous activity go with less liver fat on ultrasound](../discoveries/more-weekly-days-of-moderate-or-vigorous-activity-go-with.md)<br/>[More ultrasound liver fat goes with slightly less stable day-to-day CGM glucose (MODD)](../discoveries/more-ultrasound-liver-fat-goes-with-slightly-less-stable-day.md) |
| Framingham Heart Study | 3 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md)<br/>[Higher CGM glucose exposure and variability go with more ultrasound liver fat; time order not shown](../discoveries/higher-cgm-glucose-exposure-and-variability-go-with-more.md)<br/>[Higher daily CGM glucose goes with larger day-to-day glucose differences (MODD)](../discoveries/higher-daily-cgm-glucose-goes-with-larger-day-to-day-glucose.md) |
| Framingham Heart Study and MESA | 3 | [More visceral, central and trunk fat goes with a higher liver ultrasound attenuation coefficient](../discoveries/more-visceral-central-and-trunk-fat-goes-with-a-higher-liver.md)<br/>[Higher serum uric acid goes with more liver fat on ultrasound](../discoveries/higher-serum-uric-acid-goes-with-more-liver-fat-on.md)<br/>[Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat](../discoveries/higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv.md) |
| Guangzhou Nutrition and Health Study | 3 | [Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md)<br/>[Higher CGM glucose exposure and variability go with more ultrasound liver fat; time order not shown](../discoveries/higher-cgm-glucose-exposure-and-variability-go-with-more.md)<br/>[More ultrasound liver fat goes with slightly less stable day-to-day CGM glucose (MODD)](../discoveries/more-ultrasound-liver-fat-goes-with-slightly-less-stable-day.md) |
| Rotterdam Study | 3 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md)<br/>[More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md)<br/>[Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md) |
| UK Biobank imaging substudy | 3 | [Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](../discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md)<br/>[Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md)<br/>[Higher systolic blood pressure and pulse rate go with more liver fat on ultrasound](../discoveries/higher-systolic-blood-pressure-and-pulse-rate-go-with-more.md) |
| ARIC | 2 | [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](../discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md)<br/>[Higher systolic and diastolic blood pressure go with higher thigh-ankle pulse wave velocity](../discoveries/higher-systolic-and-diastolic-blood-pressure-go-with-higher.md) |
| AusDiab and Busselton | 2 | [Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md)<br/>[Higher serum ether phosphatidylcholine PC O-34:1 goes with higher HDL cholesterol](../discoveries/higher-serum-ether-phosphatidylcholine-pc-o-34-1-goes-with.md) |
| NHANES 2017 to March 2020 | 2 | [Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md)<br/>[Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat](../discoveries/higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv.md) |
| NHANES 2017–2023 | 2 | [Older age, earlier birth year and sex go with the liver ultrasound attenuation coefficient](../discoveries/older-age-earlier-birth-year-and-sex-go-with-the-liver.md)<br/>[Lower liver ultrasound speed of sound goes with a higher attenuation coefficient; viscosity and dispersion rise weakly with it, stiffness does not](../discoveries/lower-liver-ultrasound-speed-of-sound-goes-with-a-higher.md) |
| NHANES 2017–March 2020 | 2 | [Higher systolic blood pressure and pulse rate go with more liver fat on ultrasound](../discoveries/higher-systolic-blood-pressure-and-pulse-rate-go-with-more.md)<br/>[Higher serum ferritin goes with slightly more liver fat on ultrasound](../discoveries/higher-serum-ferritin-goes-with-slightly-more-liver-fat-on.md) |
| UK Biobank imaging subcohort | 2 | [More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md)<br/>[Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat](../discoveries/higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv.md) |
| ZOE PREDICT | 2 | [Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md)<br/>[NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md) |
| AEGIS | 1 | [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md) |
| AEGIS and other CGM cohorts | 1 | [Higher CGM glucose exposure and variability go with more ultrasound liver fat; time order not shown](../discoveries/higher-cgm-glucose-exposure-and-variability-go-with-more.md) |
| AI-READI and Jaeb datasets | 1 | [Higher daily CGM glucose goes with larger day-to-day glucose differences (MODD)](../discoveries/higher-daily-cgm-glucose-goes-with-larger-day-to-day-glucose.md) |
| ALSPAC and Rotterdam Study | 1 | [Higher systolic blood pressure and pulse rate go with more liver fat on ultrasound](../discoveries/higher-systolic-blood-pressure-and-pulse-rate-go-with-more.md) |
| ARIC and PONS | 1 | [Higher body mass index goes with a slightly longer P wave on the ECG](../discoveries/higher-body-mass-index-goes-with-a-slightly-longer-p-wave-on.md) |
| Asian health-screening cohorts (such as Kangbuk Samsung) | 1 | [Sparser, narrower retinal arteries go with slightly more liver fat on ultrasound](../discoveries/sparser-narrower-retinal-arteries-go-with-slightly-more.md) |
| AusDiab, Busselton, EPIC-Potsdam and Framingham Offspring | 1 | [Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md) |
| Canon Aplio i800 datasets | 1 | [Lower liver ultrasound speed of sound goes with a higher attenuation coefficient; viscosity and dispersion rise weakly with it, stiffness does not](../discoveries/lower-liver-ultrasound-speed-of-sound-goes-with-a-higher.md) |
| CARDIA | 1 | [Higher CGM glucose exposure and variability go with more ultrasound liver fat; time order not shown](../discoveries/higher-cgm-glucose-exposure-and-variability-go-with-more.md) |
| CARDIA and SCAPIS | 1 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md) |
| CARDIA, Framingham, ARIC and MESA | 1 | [Higher body weight and BMI go with higher later diastolic pressure, and BMI with systolic pressure](../discoveries/higher-body-weight-and-bmi-go-with-higher-later-diastolic.md) |
| Cohorts scanned on the Aixplorer MACH 30 platform | 1 | [Lower liver ultrasound speed of sound goes with a higher attenuation coefficient; viscosity and dispersion rise weakly with it, stiffness does not](../discoveries/lower-liver-ultrasound-speed-of-sound-goes-with-a-higher.md) |
| Cohorts with ultrasound attenuation imaging and MRI-PDFF | 1 | [Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md) |
| ELSA-Brasil or HCHS/SOL | 1 | [Body weight tracks fat percentage, and arm fat tracks neck circumference](../discoveries/body-weight-tracks-fat-percentage-and-arm-fat-tracks-neck.md) |
| EPIC-Potsdam and KORA | 1 | [Higher serum ether phosphatidylcholine PC O-34:1 goes with higher HDL cholesterol](../discoveries/higher-serum-ether-phosphatidylcholine-pc-o-34-1-goes-with.md) |
| ERA JUMP and ARIC | 1 | [Higher medium LDL particle concentration goes with higher later systolic pressure](../discoveries/higher-medium-ldl-particle-concentration-goes-with-higher.md) |
| ERA JUMP and Japanese or Korean cohorts | 1 | [Higher systolic and diastolic blood pressure go with higher thigh-ankle pulse wave velocity](../discoveries/higher-systolic-and-diastolic-blood-pressure-go-with-higher.md) |
| Fenland and EPIC-Norfolk | 1 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md) |
| FINRISK 2002 | 1 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md) |
| FINRISK 2012, TwinsUK and Arivale | 1 | [Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md) |
| Framingham CT cohorts and MESA | 1 | [More bone mineral on DXA, most clearly in the ribs, trunk and spine, goes with more liver fat on ultrasound](../discoveries/more-bone-mineral-on-dxa-most-clearly-in-the-ribs-trunk-and.md) |
| Framingham Heart Study (Third Generation and Omni) | 1 | [Higher triglycerides and lower HDL cholesterol go with more liver fat on ultrasound](../discoveries/higher-triglycerides-and-lower-hdl-cholesterol-go-with-more.md) |
| Framingham Heart Study and Rotterdam Study | 1 | [Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md) |
| Framingham Heart Study Third Generation | 1 | [More ultrasound liver fat goes with slightly less stable day-to-day CGM glucose (MODD)](../discoveries/more-ultrasound-liver-fat-goes-with-slightly-less-stable-day.md) |
| Framingham Heart Study Third Generation/Omni | 1 | [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md) |
| Framingham Offspring and Strong Heart Family Study | 1 | [Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md) |
| Framingham Offspring and Third Generation | 1 | [Body weight tracks fat percentage, and arm fat tracks neck circumference](../discoveries/body-weight-tracks-fat-percentage-and-arm-fat-tracks-neck.md) |
| Framingham Offspring, MESA and ARIC | 1 | [Higher serum ether phosphatidylcholine PC O-34:1 goes with higher HDL cholesterol](../discoveries/higher-serum-ether-phosphatidylcholine-pc-o-34-1-goes-with.md) |
| Framingham Third Generation and Omni | 1 | [Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md) |
| Framingham Third Generation, MESA and CARDIA | 1 | [Higher systolic blood pressure and pulse rate go with more liver fat on ultrasound](../discoveries/higher-systolic-blood-pressure-and-pulse-rate-go-with-more.md) |
| Framingham, MESA and CARDIA | 1 | [Older age, earlier birth year and sex go with the liver ultrasound attenuation coefficient](../discoveries/older-age-earlier-birth-year-and-sex-go-with-the-liver.md) |
| Framingham, MESA or the Rotterdam Study | 1 | [Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](../discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md) |
| Framingham, MESA, CARDIA and Jackson Heart Study | 1 | [Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md) |
| Framingham, Tabari/PERSIAN and MASHAD | 1 | [Earlier menarche goes with a very slightly higher waist-to-hip ratio in mid-life](../discoveries/earlier-menarche-goes-with-a-very-slightly-higher-waist-to.md) |
| Genetic correlation (CGM GWAS) | 1 | [Higher daily CGM glucose goes with larger day-to-day glucose differences (MODD)](../discoveries/higher-daily-cgm-glucose-goes-with-larger-day-to-day-glucose.md) |
| Genotyped ultrasound cohorts | 1 | [Lower liver ultrasound speed of sound goes with a higher attenuation coefficient; viscosity and dispersion rise weakly with it, stiffness does not](../discoveries/lower-liver-ultrasound-speed-of-sound-goes-with-a-higher.md) |
| Guangzhou Nutrition and Health Study (GNHS) | 1 | [NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md) |
| Italian type 1 diabetes cohorts | 1 | [More ultrasound liver fat goes with slightly less stable day-to-day CGM glucose (MODD)](../discoveries/more-ultrasound-liver-fat-goes-with-slightly-less-stable-day.md) |
| Iwaki Health Promotion Project (Japan) and Chinese Huoshan or GNHS cohorts | 1 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md) |
| Japanese and Korean health check-up cohorts | 1 | [Older age, earlier birth year and sex go with the liver ultrasound attenuation coefficient](../discoveries/older-age-earlier-birth-year-and-sex-go-with-the-liver.md) |
| Japanese and Korean health-check cohorts | 1 | [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](../discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md) |
| Kangbuk Samsung Health Study or Rotterdam Study | 1 | [Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](../discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md) |
| Kangbuk Samsung Health Study, Framingham and MESA | 1 | [More weekly days of moderate or vigorous activity go with less liver fat on ultrasound](../discoveries/more-weekly-days-of-moderate-or-vigorous-activity-go-with.md) |
| KNHANES, PURE, ELSA, HRS and SHARE | 1 | [Taller adults have stronger hand grip; adiposity measures show no consistent link](../discoveries/taller-adults-have-stronger-hand-grip-adiposity-measures.md) |
| KORA-MRI and NEO | 1 | [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md) |
| Korean health-screening cohorts | 1 | [Higher serum ferritin goes with slightly more liver fat on ultrasound](../discoveries/higher-serum-ferritin-goes-with-slightly-more-liver-fat-on.md) |
| Mendelian randomization | 1 | [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](../discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md) |
| MESA | 1 | [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](../discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md) |
| MESA and Cardiovascular Health Study | 1 | [Higher systolic and diastolic blood pressure go with higher thigh-ankle pulse wave velocity](../discoveries/higher-systolic-and-diastolic-blood-pressure-go-with-higher.md) |
| MESA and Framingham | 1 | [Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md) |
| MESA and Framingham Offspring | 1 | [Higher medium LDL particle concentration goes with higher later systolic pressure](../discoveries/higher-medium-ldl-particle-concentration-goes-with-higher.md) |
| MESA Sleep, SHIP-TREND and Framingham | 1 | [Higher sleep heart rate and more sleep-disordered breathing go with more liver fat on ultrasound](../discoveries/higher-sleep-heart-rate-and-more-sleep-disordered-breathing.md) |
| MESA, CARDIA and Framingham | 1 | [Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md) |
| MESA, Framingham, CARDIA and Rotterdam Study | 1 | [Higher serum vitamin D goes with slightly lower ultrasound liver fat](../discoveries/higher-serum-vitamin-d-goes-with-slightly-lower-ultrasound.md) |
| Multiethnic Cohort Adiposity Phenotype Study | 1 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md) |
| Multivariable Mendelian randomization | 1 | [Earlier menarche goes with a very slightly higher waist-to-hip ratio in mid-life](../discoveries/earlier-menarche-goes-with-a-very-slightly-higher-waist-to.md) |
| NAGALA or Kailuan | 1 | [Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md) |
| NEO study (Netherlands) | 1 | [Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md) |
| NEO, MESA and Framingham | 1 | [Higher body mass index goes with a slightly longer P wave on the ECG](../discoveries/higher-body-mass-index-goes-with-a-slightly-longer-p-wave-on.md) |
| NHANES 2017–2020 and 2021–2023 | 1 | [Higher triglycerides and lower HDL cholesterol go with more liver fat on ultrasound](../discoveries/higher-triglycerides-and-lower-hdl-cholesterol-go-with-more.md) |
| NHANES III | 1 | [Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md) |
| NHANES III and Lifelines | 1 | [Higher body mass index goes with a slightly longer P wave on the ECG](../discoveries/higher-body-mass-index-goes-with-a-slightly-longer-p-wave-on.md) |
| Nightingale-profiled cohorts | 1 | [Higher free cholesterol share in small VLDL goes with lower BMI](../discoveries/higher-free-cholesterol-share-in-small-vldl-goes-with-lower.md) |
| Nurses' Health Study, Health Professionals Follow-up Study or EPIC | 1 | [Frequent cereal eating goes with a slightly lower BMI in middle-aged Israeli adults](../discoveries/frequent-cereal-eating-goes-with-a-slightly-lower-bmi-in.md) |
| Raine Study Gen2 | 1 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md) |
| Reverse two-sample Mendelian randomization | 1 | [Higher free cholesterol share in small VLDL goes with lower BMI](../discoveries/higher-free-cholesterol-share-in-small-vldl-goes-with-lower.md) |
| Rotterdam Study and Asian health-check cohorts | 1 | [Higher haemoglobin, neutrophils and platelets and lower MCV go with slightly more liver fat](../discoveries/higher-haemoglobin-neutrophils-and-platelets-and-lower-mcv.md) |
| Rotterdam Study and Framingham Heart Study | 1 | [Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md) |
| Rotterdam Study and Korean health-screening cohorts | 1 | [More visceral, central and trunk fat goes with a higher liver ultrasound attenuation coefficient](../discoveries/more-visceral-central-and-trunk-fat-goes-with-a-higher-liver.md) |
| Rotterdam Study and NEO study | 1 | [Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md) |
| Rotterdam Study and similar population cohorts | 1 | [Sparser, narrower retinal arteries go with slightly more liver fat on ultrasound](../discoveries/sparser-narrower-retinal-arteries-go-with-slightly-more.md) |
| Rotterdam Study or Hamburg City Health Study | 1 | [Lower liver ultrasound speed of sound goes with a higher attenuation coefficient; viscosity and dispersion rise weakly with it, stiffness does not](../discoveries/lower-liver-ultrasound-speed-of-sound-goes-with-a-higher.md) |
| Rotterdam Study, Hamburg City Health Study and SHIP-Trend | 1 | [Older age, earlier birth year and sex go with the liver ultrasound attenuation coefficient](../discoveries/older-age-earlier-birth-year-and-sex-go-with-the-liver.md) |
| Rotterdam Study, MESA and multiparametric-ultrasound clinics | 1 | [Higher triglycerides and lower HDL cholesterol go with more liver fat on ultrasound](../discoveries/higher-triglycerides-and-lower-hdl-cholesterol-go-with-more.md) |
| Same ultrasound platform | 1 | [Higher fasting plasma glucose goes with more liver fat on ultrasound attenuation](../discoveries/higher-fasting-plasma-glucose-goes-with-more-liver-fat-on.md) |
| San Antonio Family Heart Study and Strong Heart Family Study | 1 | [Higher serum ether phosphatidylcholine PC O-34:1 goes with higher HDL cholesterol](../discoveries/higher-serum-ether-phosphatidylcholine-pc-o-34-1-goes-with.md) |
| SHIP and SHIP-Trend (Germany) | 1 | [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md) |
| SHIP and the Rotterdam Study | 1 | [Stronger hand grip goes with a slightly higher liver ultrasound attenuation coefficient, opposite in sign to published studies](../discoveries/stronger-hand-grip-goes-with-a-slightly-higher-liver.md) |
| SHIP-TREND | 1 | [Visceral fat and sleep apnoea indices go with more liver fat on ultrasound, while some recorded condition indicators show unexpected inverse signs](../discoveries/visceral-fat-and-sleep-apnoea-indices-go-with-more-liver-fat.md) |
| SHIP-TREND (Germany) | 1 | [Higher serum ferritin goes with slightly more liver fat on ultrasound](../discoveries/higher-serum-ferritin-goes-with-slightly-more-liver-fat-on.md) |
| Singapore multi-ethnic cohort | 1 | [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md) |
| Spanish type 1 diabetes and Stanford CGM cohorts | 1 | [NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md) |
| Stanford CGM and lipidomics cohort | 1 | [Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md) |
| TOPMed cohorts (ARIC, MESA, JHS, HCHS/SOL) | 1 | [Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md) |
| Two-sample drug-target Mendelian randomization | 1 | [Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](../discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md) |
| Weight-loss trials (DiRECT, By-Band-Sleeve) | 1 | [Higher free cholesterol share in small VLDL goes with lower BMI](../discoveries/higher-free-cholesterol-share-in-small-vldl-goes-with-lower.md) |
| Young Finns Study and Rotterdam Study | 1 | [Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md) |
| Young Finns, FINRISK and ALSPAC | 1 | [Higher medium LDL particle concentration goes with higher later systolic pressure](../discoveries/higher-medium-ldl-particle-concentration-goes-with-higher.md) |
| ZOE PREDICT 1/3 | 1 | [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md) |
| ZOE PREDICT and AEGIS | 1 | [Higher daily CGM glucose goes with larger day-to-day glucose differences (MODD)](../discoveries/higher-daily-cgm-glucose-goes-with-larger-day-to-day-glucose.md) |

<a id="daily-next-studies"></a>

## Next studies for each daily discovery

- **Day 28** [More ultrasound liver fat: higher serum TG species and PC 34:5, lower ether PCs and PC 40:1](../discoveries/more-ultrasound-liver-fat-higher-serum-tg-species-and-pc-34.md#next-studies): Species-level look-ups in independent cohorts with serum lipidomics and a calibrated liver-fat measure such as MRI-PDFF, analysed with adiposity, insulin resistance, alcohol, diet and total triglycerides in the model, would show which species are real, independent signals. Repeated HPP visits and Mendelian randomization in both directions would show whether serum lipids precede liver fat or follow it.
- **Day 29** [Five serum lipid species go with higher and one with lower glucose variability on CGM](../discoveries/five-serum-lipid-species-go-with-higher-and-one-with-lower.md#next-studies): Replication of the 6 key species in an independent cohort with lipidomics and CGM, repeat lipidomics and CGM in the same people, Mendelian randomization, and randomized DHA or low-refined-carbohydrate trials with CGM and paired lipidomics would settle whether these lipids and glucose variability are causally linked, and in which direction.
- **Day 30** [Higher thigh-ankle PWV and ankle systolic pressure go with more liver fat on ultrasound](../discoveries/higher-thigh-ankle-pwv-and-ankle-systolic-pressure-go-with.md#next-studies): A large cohort with MRI liver fat, leg and central pulse wave velocity and ankle and brachial pressures, measured repeatedly and analysed with adjustment for adiposity, glycaemia, lipids, alcohol and medication, would show whether leg artery stiffness adds anything beyond blood pressure and which comes first. Bidirectional Mendelian randomization, and trials that lower liver fat or blood pressure, would test the direction.
- **Day 31** [Higher gut microbiome richness and several gut taxa go with less liver fat on ultrasound](../discoveries/higher-gut-microbiome-richness-and-several-gut-taxa-go-with.md#next-studies): Replication of the taxon-level associations in an independent cohort with stool metagenomics and a direct liver fat measure such as MRI-PDFF, fuller adjustment for adiposity and diet, and repeated stool and liver measurements in the same people would show whether these taxa precede liver fat or follow it.
- **Day 32** [Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](../discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md#next-studies): A cohort with both NMR lipoprotein composition and a direct liver fat measure such as MRI-PDFF, analysed with fuller adjustment and compositional methods, together with repeated measurements in the same people and bidirectional Mendelian randomization, would show whether these measures carry signal beyond shared metabolic status and whether they precede or follow liver fat.
- **Day 33** [Higher serum TG 51:3 goes with a slightly higher red blood cell count](../discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md#next-studies): Repeated measurements of TG 51:3 and blood counts in the same people, a replication cohort with both lipid species and full blood counts, and a bidirectional Mendelian randomization analysis would show whether the lipid precedes, follows or merely accompanies a higher red cell count.
- **Day 34** [Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](../discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md#next-studies): Repeated, dated measurements of ALP, albumin and liver fat in the same people, fuller adjustment including liver stiffness, separation of liver and bone ALP, and replication against a direct liver fat measure such as MRI-PDFF would show whether these links reflect liver fat itself.
- **Day 35** [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](../discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md#next-studies): Repeated measurements of body fat and thigh-ankle PWV in the same people, models that adjust regional fat for total fat and lean mass, and an independent cohort with leg-segment PWV such as ARIC or MESA would show whether fat itself, rather than body size or measurement, goes with stiffer leg arteries. A weight-loss trial with leg PWV as an outcome would test whether the link is causal.
- **Day 36** [Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](../discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md#next-studies): Fuller adjustment for adiposity and metabolic risk, a verified coding of the astigmatism item, repeat visits showing whether symptoms precede change in liver fat, and replication with MRI-PDFF or CAP in an independent cohort would show which of these links are real.
- **Day 37** [NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](../discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md#next-studies): Repeated NMR and CGM measurements in the same people, an independent cohort with both measures and bidirectional Mendelian randomization would show whether the links are causal and in which direction. Splitting time in range into time below and above range, and analysing the CGM SD alongside the CV with adjustment for mean glucose, would show whether the time-in-range and CV results only reflect an upward shift of glucose.
- **Day 38** [Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](../discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md#next-studies): A large cohort with MRI or CT liver fat and a resting ECG, analysed with BMI, waist, visceral fat and heart rate in the model and with QT corrected by several formulas, would show whether the axis, P-wave and QT shifts belong to liver fat or to body size and heart rate. Serial ECGs before and after a reduction in liver fat would test whether the shifts reverse.
- **Day 39** [Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](../discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md#next-studies): Repeated measurements of PS species and body fat in the same people, including before and after intentional weight loss, and an independent cohort with species-level lipidomics and DXA would show whether the link is real and which comes first; bidirectional Mendelian randomization could also test the direction.
- **Day 40** [Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](../discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md#next-studies): An active-comparator, new-user analysis with repeat liver imaging and full adjustment for the treated conditions, replicated in a cohort with MRI liver fat, would show whether these drugs change liver fat or only mark the conditions they treat; drug-target Mendelian randomization and pooled trial data would test causality.
- **Day 41** [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](../discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md#next-studies): A pre-registered replication in an independent cohort with DXA or CT visceral fat and multi-day CGM, using the same variability indices, testing non-linear terms and adjusting for mean glucose, would show whether central fat goes with greater glucose variability beyond glucose level. Within-person changes over repeated visits, or trials that reduce central fat with repeated CGM, would test whether changing central fat changes variability.
