# Applications

[中文](applications_zh.md)

The examples below use the literature release. Install the dependencies and set the release location as described in the [manual](manual.md#install-and-download). Outputs are excerpts from the runnable scripts.

## Look up evidence for a pair

Find literature for body mass index (BMI) as the exposure and systolic blood pressure as the outcome. [Runnable example](../examples/evidence_for_pair.py)

```sh
python examples/evidence_for_pair.py 'body mass index' 'systolic blood pressure' --rows 3
```

```text
Literature pairs: 1
   source_label            target_label  paper_count  occurrence_count  numeric_occurrence_count  direction_conflict
body mass index systolic blood pressure           42                58                        39               False
Evidence sample: body mass index -> systolic blood pressure
    pmid study_design measure  reported_value  reported_ci_lower  reported_ci_upper direction        numeric_status qc_status
25490400           MR    beta               —                  —                  —      None           null_effect      warn
11165203       cohort    beta           0.888                  —                  —  increase reported_and_analysis      warn
22261507       cohort    beta           0.080                  —                  —  increase reported_and_analysis      warn
```

The index summarizes the pair across publications. Inspect the underlying records and open the source articles to compare exposure units, outcome definitions, and designs. The sample includes an MR record without a usable numeric effect and cohort estimates marked for review.

## Browse a concept neighbourhood

Use the age node to see directions and which neighbouring concepts have the most indexed papers. [Runnable example](../examples/concept_neighbourhood.py)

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

The neighbourhood includes incoming and outgoing claims. The preview groups relations by ordered pair. Similar labels such as `mortality` and `all cause mortality` warrant a definition check before pooling.

## Find candidate mediating pathways

Join indexed pairs to find intermediates on paths from BMI to hypertension. The example ranks by the smaller of the two paper counts. [Runnable example](../examples/candidate_paths.py)

```sh
python examples/candidate_paths.py 'concept:body mass index' concept:hypertension --ids --limit 4
```

```text
Candidate paths: 115
                mediator  papers_source_to_mediator  papers_mediator_to_target
     waist circumference                         13                         16
 systolic blood pressure                         42                         12
diastolic blood pressure                         35                          9
                     age                          8                         32
```

Joining two literature legs can produce biologically implausible orderings, such as age appearing as a mediator of BMI, so every candidate path needs subject-matter review before it is treated as a hypothesis. Waist circumference may describe overlapping adiposity, and a blood pressure measurement may define the outcome.

## Find candidate confounders

Look for upstream concepts with indexed claims pointing to both BMI and hypertension. [Runnable example](../examples/confounder_candidates.py)

```sh
python examples/confounder_candidates.py 'concept:body mass index' concept:hypertension --ids --limit 4
```

```text
Candidate common-cause paths: 277
       source_label  papers_to_exposure  papers_to_outcome
                age                  31                 32
                sex                  27                 25
     smoking status                  11                 21
waist circumference                   7                 16
```

Age and smoking status are candidates for a question-specific causal diagram. Waist circumference appears in both path searches. Its role depends on the question and measurement timing. Use domain knowledge and design to decide which variables precede exposure, which are mediators or colliders, and which to adjust for.

## Find evidence gaps and conflicts

Screen a pair for mixed directions, and another for evidence limited to cross-sectional studies. [Runnable example](../examples/evidence_gaps.py)

```sh
python examples/evidence_gaps.py 'body mass index' 'type 2 diabetes'
```

```text
Literature pairs: 1
   source_label    target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
body mass index type 2 diabetes           39                   5                      0             123              17                0                True                 False
```

BMI and type 2 diabetes have reports in both directions of effect for this ordered pair. A direction conflict can reflect differing contrasts, populations, models, or extraction errors. It is a reason to inspect the records rather than vote across signs.

```sh
python examples/evidence_gaps.py age 'diastolic blood pressure response'
```

```text
Literature pairs: 1
source_label                      target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
         age diastolic blood pressure response            1                   1                      1               0               0                0               False                  True
```

The indexed evidence for age and diastolic blood pressure response is cross-sectional only. The linked literature sample identifies the design and source paper. [Runnable evidence lookup](../examples/evidence_for_pair.py)

```sh
python examples/evidence_for_pair.py age 'diastolic blood pressure response' --rows 1
```

```text
Literature pairs: 1
source_label                      target_label  paper_count  occurrence_count  numeric_occurrence_count  direction_conflict
         age diastolic blood pressure response            1                 1                         0               False
Evidence sample: age -> diastolic blood pressure response
    pmid    study_design measure  reported_value  reported_ci_lower  reported_ci_upper direction numeric_status qc_status
15475601 cross-sectional    beta               —                  —                  —      None    null_effect      warn
```

Look for longitudinal studies to address time order. Check reverse coverage separately when the requested direction has no indexed pair.

```sh
python examples/evidence_gaps.py 'diastolic blood pressure response' age
```

```text
Literature pairs: 0
Literature pairs in reverse direction: 1
```

## Triangulate your cohort's results

Suppose your cohort estimates an association between BMI and incident type 2 diabetes. Retrieve literature with numeric values, then match study population, outcome definition, exposure increment, adjustment, and effect measure before comparing. [Runnable example](../examples/evidence_for_pair.py)

```sh
python examples/evidence_for_pair.py 'body mass index' 'type 2 diabetes' --rows 3 --numeric-only
```

```text
Literature pairs: 1
   source_label    target_label  paper_count  occurrence_count  numeric_occurrence_count  direction_conflict
body mass index type 2 diabetes           39               208                       140                True
Evidence sample: body mass index -> type 2 diabetes
    pmid study_design    measure  reported_value  reported_ci_lower  reported_ci_upper direction        numeric_status qc_status
17141913       cohort odds_ratio             1.2                0.6                2.6  increase reported_and_analysis      warn
17141913       cohort odds_ratio             0.7                0.2                2.3  decrease reported_and_analysis      warn
17141913       cohort odds_ratio             2.4                1.1                5.1  increase reported_and_analysis      warn
```

The displayed odds ratios come from the same PMID. Check which contrasts and subgroups produced them, and compare the confidence intervals with your own. Assess whether your cohort and the paper share participants before calling agreement independent. Use `--numeric-only` for inspection and review omitted records when defining coverage.

## Build a knowledge graph for machine learning

Export an age-centred edge list with stable node and relation identifiers. The command writes CSV to standard output. [Runnable example](../examples/concept_neighbourhood.py)

```sh
python examples/concept_neighbourhood.py age --csv --limit 2
```

```csv
source_node_id,target_node_id,source_label,target_label,relation_id,equation_type,pair_paper_count
concept:age,concept:all cause mortality,age,all cause mortality,ie_0577a1fd812a,E2,637.0
concept:age,concept:all cause mortality,age,all cause mortality,ie_a19890f943c0,E2,637.0
```

For graph modelling, keep parallel edges when the relation is the unit of analysis. For pair-level link prediction, group rows by directed pair before splitting so variants of the same relation do not cross the train/test boundary. Use `relation_evidence` and `evidence` to identify shared PMIDs and claims, and consider grouping by study or splitting by publication time. If testing on unseen concepts, separate canonical members together. Derive degrees, coverage, and other features from the training graph only. Audit positive edges for extraction noise, and treat absent edges as unlabelled unless you have curated negative examples.
