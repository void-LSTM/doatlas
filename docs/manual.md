# DoAtlas network user manual

[中文](manual_zh.md)

## Install and download

From the [repository](https://github.com/void-LSTM/doatlas) root, install pandas, PyArrow, and the Hugging Face client. Python 3.11 was used to check the examples.

```sh
python -m pip install -r examples/requirements.txt
```

Each script uses `DOATLAS_NETWORK_DIR` when set. Point it at a directory containing the Parquet files from the same release.

```sh
export DOATLAS_NETWORK_DIR="/path/to/literature-network"
```

With the variable unset, the scripts use `huggingface_hub.snapshot_download` to fetch and cache the files from the [Hugging Face dataset](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network). To download explicitly and then use the cache path:

```sh
export DOATLAS_NETWORK_DIR="$(hf download DoAtlas/doatlas-literature-network --repo-type dataset --include '*.parquet')"
```

## Data model

The graph gives named directed relations. The literature index covers a broader set of exposure–outcome pairs. Each arrow has a source and a target, and the order is part of the join key.

```mermaid
erDiagram
    CANONICAL_NODES o|--o{ NODES : "split member_ids by semicolon to match relation_node_id"
    NODES ||--o{ RELATIONS : "relation_node_id to source_node_id"
    NODES ||--o{ RELATIONS : "relation_node_id to target_node_id"
    NODES o|..o{ EVIDENCE_PAIRS : "relation_node_id to source_node_id"
    NODES o|..o{ EVIDENCE_PAIRS : "relation_node_id to target_node_id"
    RELATIONS ||--o{ RELATION_EVIDENCE : "relation_id"
    EVIDENCE ||--o{ RELATION_EVIDENCE : "evidence_id"
    EVIDENCE_PAIRS o|--o{ RELATIONS : "source_node_id and target_node_id"
    EVIDENCE_PAIRS o|--o{ EVIDENCE : "pair keys to internal_source_node_id and internal_target_node_id"

    CANONICAL_NODES {
        string canonical_id PK
        string member_ids
    }
    NODES {
        string relation_node_id PK
    }
    RELATIONS {
        string relation_id PK
        string source_node_id FK
        string target_node_id FK
    }
    RELATION_EVIDENCE {
        string relation_id PK, FK
        string evidence_id PK, FK
    }
    EVIDENCE {
        string evidence_id PK
        string internal_source_node_id
        string internal_target_node_id
    }
    EVIDENCE_PAIRS {
        string source_node_id PK
        string target_node_id PK
    }
```

- **Graph endpoints.** Join each of the two node keys in `relations` to `nodes.relation_node_id`. To map graph nodes to canonical concepts, split `canonical_nodes.member_ids` on semicolons and explode it into one row per member before joining. Review the canonical row's `status` and `kind` when combining concepts.
- **Relation-specific evidence.** Join `relations.relation_id` to `relation_evidence.relation_id`, then join `relation_evidence.evidence_id` to `evidence.evidence_id`. This path recovers the records linked to a particular relation.
- **All indexed evidence for a pair.** Match both `evidence_pairs` node keys to `evidence.internal_source_node_id` and `evidence.internal_target_node_id` in that order. Use those normalized keys for the join. The similarly named `evidence.source_node_id` and `evidence.target_node_id` preserve source-record identifiers.
- **Coverage.** A directed pair can have several graph relations. Many indexed pairs have no graph relation, and their endpoints need not appear in `nodes`. Use a left join from graph relations if you want to retain relations that lack a pair summary. Pair summaries can differ from counts recomputed on the effect records. Recompute counts from the rows after applying your eligibility and QC criteria.

## Column dictionaries

Types come from the release's Arrow schemas. Examples are independent values sampled from each table. `null` indicates a missing value in the sample. An ellipsis marks an excerpt, and provenance labels marked as omitted are available in the data.

### `relations.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `relation_id` | `string` | Released graph relation identifier. | `ie_0000be51d5ed` |
| `equation_type` | `string` | Broad outcome or model category. | `E1` |
| `effect_record_count` | `int64` | Count of effect records linked to this relation. | `1` |
| `numeric_effect_record_count` | `int64` | Linked records with a usable numeric effect. | `0` |
| `null_effect_record_count` | `int64` | Linked records marked as lacking a usable numeric effect. | `1` |
| `effect_claim_count` | `int64` | Claim count in the linked evidence summary. | `1` |
| `conflicted_effect_record_count` | `int64` | Linked records flagged as conflicting in the relation summary. | `0` |
| `conflicted_numeric_effect_record_count` | `int64` | Numeric linked records flagged as conflicting. | `0` |
| `effect_backfill_status` | `string` | Availability of linked records and a unique numeric effect. | `linked_null_only` |
| `source_node_id` | `string` | Exposure node key in the graph. | `concept:patient sex` |
| `target_node_id` | `string` | Outcome node key in the graph. | `concept:radial access` |
| `source_label` | `string` | Display label for the exposure. | `patient sex` |
| `target_label` | `string` | Display label for the outcome. | `radial access` |
| `source_normalized_label` | `string` | Normalized exposure label for lookup. | `patient sex` |
| `target_normalized_label` | `string` | Normalized outcome label for lookup. | `radial access` |
| `effect_source_variant_count` | `int64` | Number of source variants represented in the linked records. | `1` |
| `reported_value_count` | `int64` | Linked records with a reported numeric value. | `0` |
| `analysis_value_count` | `int64` | Linked records with a standardized analysis value. | `0` |
| `unique_numeric_evidence_id` | `string` | Evidence key for the unique numeric effect, when available. | `bfev1_ba2e0fbb98f9e2c3fa59f57ef9203965` |
| `unique_numeric_value` | `double` | Value of that effect on its stored numeric scale. | `0.086178` |
| `unique_numeric_measure` | `string` | Measure of that effect, such as a rate ratio. | `incidence_rate_ratio` |
| `unique_numeric_scale` | `string` | Scale of the stored numeric value. | `log` |
| `unique_reported_value` | `double` | Value of the unique effect on its reported scale. | `1.09` |
| `unique_reported_ci_lower` | `double` | Lower confidence bound on the reported scale. | `1.02` |
| `unique_reported_ci_upper` | `double` | Upper confidence bound on the reported scale. | `1.17` |
| `unique_reported_scale` | `string` | Scale of the reported value and bounds. | `identity` |
| `unique_analysis_value` | `double` | Value of the unique effect on the analysis scale. | `0.086178` |
| `unique_analysis_ci_lower` | `double` | Lower confidence bound on the analysis scale. | `0.019803` |
| `unique_analysis_ci_upper` | `double` | Upper confidence bound on the analysis scale. | `0.157004` |
| `unique_analysis_scale` | `string` | Scale of the analysis value and bounds. | `log` |
| `literature_provenance` | `string` | JSON text with provenance for the literature record associated with the relation, including its PubMed reference. | `{"provenance": {"ref": "33689730", …}, …}` |
| `study_context` | `string` | JSON text with extracted population, exposure, outcome, adjustment and identification context. | `{"iota": {"X": "patient sex", …}, …}` |
| `pair_paper_count` | `int64` | Paper count stored for the directed evidence pair. | `1` |
| `pair_claim_count` | `int64` | Claim count stored for the pair. | `1` |
| `pair_occurrence_count` | `int64` | Evidence occurrence count stored for the pair. | `1` |
| `pair_numeric_occurrence_count` | `int64` | Numeric occurrence count stored for the pair. | `0` |
| `pair_rct_count` | `int64` | Randomized controlled trial count in the pair summary. | `1` |
| `pair_cohort_count` | `int64` | Cohort count in the pair summary. | `0` |
| `pair_mr_count` | `int64` | Mendelian randomization count in the pair summary. | `0` |
| `pair_cross_sectional_count` | `int64` | Cross-sectional count in the pair summary. | `0` |
| `pair_increase_count` | `int64` | Count with an increasing direction in the pair summary. | `0` |
| `pair_decrease_count` | `int64` | Count with a decreasing direction in the pair summary. | `0` |
| `pair_no_change_count` | `int64` | Count with a no-change direction in the pair summary. | `0` |
| `pair_direction_conflict` | `bool` | Stored direction-conflict flag for the pair. | `false` |
| `pair_minimum_reported_n` | `int64` | Smallest reported sample size in the pair summary. | `629` |
| `pair_maximum_reported_n` | `int64` | Largest reported sample size in the pair summary. | `629` |

### `nodes.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `relation_node_id` | `string` | Released node key used at graph relation endpoints. | `concept:10 year mortality` |
| `label` | `string` | Display label for the graph node. | `10 year mortality` |
| `normalized_label` | `string` | Normalized label for lookup. | `10 year mortality` |
| `canonical_exact_id_match` | `bool` | Stored exact-identifier match flag from canonical mapping. Use the membership column for joins. | `true` |
| `out_degree` | `int64` | Number of outgoing graph relations. | `0` |
| `in_degree` | `int64` | Number of incoming graph relations. | `3` |
| `total_degree` | `int64` | Total incident relation degree as stored. | `3` |

### `canonical_nodes.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `canonical_id` | `string` | Released identifier for the canonical concept. | `canon:0000bf4f13ba` |
| `canonical_label` | `string` | Display label for the canonical concept. | `length of stay` |
| `normalized_label` | `string` | Normalized canonical label. | `length of stay` |
| `normalized_label_group_id` | `string` | Identifier of the normalized-label group. | `label_group:86818721a2403b2eab7962f8` |
| `normalized_label_duplicate_count` | `int64` | Stored count associated with the repeated normalized-label group. | `65` |
| `kind` | `string` | Broad concept category. | `phenotype` |
| `layer` | `string` | Graph category carried by the canonical row. | Provenance label omitted |
| `n_members` | `int64` | Stored number of member identifiers. | `2` |
| `status` | `string` | Recorded mapping status for the canonical concept. | `dropped` |
| `member_ids` | `string` | Semicolon-delimited string of released member node IDs. Split before joining. | `concept:post operative length of stay;concept:postoperative length of stay` |

### `relation_evidence.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `relation_id` | `string` | Key of the directed graph relation. | `ie_0000be51d5ed` |
| `evidence_id` | `string` | Key of a literature effect record linked to that relation. | `bfev1_c680ae4aa405d1ed20727b1174f0cdd1` |

### `evidence_pairs.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `source_node_id` | `string` | Normalized exposure node key in the pair index. | `concept:limbus morphology` |
| `target_node_id` | `string` | Normalized outcome node key in the pair index. | `concept:time to concentricity transformation` |
| `source_label` | `string` | Display label for the exposure. | `limbus morphology` |
| `target_label` | `string` | Display label for the outcome. | `time to concentricity transformation` |
| `occurrence_count` | `int64` | Stored count of evidence occurrences for the pair. | `1` |
| `numeric_occurrence_count` | `int64` | Occurrences with a usable numeric effect. | `1` |
| `null_effect_occurrence_count` | `int64` | Occurrences without a usable numeric effect. | `0` |
| `claim_count` | `int64` | Stored claim count for the pair. | `1` |
| `paper_count` | `int64` | Stored paper count for the pair. | `1` |
| `source_edge_count` | `int64` | Stored count of source claims or edges represented in the pair summary. | `1` |
| `study_design_count` | `int64` | Stored number of distinct study-design categories. | `1` |
| `measure_count` | `int64` | Stored number of distinct effect-measure categories. | `1` |
| `scale_count` | `int64` | Stored number of distinct effect scales. | `1` |
| `increase_count` | `int64` | Stored count with an increasing direction. | `1` |
| `decrease_count` | `int64` | Stored count with a decreasing direction. | `0` |
| `no_change_count` | `int64` | Stored count with a no-change direction. | `0` |
| `rct_count` | `int64` | Randomized controlled trial count in the pair summary. | `0` |
| `cohort_count` | `int64` | Cohort count in the pair summary. | `1` |
| `mr_count` | `int64` | Mendelian randomization count in the pair summary. | `0` |
| `cross_sectional_count` | `int64` | Cross-sectional count in the pair summary. | `0` |
| `minimum_reported_n` | `int64` | Smallest reported sample size in the pair summary. | `35` |
| `maximum_reported_n` | `int64` | Largest reported sample size in the pair summary. | `35` |
| `direction_conflict` | `bool` | Stored flag for conflicting directions in the pair summary. | `false` |
| `example_evidence_id` | `string` | Example effect-record key. | `bfev1_42c886cd226ebefa415e524d536eef8b` |
| `example_claim_id` | `string` | Example claim key. | `bfclm1_eb5af0ead21337e86ea79e6a0ee6ef39` |
| `example_paper_id` | `string` | Example paper identifier. | `32349601` |

### `evidence.parquet`

| Column | Arrow type | Meaning | Example from the release |
| --- | --- | --- | --- |
| `schema_version` | `string` | Version recorded for an individual effect record. | `1.1.0` |
| `evidence_id` | `string` | Released key of the effect record. | `bfev1_748c542367005ddf8b4fb49a54a26136` |
| `claim_id` | `string` | Key for grouping records that represent the same claim. | `bfclm1_8f77e911b255aaa11138fab8529de538` |
| `semantic_fingerprint` | `string` | Hash of the record's semantic fields. | `sha256:d61e58ab7ef3ad604e6f388e35fab27267af706b079b2f6924ac3d2c889d125f` |
| `numeric_fingerprint` | `string` | Hash of the numeric representation when available. | `sha256:bee5a0b41aa6018a157cef6d50796eaff3ab954d373423883c5cb6ba79489e1b` |
| `source_variant` | `string` | Provenance category for the upstream version of the record. | Provenance label omitted |
| `paper_id` | `string` | Paper identifier carried by the record. | `10638900` |
| `pmid` | `string` | PubMed identifier for source verification. | `10638900` |
| `source_edge_id` | `string` | Provenance identifier for the upstream claim. | Provenance label omitted |
| `analysis_id` | `string` | Provenance label for an analysis within the source paper record. | Provenance label omitted |
| `intervention_class` | `string` | Intervention category when available. | `drug` |
| `layer` | `string` | Graph category carried by the evidence record. | `intervention` |
| `source_label` | `string` | Extracted exposure label. | `epidural bupivacaine blockade` |
| `target_label` | `string` | Extracted outcome label. | `whole-body protein breakdown` |
| `source_node_id` | `string` | Exposure identifier as carried by the source record. | `intervention_drug_a48264a06bee45753fa83b2e` |
| `target_node_id` | `string` | Outcome identifier as carried by the source record. | `rawconcept_b092e4f52d82a492be029ba6` |
| `internal_source_node_id` | `string` | Normalized exposure key for joins to the directed pair index. | `concept:epidural bupivacaine blockade` |
| `internal_target_node_id` | `string` | Normalized outcome key for joins to the directed pair index. | `concept:whole body protein breakdown` |
| `equation_type` | `string` | Broad outcome or model category. | `E1` |
| `equation_subtype` | `string` | More specific model category. | `E1-continuous` |
| `study_design` | `string` | Extracted study design. | `RCT` |
| `evidence_grade` | `string` | Recorded evidence grade. Inspect the study before relying on it. | `A` |
| `identification_strategy` | `string` | Extracted strategy used to identify or estimate the relationship. | `conditional_ignorability` |
| `identification_status` | `string` | Recorded characterization of identification. | `identified` |
| `population` | `string` | Extracted description of the study population. | `healthy volunteers after a 12-h overnight fast without surgery` |
| `contrast` | `string` | Compared treatments, levels, or exposure change. | `epidural blockade with bupivacaine vs no epidural blockade in the fasted state` |
| `contrast_type` | `string` | Category of exposure comparison. | `level_contrast` |
| `subgroup` | `string` | Population subset for the estimate. | `null` |
| `time_horizon` | `string` | Reported follow-up or outcome time horizon. | `P1W` |
| `exposure_unit` | `string` | Reported exposure unit. | `null` |
| `outcome_unit` | `string` | Reported outcome unit. | `umol/kg/min` |
| `outcome_definition` | `string` | Extracted definition of the measured outcome. | `rate of appearance of leucine used as whole-body protein breakdown` |
| `model` | `string` | Reported statistical model or test. | `two-factorial ANOVA` |
| `link_function` | `string` | Link function used by the fitted model, when available. | `identity` |
| `model_formula` | `string` | Extracted or structured description of the model equation. | `E[whole-body protein breakdown \| epidural bupivacaine blockade] = beta_0 + beta_1 * epidural bupivacaine blockade` |
| `measure` | `string` | Normalized effect measure. | `beta` |
| `measure_raw` | `string` | Effect measure as represented by the source extraction. | `BETA` |
| `measure_family` | `string` | Broad effect measure family, such as a difference or ratio. | `difference` |
| `reported_scale` | `string` | Scale of effect values as reported. | `identity` |
| `reported_value` | `double` | Numeric effect estimate on the reported scale. | `-18.0` |
| `reported_ci_lower` | `double` | Lower confidence bound on the reported scale. | `0.82` |
| `reported_ci_upper` | `double` | Upper confidence bound on the reported scale. | `1.26` |
| `reported_value_raw` | `string` | String representation of the source estimate. | `-18` |
| `reported_ci_raw` | `string` | String representation of the source interval. | `[null,null]` |
| `analysis_scale` | `string` | Scale used for the standardized numeric representation. | `identity` |
| `analysis_value` | `double` | Numeric effect estimate on the analysis scale. | `-18.0` |
| `analysis_ci_lower` | `double` | Lower confidence bound on the analysis scale. | `-0.198451` |
| `analysis_ci_upper` | `double` | Upper confidence bound on the analysis scale. | `0.231112` |
| `analysis_transform` | `string` | Transformation from the reported scale, when recorded. | `identity` |
| `ci_level` | `double` | Confidence level expressed as a proportion. | `0.95` |
| `p_value` | `double` | Parsed numeric p-value or bound. Read with its operator. | `0.001` |
| `p_value_operator` | `string` | Operator attached to the recorded p-value. | `<` |
| `p_value_raw` | `string` | Source representation of the significance result. | `not significant` |
| `n` | `int64` | Reported analysis sample size when parsed. | `50` |
| `n_raw` | `string` | Source representation of the sample size. | `50` |
| `direction` | `string` | Recorded direction category when available. | `decrease` |
| `adjustment_set` | `list<element: string>` | List of extracted covariates or adjustment terms. | `[]` |
| `numeric_status` | `string` | Status of the numeric representation. | `null_effect` |
| `source_qc_verdict` | `string` | Quality verdict carried by the source record. | `not_assessed` |
| `qc_status` | `string` | Release quality-control verdict. | `warn` |
| `qc_flags` | `list<element: string>` | List of recorded quality or interpretation issues. | `['missing_numeric_effect', 'p_value_unparsed', 'source_qc_not_assessed', 'target_node_unresolved']` |

### Reading the equation categories

`E1` covers outcomes at one time point, `E2` covers events or conditions, and `E3` covers trajectories or repeated measurements. In the evidence table, `equation_subtype` gives a more specific model category. Compare the actual measure, scale, time point, and contrast before comparing estimates. [Dataset documentation](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network)

## Joins and recipes

Run these commands from the repository root. The outputs are from the release. Ellipses mark omitted lines.

### Find a graph relation and its linked records

Use [quickstart.py](../examples/quickstart.py) to locate the directed pair in `relations` and [evidence_for_pair.py](../examples/evidence_for_pair.py) to traverse the link table.

```sh
python examples/quickstart.py age 'all cause mortality' --limit 2
```

```text
Graph relations: 4
source_label        target_label     relation_id equation_type  effect_record_count  pair_paper_count
         age all cause mortality ie_0577a1fd812a            E2                    1               637
         age all cause mortality ie_a19890f943c0            E2                    1               637
```

```sh
python examples/evidence_for_pair.py age 'all cause mortality' --linked --rows 2
```

```text
Graph relations: 4; relation–evidence links: 5
    relation_id                            evidence_id     pmid study_design      measure  reported_value  reported_ci_lower  reported_ci_upper direction        numeric_status qc_status
ie_a19890f943c0 bfev1_3f0be09e80e889f240dbd3a55d0af6ec 26884616       cohort hazard_ratio               —                  —                  —      None           null_effect      warn
…
```

### Look up the broader literature index

Use [evidence_for_pair.py](../examples/evidence_for_pair.py) to read the pair summary and sample rows from `evidence` using the two normalized keys. Prefer node IDs for exact, repeatable queries across tables.

```sh
python examples/evidence_for_pair.py concept:age 'concept:all cause mortality' --ids
```

```text
Literature pairs: 1
source_label        target_label  paper_count  occurrence_count  numeric_occurrence_count  direction_conflict
         age all-cause mortality          637              1001                       744                True
```

```sh
python examples/evidence_for_pair.py 'body mass index' 'systolic blood pressure' --rows 3
```

```text
Literature pairs: 1
   source_label            target_label  paper_count  occurrence_count  numeric_occurrence_count  direction_conflict
body mass index systolic blood pressure           42                58                        39               False
Evidence sample: body mass index -> systolic blood pressure
    pmid study_design measure  reported_value  reported_ci_lower  reported_ci_upper direction        numeric_status qc_status
…
```

### Browse a neighbourhood

Use [concept_neighbourhood.py](../examples/concept_neighbourhood.py) to filter relations on either endpoint. The console preview groups rows by directed pair.

```sh
python examples/concept_neighbourhood.py age --limit 3
```

```text
Incident graph relations: 568
Incident directed pairs: 538
source_label        target_label  pair_paper_count
         age all cause mortality             637.0
         age    overall survival             624.0
         age           mortality             349.0
```

### Join legs through a shared concept

Use [candidate_paths.py](../examples/candidate_paths.py) to match the first leg's target key to the second leg's source key. Use [confounder_candidates.py](../examples/confounder_candidates.py) to match two claims on their source keys.

```sh
python examples/candidate_paths.py 'concept:body mass index' concept:hypertension --ids --limit 4
```

```text
Candidate paths: 115
                mediator  papers_source_to_mediator  papers_mediator_to_target
     waist circumference                         13                         16
 systolic blood pressure                         42                         12
…
```

```sh
python examples/confounder_candidates.py 'concept:body mass index' concept:hypertension --ids --limit 4
```

```text
Candidate common-cause paths: 277
       source_label  papers_to_exposure  papers_to_outcome
                age                  31                 32
                sex                  27                 25
…
```

### Flag limited design coverage

Use [evidence_gaps.py](../examples/evidence_gaps.py) to read the pair's direction flag and study-design counts. The cross-sectional-only flag requires that the index reports one design category and a positive cross-sectional count. Confirm the underlying records, particularly when their design is missing or uncertain.

```sh
python examples/evidence_gaps.py age 'diastolic blood pressure response'
```

```text
Literature pairs: 1
source_label                      target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
         age diastolic blood pressure response            1                   1                      1               0               0                0               False                  True
```

## Caveats

- **Extraction.** Language-model extraction can misread labels, contrasts, effects, intervals, and directions. Use `pmid` to check the source paper, especially before citing a number.
- **Quality control.** The release retains `pass`, `warn`, and `fail` values of `qc_status`. Read `qc_flags` for the reasons, such as an unresolved endpoint or missing numeric effect. A pass says that the record passed the recorded checks. Assess the original design and analysis separately.
- **Missing effects.** `numeric_status = null_effect` means that the release has no usable numeric effect for the record. Keep the effect missing when aggregating or training a model. A reported null association requires evidence from the paper.
- **Causal interpretation.** An arrow represents an extracted claim. Assess causal identification using the study design, time ordering, adjustment set, contrast, and identification assumptions. Cross-sectional designs have limited ability to establish time order. A randomized trial supports its assigned contrast when the design and analysis are sound. Mendelian randomization depends on instrument validity and addresses a potentially different estimand.
- **Independence.** A paper can report several models, subgroups, or estimates from the same cohort. Some papers reuse participants. Count independent studies only after checking provenance and cohort overlap.

## FAQ

**Why is a pair missing?** Check direction, spelling, and concept granularity. Try `--regex` for candidate labels and `--ids` once you know the identifiers. A missing match describes coverage of this release and query.

**Why is `pair_paper_count` repeated?** It summarizes an ordered pair. If your analysis is at the pair level, keep one row per pair key, or use `evidence_pairs` directly.

**Can I combine the leg estimates into a mediation effect?** Estimate mediation in data suitable for that question, with compatible measurements, time ordering, and defensible identification assumptions. Use the released paths to nominate candidates.

**Where are the cohort results?** Browse the [daily discoveries](../discoveries/README.md), the [results by medical axis](results.md) and the [data gaps and next studies](next-studies.md), or download the [HPP discovery results dataset](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries).

## Versioning and citation

This manual describes release v1. For a reproducible analysis, keep the exact release files and record the Hugging Face dataset revision you used. Use the release checksum manifest to verify the files and keep the file versions together across joins.

Cite the technical report and the datasets you used. Cite the source papers by PMID when you use their estimates. [Citation metadata](../CITATION.cff)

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
  title={DoAtlas HPP discovery results},
  author={Li, Yulong and Xia, Rong and Zhang, Yuxuan and Chen, Jianxu and Liu, Xiwei and Xue, Haochen and Li, Maosheng and Liu, Yuhang and Yuan, Yibo and Xie, Yutong and Li, Chong and Su, Jionglong and Rossman, Hagai and Segal, Eran and Razzak, Imran},
  year={2026},
  url={https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries}
}
```
