<p align="center">
  <img src="assets/logo-doatlas.png" alt="DoAtlas" height="120"/>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="assets/logo-mbzuai.png" alt="MBZUAI" height="64"/>
</p>

<h1 align="center">DoAtlas</h1>

<p align="center"><b>A self-evolving biological foundation</b><br/>A literature-derived base causal network that DoAtlas extends, round after round, with discoveries it makes itself in deeply phenotyped human cohorts.</p>

<p align="center">
  📃 <a href="https://arxiv.org/abs/2609.35107" target="_blank">Technical report (arXiv)</a> ·
  🤗 <a href="https://huggingface.co/datasets/DoAtlas/doatlas-literature-network" target="_blank">Base network</a> ·
  🤗 <a href="https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries" target="_blank">Discovery results</a> ·
  🗓️ <a href="discoveries/README.md">Daily discoveries</a> ·
  📊 <a href="docs/results.md">Results by medical axis</a> ·
  🧭 <a href="docs/next-studies.md">Data gaps &amp; next studies</a> ·
  📖 <a href="docs/manual.md">User manual</a> ·
  💻 <a href="examples/README.md">Examples</a>
</p>

<p align="center"><a href="./README_zh.md">中文</a></p>

<!-- generated:headline -->
<div align="center">
<table><tr><td align="center"><b>149,383</b><br/><sub>directed relations</sub></td><td align="center"><b>4,696,704</b><br/><sub>literature effect records</sub></td><td align="center"><b>155,850</b><br/><sub>PubMed papers</sub></td><td align="center"><b>34,215</b><br/><sub>tested questions</sub></td><td align="center"><b>43</b><br/><sub>significant findings</sub></td></tr></table>
</div>
<!-- /generated:headline -->

## 📰 Project Updates

<!-- generated:news -->
- **News** · `2026/12/21` · **[DoAtlas identifies a candidate ASCL2–E2F regulatory network in colorectal cancer](discoveries/ascl2-e2f1-e2f3-colorectal-cancer.md)**  <br/>DoAtlas found positive pairwise correlations among ASCL2, E2F1 and ANKRD16 expression in five colorectal tumour datasets. In the human colon cancer cell line LS174T, two perturbations of the ASCL2–WiNTRLINC1 feedback loop were each accompanied by a 45–53% fall in E2F1 RNA and a 22–39% rise in E2F3 RNA.
- 🔥 **News**: `2026/12/07`: We release DoAtlas v1: the literature-derived base causal network, and a first set of medical discoveries from its iterations in the Human Phenotype Project (HPP), with daily discoveries, results by medical axis, and data gaps with next studies.
- **News**: `2026/12/07`: New module: targeted mining. DoAtlas now begins mining regulatory networks and long mediation pathways.
- **News**: `2026/12/06`: Network update: cohort tests updated 1,840 nodes, 2,489 relations and 147 pathways; 843 relations gained significant support and 472 tested null; [41 questions inconsistent with existing results](docs/inconsistent.md) will be followed up and their data gaps identified.
- **News**: `2026/12/06`: Progress to date (through 2026/12/06): 34,215 research questions tested, 43 significant findings, 14 of them novel medical discoveries.
- **News**: `2026/09/23`: The base causal network (version 1) frozen: the literature baseline before any cohort evidence was added.
<!-- /generated:news -->

## 🧬 Discovery of the Day

<!-- generated:discovery-of-the-day -->
> [!TIP]
> **🧬 Day 45 · Colorectal cancer**
>
> ### [E2F1 and E2F3 respond in opposite directions in a candidate ASCL2 regulatory network in colorectal cancer](discoveries/ascl2-e2f1-e2f3-colorectal-cancer.md)
>
> DoAtlas found positive pairwise correlations among ASCL2, E2F1 and ANKRD16 expression in five colorectal tumour datasets. Two perturbations of the ASCL2–WiNTRLINC1 feedback loop in the human colon cancer cell line LS174T showed the same split response. Compared with their respective controls, E2F1 RNA levels fell by 45–53%, while those of its family member E2F3 rose by 22–39%.
>
> **E2F1 ↓ 45–53% · E2F3 ↑ 22–39%** · [See all daily discoveries →](discoveries/README.md)
<!-- /generated:discovery-of-the-day -->

