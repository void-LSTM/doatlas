<a id="applications"></a>
# 应用指南

[English](applications.md)

以下示例使用已发布的文献数据。请按[用户手册](manual_zh.md#install-and-download)安装依赖并设置数据目录。下文的输出均摘自可运行脚本。

<a id="look-up-evidence-for-a-pair"></a>
## 检索概念对的文献证据

检索以体重指数（body mass index, BMI）为暴露、以收缩压为结局的文献。[可运行示例](../examples/evidence_for_pair.py)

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

索引汇总了各篇论文中有关该概念对的证据。查看效应记录并查阅原始论文，比较暴露单位、结局定义和研究设计（study design）。示例中有一条缺少可用数值效应的孟德尔随机化（Mendelian randomization, MR）记录，还有标记为需复核的队列研究（cohort study）估计值。

<a id="browse-a-concept-neighbourhood"></a>
## 浏览概念邻域

以年龄节点为例，查看关系方向，以及哪些相邻概念对应的索引论文最多。[可运行示例](../examples/concept_neighbourhood.py)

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

概念邻域（concept neighbourhood）包含指向该概念和由该概念指向其他概念的文献主张。预览按有向概念对分组。合并 `mortality` 和 `all cause mortality` 等标签相近的结果之前，应先核对各自的定义。

<a id="find-candidate-mediating-pathways"></a>
## 查找候选中介路径

连接索引中的概念对，寻找体重指数与高血压之间候选中介路径（candidate mediating pathways）上的中间概念。示例按两段关系中较小的论文数排序。[可运行示例](../examples/candidate_paths.py)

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

拼接两段文献关系可能得到生物学上不合理的顺序，例如将年龄列为体重指数的中介。因此，提出假设前，应依据领域知识逐条审查候选路径。腰围可能反映与体重指数重叠的脂肪蓄积特征，而血压测量值可能用于定义结局。

<a id="find-candidate-confounders"></a>
## 查找候选混杂因素

在索引中寻找同时指向体重指数和高血压的上游概念，将其作为候选混杂因素（candidate confounders）。[可运行示例](../examples/confounder_candidates.py)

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

年龄和吸烟状况可作为针对具体研究问题绘制因果图时的候选变量。腰围在两类路径检索中均有出现，其作用取决于研究问题和测量时间。结合领域知识和研究设计，判断哪些变量先于暴露，哪些是中介变量或碰撞变量（collider），以及应调整哪些变量。

<a id="find-evidence-gaps-and-conflicts"></a>
## 查找证据空白与冲突

检查一个概念对的效应方向是否存在分歧，并检查另一个概念对的证据是否仅来自横断面研究（cross-sectional study）。[可运行示例](../examples/evidence_gaps.py)

```sh
python examples/evidence_gaps.py 'body mass index' 'type 2 diabetes'
```

```text
Literature pairs: 1
   source_label    target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
body mass index type 2 diabetes           39                   5                      0             123              17                0                True                 False
```

在体重指数指向 2 型糖尿病的有向概念对中，文献报告的效应方向有增有减。方向冲突可能源于暴露对比、人群或模型不同，也可能源于提取错误。遇到此类分歧，应逐条检查记录，避免仅凭正负方向的数量下结论。

```sh
python examples/evidence_gaps.py age 'diastolic blood pressure response'
```

```text
Literature pairs: 1
source_label                      target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
         age diastolic blood pressure response            1                   1                      1               0               0                0               False                  True
```

年龄与舒张压反应的索引证据仅来自横断面研究。检索到的文献示例给出了研究设计和来源论文。[可运行的证据检索示例](../examples/evidence_for_pair.py)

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

可查找纵向研究（longitudinal study）以厘清时间顺序。若索引未收录所查询方向的概念对，请另行检查反向关系的收录情况。

```sh
python examples/evidence_gaps.py 'diastolic blood pressure response' age
```

```text
Literature pairs: 0
Literature pairs in reverse direction: 1
```

<a id="triangulate-your-cohorts-results"></a>
## 对队列结果进行三角互证

假设您的队列研究估计了体重指数与新发 2 型糖尿病的关联。进行三角互证（triangulation）时，先检索带有数值的文献记录，再核对研究人群、结局定义、暴露增量、调整方式及效应度量，确保结果具有可比性。[可运行示例](../examples/evidence_for_pair.py)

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

示例中的比值比（odds ratio）均来自同一 PMID。请核查各估计值对应的暴露对比和亚组，并将其置信区间（confidence interval, CI）与本队列的结果比较。在将结果一致视为独立证据前，先核实本队列与该论文是否有重叠的参与者。可用 `--numeric-only` 查看带数值的记录，并在界定证据覆盖范围时检查被排除的记录。

<a id="build-a-knowledge-graph-for-machine-learning"></a>
## 构建面向机器学习的知识图谱

导出以年龄为中心的边列表，保留稳定的节点和关系标识符。命令将 CSV 写入标准输出。[可运行示例](../examples/concept_neighbourhood.py)

```sh
python examples/concept_neighbourhood.py age --csv --limit 2
```

```csv
source_node_id,target_node_id,source_label,target_label,relation_id,equation_type,pair_paper_count
concept:age,concept:all cause mortality,age,all cause mortality,ie_0577a1fd812a,E2,637.0
concept:age,concept:all cause mortality,age,all cause mortality,ie_a19890f943c0,E2,637.0
```

使用知识图谱（knowledge graph）建模时，若以关系为分析单位，应保留平行边。若在概念对层面开展链接预测（link prediction），应先按有向概念对分组，再划分训练集和测试集，避免同一关系的不同记录分散在两者中。可用 `relation_evidence` 和 `evidence` 找出共享 PMID 或主张的记录，并考虑按研究分组或按发表时间划分数据。若测试涉及训练时未见过的概念，应将同一规范概念的所有成员划入同一数据集。节点度数、覆盖范围及其他特征均应仅从训练图计算。检查正例边中是否有提取错误。除非有经过人工核定的负例，否则将缺失的边视为未标记。