## 📖 Introduction

### Base causal network

The DoAtlas causal network is a directed graph of biomedical exposure and outcome concepts linked to structured evidence extracted from PubMed-indexed papers. Use it to trace claims to their sources, explore possible mechanisms, and find gaps or disagreements in the literature.

**Highlights**

- 149,383 directed relations, 98,182 graph nodes, 93,566 canonical concept nodes, 4,696,704 effect records from 155,850 PubMed IDs, and 2,652,393 directed evidence pairs.
- Every effect record carries a PubMed ID (`pmid`) for its source paper.
- Study designs include randomized controlled trials (RCTs), cohort studies, Mendelian randomization (MR), and cross-sectional studies.
- Effect records retain their quality control (QC) status and flags in `qc_status` and `qc_flags`.
- The graph includes 278,121 links from directed relations to their supporting effect records.
- The data are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

<details>
<summary><b>Data model of the base network</b></summary>

```mermaid
flowchart LR
    C[Canonical concepts] -->|member IDs| N[Graph nodes]
    N -->|source and target| R[Directed relations]
    R -->|relation ID| L[Relation evidence links]
    L -->|evidence ID| E[Literature effect records]
    E -->|source and target IDs| P[Evidence pair index]
    R -.->|same directed pair when indexed| P
```

</details>

<div align="center"><img src="assets/evidence-by-design.svg" width="80%"/></div>

### Discovery results

<!-- generated:intro-results -->
DoAtlas uses patterns and gaps in the literature network to propose questions, runs analyses inside the secure HPP research environment, exports aggregates only, and compares the results with the literature. This release covers 34,215 tested questions, with 69,107 analysis rows from 46 aggregate exports: 843 significant, 479 suggestive, and 4,061 not estimable because of data gaps or other reasons.
<!-- /generated:intro-results -->

## 🌍 Data Scale and Distribution

<!-- generated:data-scale -->
DoAtlas data cover **44** countries and regions, with **960,674** participants analysed, across **26** data modalities and **5** omics layers. HPP supplies the deep phenotypes and multi-omics; public datasets extend and replicate.

<p align="center"><a href="https://void-lstm.github.io/doatlas/data-map.html"><img src="assets/data-map.svg" width="100%" alt="Data map"/></a></p>

<p align="center"><a href="https://void-lstm.github.io/doatlas/data-map.html"><b>🌍 Open the interactive map</b></a>: hover over a country for its participants, data modalities and omics.</p>

| Body system | Data modalities |
| --- | --- |
| **Cardiovascular** | 🩺 Blood pressure<sup>HPP · public data</sup> · 💓 Electrocardiogram<sup>HPP · public data</sup> · 〰️ Arterial stiffness and pulse wave velocity<sup>HPP · public data</sup> · 👁️ Retinal microvasculature<sup>HPP · public data</sup> · 🫀 Cardiac structure and events<sup>public data</sup> |
| **Metabolism** | 📈 Continuous glucose monitoring<sup>HPP · public data</sup> · 🍬 Blood glucose and insulin<sup>HPP · public data</sup> · 🧈 Blood lipids<sup>HPP · public data</sup> |
| **Omics** | 🧬 Genetics<sup>HPP</sup> · ⚗️ NMR metabolomics<sup>HPP</sup> · 🧪 Serum lipidomics<sup>HPP</sup> · 🦠 Gut microbiome<sup>HPP</sup> · 😁 Oral microbiome<sup>HPP</sup> |
| **Liver** | 🔊 Liver ultrasound<sup>HPP · public data</sup> · 🧫 Liver enzymes<sup>HPP · public data</sup> |
| **Body composition and movement** | 📏 Anthropometrics<sup>HPP · public data</sup> · 🦴 DXA body composition and bone<sup>HPP · public data</sup> · 💪 Grip strength and fitness<sup>HPP · public data</sup> |
| **Blood, kidney and hormones** | 🩸 Blood count<sup>HPP · public data</sup> · 🔥 Inflammation markers<sup>HPP · public data</sup> · 🫘 Kidney function<sup>HPP · public data</sup> · ⚖️ Hormones<sup>HPP · public data</sup> |
| **Sleep, lifestyle and history** | 😴 Home sleep test<sup>HPP · public data</sup> · 🥗 Diet and lifestyle<sup>HPP · public data</sup> · 💊 Medications<sup>HPP · public data</sup> · 📋 Diagnoses and medical history<sup>HPP · public data</sup> |
| **Further systems in public data** | 🫁 Lung function and breathing<sup>public data</sup> · 🧠 Cognition and mental health<sup>public data</sup> · 🤰 Pregnancy and reproduction<sup>public data</sup> · 🎗️ Cancer<sup>public data</sup> · ⏳ Follow-up and mortality<sup>public data</sup> |

Taiwan, Hong Kong and Macao are counted under China. Participants analysed is the sum of each dataset's largest analysis, so a person may be counted more than once.
<!-- /generated:data-scale -->

## 📊 Results by Medical Axis

<!-- generated:axis-summary -->
| Axis | Significant | Suggestive | Inconsistent with existing results | Null | Tested |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Microbiome–host axis](docs/results.md#axis-microbiome-host) | 36 | 16 | 1 | 70 | 3,750 |
| [Sleep–cardiometabolic axis](docs/results.md#axis-sleep-cardiometabolic) | 57 | 19 | 1 | 66 | 3,472 |
| [Metabolic–liver axis](docs/results.md#axis-metabolic-liver) | 699 | 124 | 7 | 330 | 3,955 |
| [Cardiometabolic–vascular axis](docs/results.md#axis-cardiometabolic-vascular) | 14 | 121 | 10 | 1 | 4,072 |
| [Lipid–glucose axis](docs/results.md#axis-lipid-glucose) | 22 | 79 | 2 | 1 | 1,661 |
| [Glucose regulation](docs/results.md#axis-glucose-regulation) | 5 | 11 | 3 | 0 | 1,867 |
| [Body composition, bone and muscle](docs/results.md#axis-body-composition) | 8 | 58 | 13 | 4 | 4,428 |
| [Lipid metabolism](docs/results.md#axis-lipid-metabolism) | 1 | 30 | 3 | 0 | 2,389 |
| [Blood and inflammation](docs/results.md#axis-blood-inflammation) | 1 | 13 | 1 | 0 | 3,680 |
| [Kidney and hormones](docs/results.md#axis-kidney-hormones) | 0 | 4 | 0 | 0 | 1,417 |
| [Diagnosed conditions](docs/results.md#axis-diagnosed-conditions) | 0 | 4 | 0 | 0 | 2,420 |
| [Other](docs/results.md#axis-other) | 0 | 0 | 0 | 0 | 1,104 |
| **Total** | **843** | **479** | **41** | **472** | **34,215** |

All results are adjusted associations in observational data. Time-ordered designs strengthen the evidence but do not prove causation. Class definitions and every significant, suggestive, inconsistent and null result are on the [results by medical axis](docs/results.md) page.
<!-- /generated:axis-summary -->

## 🗓️ Daily Discoveries

<!-- generated:daily-list -->
| Day | Discovery | Axis | Key result |
| --- | --- | --- | --- |
| **Day 45** | [E2F1 and E2F3 respond in opposite directions in a candidate ASCL2 regulatory network in colorectal cancer](discoveries/ascl2-e2f1-e2f3-colorectal-cancer.md) | Colorectal cancer | E2F1 ↓ 45–53% · E2F3 ↑ 22–39% |
| **Day 44** | [DoAtlas identifies a four-gene TMEM200B co-expression module in colorectal cancer stroma](discoveries/tmem200b-colorectal-stroma.md) | Tumour stroma | 5 tumour datasets · 3 single-cell datasets |
| **Day 43** | [DoAtlas identifies a three-gene module associated with MKL1 activity in breast cancer](discoveries/mkl1-adirf-emp2-gamt-breast-cancer.md) | Breast cancer | RNA ↓ 52–70% · Ribosome footprints ↓ 62–88% |
| **Day 42** | [Three serum lipids show opposite patterns across glucose swings and liver fat](discoveries/lipids-glucose-excursions-and-liver-fat.md) | Lipids, glucose and liver | 4 positive and 2 negative associations |
| **Day 41** | [More android and visceral fat goes with slightly greater CGM glucose variability (MODD, SD)](discoveries/more-android-and-visceral-fat-goes-with-slightly-greater-cgm.md) | Glucose regulation | partial r 0.06548 (q = 0.00155) |
| **Day 40** | [Users of antihypertensives, fibrates and urate-lowering drugs have slightly more liver fat on ultrasound; supplement users slightly less](discoveries/users-of-antihypertensives-fibrates-and-urate-lowering-drugs.md) | Metabolic–liver axis | partial r 0.05135 (q = 3.8e-4) |
| **Day 39** | [Higher serum phosphatidylserine 44:7 and 39:1 go with lower BMI, mainly when measured close in time](discoveries/higher-serum-phosphatidylserine-44-7-and-39-1-go-with-lower.md) | Body composition, bone and muscle | partial r -0.1116 (q = 2.236e-6) |
| **Day 38** | [Leftward ECG axes, longer QTc and P wave, and shorter QT go with more ultrasound liver fat](discoveries/leftward-ecg-axes-longer-qtc-and-p-wave-and-shorter-qt-go.md) | Metabolic–liver axis | partial r -0.09698 (q = 1.375e-11) |
| **Day 37** | [NMR triglyceride-rich lipoproteins go with slightly higher mean CGM glucose](discoveries/nmr-triglyceride-rich-lipoproteins-go-with-slightly-higher.md) | Lipid–glucose axis | partial r 0.1044 (q = 0.004882) |
| **Day 36** | [Exertional and abdominal symptoms go with more liver fat on ultrasound, disinterest periods with less](discoveries/exertional-and-abdominal-symptoms-go-with-more-liver-fat-on.md) | Metabolic–liver axis | partial r 0.07302 (q = 5.455e-6) |
| **Day 35** | [More body fat and higher weight go with higher thigh-ankle pulse wave velocity](discoveries/more-body-fat-and-higher-weight-go-with-higher-thigh-ankle.md) | Cardiometabolic–vascular axis | partial r 0.1579 (q = 1.548e-5) |
| **Day 34** | [Higher alkaline phosphatase and lower albumin go with a higher liver ultrasound attenuation coefficient](discoveries/higher-alkaline-phosphatase-and-lower-albumin-go-with-a.md) | Metabolic–liver axis | partial r 0.1058 (q = 5.548e-10) |
| **Day 33** | [Higher serum TG 51:3 goes with a slightly higher red blood cell count](discoveries/higher-serum-tg-51-3-goes-with-a-slightly-higher-red-blood.md) | Blood and inflammation | partial r 0.1492 (q = 4.817e-8) |
| **Day 32** | [Larger VLDL and shifts in HDL and LDL lipid composition go with more liver fat on ultrasound](discoveries/larger-vldl-and-shifts-in-hdl-and-ldl-lipid-composition-go.md) | Metabolic–liver axis | partial r 0.2545 (q = 5.499e-15) |

[See all 18 daily discoveries →](discoveries/README.md)

26 further significant findings reproduce established biology; see [known biology recovered](discoveries/README.md#known-biology-recovered); 3 disagree with or run opposite to published studies; see [daily discoveries](discoveries/README.md).
<!-- /generated:daily-list -->

## 🤝 Open Problems: Confirm With Us

<!-- generated:open-problems -->
These associations look meaningful, but too few participants had both measures to confirm them. We offer them as open problems and invite researchers with suitable cohorts or data to confirm them with us. "Participants needed" is a rough planning figure for 80% power at two-sided α = 0.001, from the observed partial r.

| Problem | Axis | Current evidence | Participants needed to confirm |
| --- | --- | --- | ---: |
| Glycoprotein acetyls (GlycA) (NMR metabolomics) → Blood urea | Kidney and hormones | partial r 0.4829, p = 7.757e-4, n = 47 | 67 |
| Large LDL particle concentration (NMR metabolomics) → Glycated hemoglobin | Lipid–glucose axis | partial r 0.4467, p = 6.309e-4, n = 57 | 79 |
| Free cholesterol in very large HDL (NMR metabolomics) → Hematocrit | Blood and inflammation | partial r -0.4179, p = 0.008111, n = 41 | 92 |
| Mean HDL particle diameter (NMR metabolomics) → Platelet count | Blood and inflammation | partial r -0.4174, p = 0.001119, n = 60 | 92 |
| Serum uric acid → Thigh-ankle pulse wave velocity | Cardiometabolic–vascular axis | partial r -0.377, p = 0.02891, n = 54 | 128 |
| Resting ECG heart rate → Alanine aminotransferase | Metabolic–liver axis | partial r 0.3055, p = 0.03038, n = 73 | 192 |
| Phosphatidylcholine ether 34:0 (serum lipidomics) → HDL cholesterol | Lipid metabolism | partial r 0.3053, p = 1.883e-4, n = 147 | 177 |
| Diacylglycerol 36:2 (serum lipidomics) → HDL cholesterol | Lipid metabolism | partial r -0.3042, p = 5.492e-5, n = 172 | 178 |

All 479 suggestive results and the data each needs are on the [data gaps and next studies](docs/next-studies.md#suggestive) page. To work on one with us, open an [issue](https://github.com/void-LSTM/doatlas/issues) or contact us.
<!-- /generated:open-problems -->

## 🧭 Data Gaps and Next Studies

<!-- generated:gaps-short -->
| Gap | Questions | What would close it |
| --- | ---: | --- |
| Data gap: the two measures were never taken in the same participants | 228 | Measure both in the same participants, or find a cohort that measured both. |
| Data gap: too little variation or too few cases | 3,094 | Larger or enriched samples, such as disease or case–control cohorts. |
| Data gap: too few participants for the adjusted model | 107 | More participants, or a smaller adjustment set. |
| Data gap: timing or follow-up missing | 56 | Dated repeat visits and follow-up. |
| Data gap: estimate withheld because it rested on fewer than 10 participants | 465 | Larger or enriched samples, such as disease or case–control cohorts. |
| No usable result returned | 111 | Rerun the analysis. |
| **Total** | **4,061** |  |

Missing co-measurements, the sample sizes that suggestive results need and candidate replication cohorts are on the [data gaps and next studies](docs/next-studies.md) page.
<!-- /generated:gaps-short -->

## 📦 Data Downloads

<!-- generated:downloads -->
| Release | Content | Download | Size | Licence |
| --- | --- | --- | ---: | --- |
| v1 | Literature-derived base causal network | [Hugging Face](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network) | 1,026.4 MB | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| v2 | Aggregate HPP discovery results and findings | [Hugging Face](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries) | 10.3 MB | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
<!-- /generated:downloads -->

Sizes are in decimal MB. Release totals include documentation and metadata.

<details>
<summary><b>Base network files</b></summary>

| File | One row per | Rows | Size |
| --- | --- | ---: | ---: |
| `relations.parquet` | Directed graph relation | 149,383 | 30.4 MB |
| `nodes.parquet` | Graph node | 98,182 | 3.2 MB |
| `canonical_nodes.parquet` | Canonical concept node | 93,566 | 4.4 MB |
| `evidence.parquet` | Literature effect record | 4,696,704 | 740.6 MB |
| `evidence_pairs.parquet` | Directed exposure–outcome pair | 2,652,393 | 242.0 MB |
| `relation_evidence.parquet` | Link from a relation to an effect record | 278,121 | 5.8 MB |

</details>

<details>
<summary><b>Discovery results files</b></summary>

<!-- generated:results-files -->
| File | One row per | Rows | Size |
| --- | --- | ---: | ---: |
| `significant.parquet` | Significant result, with its main estimate | 843 | 0.1 MB |
| `questions.parquet` | Tested question, with its result class and main estimate | 34,215 | 2.7 MB |
| `findings.parquet` | Finding grouping related questions | 773 | <0.1 MB |
| `analyses.parquet` | Analysis of a question (main or sensitivity analysis) | 69,107 | 3.3 MB |
| `estimates.parquet` | Estimate within an analysis | 82,028 | 3.2 MB |
| `concepts.parquet` | Measured concept | 2,531 | 0.1 MB |
<!-- /generated:results-files -->

</details>

## 🚀 Quick Start

Clone the repository, then run the remaining commands from its root. The download command prints the path to the cached release. If you already have the Parquet files, set `DOATLAS_NETWORK_DIR` to the directory that contains them.

```sh
git clone https://github.com/void-LSTM/doatlas
cd doatlas
python -m pip install -r examples/requirements.txt
export DOATLAS_NETWORK_DIR="$(hf download DoAtlas/doatlas-literature-network --repo-type dataset --include '*.parquet')"
```

Look up the directed relation from age to all-cause mortality by node ID.

```python
import pyarrow.parquet as pq
from examples._load import network_dir

root = network_dir()
filters = [("source_node_id", "=", "concept:age"),
           ("target_node_id", "=", "concept:all cause mortality")]
columns = ["source_label", "target_label", "relation_id", "equation_type",
           "effect_record_count", "pair_paper_count"]
rows = pq.read_table(root / "relations.parquet", columns=columns, filters=filters)
print(rows.to_pandas().to_string(index=False))
```

```text
source_label        target_label     relation_id equation_type  effect_record_count  pair_paper_count
         age all cause mortality ie_0577a1fd812a            E2                    1               637
         age all cause mortality ie_a19890f943c0            E2                    1               637
         age all cause mortality ie_a95eeba10e9c            E2                    1               637
         age all cause mortality ie_aa72d6a7d94b            E2                    2               637
```

The same concept pair can have multiple graph relations. Each `relation_id` identifies a distinct relation. The effect-record count belongs to that relation, while the paper count summarizes the pair and repeats across rows.

## 🧩 Applications

| Application | What it answers | Guide |
| --- | --- | --- |
| Evidence lookup | What papers and estimates support a specific exposure–outcome pair? | [Guide](docs/applications.md#look-up-evidence-for-a-pair) |
| Concept neighbourhood | Which concepts have incoming or outgoing relations with this concept? | [Guide](docs/applications.md#browse-a-concept-neighbourhood) |
| Candidate mediating pathways | Which intermediate concepts could connect an exposure to an outcome? | [Guide](docs/applications.md#find-candidate-mediating-pathways) |
| Candidate confounders | Which concepts could be common causes of the exposure and outcome? | [Guide](docs/applications.md#find-candidate-confounders) |
| Evidence gaps and conflicts | Where do reported directions disagree, or where is evidence limited to cross-sectional studies? | [Guide](docs/applications.md#find-evidence-gaps-and-conflicts) |
| Cohort triangulation | How do estimates from your cohort compare with published results for comparable measures and populations? | [Guide](docs/applications.md#triangulate-your-cohorts-results) |
| Knowledge graph for machine learning | How can you export and split an edge list while limiting data leakage? | [Guide](docs/applications.md#build-a-knowledge-graph-for-machine-learning) |

## 📚 Documentation

- [Daily discoveries](discoveries/README.md)
- [Results by medical axis](docs/results.md)
- [Data gaps and next studies](docs/next-studies.md)
- [User manual](docs/manual.md)
- [Application guide](docs/applications.md)
- [Runnable examples](examples/README.md)
- [`CITATION.cff`](CITATION.cff)

## 🔓 What Is Open

The open release includes the literature-derived base causal network, aggregate HPP discovery results, documentation, and example code. The DoAtlas discovery engine is not open source.

## 🙏 Acknowledgements

We thank the Human Phenotype Project (HPP) team, and Prof. Eran Segal and Prof. Hagai Rossman for HPP's data foundation and their guidance on the data.

## 📝 Citation

Cite the technical report and the datasets you used. Cite the source papers by PMID when you use their estimates.

```bibtex
@misc{li2026doatlas,
  title={{DoAtlas-2}: A Foundation for Self-Evolving Causal Biomedical Discovery},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  archivePrefix={arXiv},
  eprint={2609.35107},
  doi={10.48550/arXiv.2609.35107}
}

@misc{doatlas2026network,
  title={DoAtlas literature-derived base causal network (version 1)},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  url={https://huggingface.co/datasets/DoAtlas/doatlas-literature-network}
}

@misc{doatlas2026hppresults,
  title={DoAtlas HPP discovery results (version 1)},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  url={https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries}
}
```

## ⚖️ License

The example code is under the [MIT licence](LICENSE). Both datasets are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## ✉️ Contact

CONTACT
