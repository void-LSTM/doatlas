# DoAtlas 因果网络用户手册

[English](manual.md)

<a id="install-and-download"></a>
## 安装与下载

请在[仓库](https://github.com/void-LSTM/doatlas)根目录安装 pandas、PyArrow 和 Hugging Face 客户端。示例使用 Python 3.11 验证。

```sh
python -m pip install -r examples/requirements.txt
```

如果设置了 `DOATLAS_NETWORK_DIR`，各脚本会从该路径读取数据。请将其指向包含同一发布版本 Parquet 文件的目录。

```sh
export DOATLAS_NETWORK_DIR="/path/to/literature-network"
```

如果未设置该变量，脚本会通过 `huggingface_hub.snapshot_download` 下载并缓存 [Hugging Face 数据集](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network)中的文件。若要先手动下载，再使用缓存路径，请运行以下命令。

```sh
export DOATLAS_NETWORK_DIR="$(hf download DoAtlas/doatlas-literature-network --repo-type dataset --include '*.parquet')"
```

## 数据模型

有向图（directed graph）收录了带有标识的关系。文献索引覆盖更广泛的暴露与结局概念对。每条箭头均有源节点和目标节点，两者的顺序是连接键的一部分。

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

- **图关系的端点。** 将 `relations` 的两个节点键分别与 `nodes.relation_node_id` 连接。要将图节点映射到规范概念（canonical concept），请先按分号拆分 `canonical_nodes.member_ids`，展开为每个成员一行，再进行连接。合并概念时，请检查规范概念所在行的 `status` 和 `kind`。
- **与特定关系相连的证据。** 将 `relations.relation_id` 与 `relation_evidence.relation_id` 连接，再将 `relation_evidence.evidence_id` 与 `evidence.evidence_id` 连接，即可找出与指定关系相连的效应记录（effect records）。
- **某概念对的全部索引证据。** 将 `evidence_pairs` 的两个节点键按顺序分别匹配到 `evidence.internal_source_node_id` 和 `evidence.internal_target_node_id`。连接时应使用这两个规范化键。名称相近的 `evidence.source_node_id` 和 `evidence.target_node_id` 保留的是来源记录中的标识符。
- **证据覆盖范围。** 同一有向概念对可以对应多条图关系。许多已建立索引的概念对没有对应的图关系，其端点也未必出现在 `nodes` 中。若要保留缺少概念对汇总信息的图关系，请以图关系表为左表执行左连接（left join）。概念对的汇总计数可能与根据效应记录重新统计的结果不同。请按纳入标准和质量控制（QC）标准筛选记录，再重新计数。

## 列字典

列类型来自发布文件的 Arrow 模式定义（schema）。示例值分别从各表独立抽取，`null` 表示该示例缺失。省略号表示只展示了部分内容，标为省略的来源标签仍可在数据中查看。

### `relations.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `relation_id` | `string` | 发布版的图关系标识符。 | `ie_0000be51d5ed` |
| `equation_type` | `string` | 结局或模型的大类。 | `E1` |
| `effect_record_count` | `int64` | 与此关系相连的效应记录数。 | `1` |
| `numeric_effect_record_count` | `int64` | 相连记录中有可用数值效应的记录数。 | `0` |
| `null_effect_record_count` | `int64` | 相连记录中标记为缺少可用数值效应的记录数。 | `1` |
| `effect_claim_count` | `int64` | 相连证据汇总中的主张数。 | `1` |
| `conflicted_effect_record_count` | `int64` | 相连记录中在关系汇总里标记为冲突的记录数。 | `0` |
| `conflicted_numeric_effect_record_count` | `int64` | 相连记录中有数值且标记为冲突的记录数。 | `0` |
| `effect_backfill_status` | `string` | 相连记录及唯一数值效应的可用状态。 | `linked_null_only` |
| `source_node_id` | `string` | 图中的暴露节点键。 | `concept:patient sex` |
| `target_node_id` | `string` | 图中的结局节点键。 | `concept:radial access` |
| `source_label` | `string` | 暴露的显示标签。 | `patient sex` |
| `target_label` | `string` | 结局的显示标签。 | `radial access` |
| `source_normalized_label` | `string` | 用于检索的规范化暴露标签。 | `patient sex` |
| `target_normalized_label` | `string` | 用于检索的规范化结局标签。 | `radial access` |
| `effect_source_variant_count` | `int64` | 相连记录涉及的来源版本数。 | `1` |
| `reported_value_count` | `int64` | 相连记录中有报告数值的记录数。 | `0` |
| `analysis_value_count` | `int64` | 相连记录中有标准化分析值的记录数。 | `0` |
| `unique_numeric_evidence_id` | `string` | 唯一数值效应的证据键（如有）。 | `bfev1_ba2e0fbb98f9e2c3fa59f57ef9203965` |
| `unique_numeric_value` | `double` | 该效应在所存数值尺度上的取值。 | `0.086178` |
| `unique_numeric_measure` | `string` | 该效应的度量方式，例如发生率比。 | `incidence_rate_ratio` |
| `unique_numeric_scale` | `string` | 所存数值使用的尺度。 | `log` |
| `unique_reported_value` | `double` | 唯一效应在原报告尺度上的取值。 | `1.09` |
| `unique_reported_ci_lower` | `double` | 原报告尺度上的置信区间（confidence interval, CI）下限。 | `1.02` |
| `unique_reported_ci_upper` | `double` | 原报告尺度上的置信区间上限。 | `1.17` |
| `unique_reported_scale` | `string` | 原报告估计值及区间上下限所用的尺度。 | `identity` |
| `unique_analysis_value` | `double` | 唯一效应在分析尺度上的取值。 | `0.086178` |
| `unique_analysis_ci_lower` | `double` | 分析尺度上的置信区间下限。 | `0.019803` |
| `unique_analysis_ci_upper` | `double` | 分析尺度上的置信区间上限。 | `0.157004` |
| `unique_analysis_scale` | `string` | 分析值及区间上下限所用的尺度。 | `log` |
| `literature_provenance` | `string` | 记录该关系所对应文献记录来源的 JSON 文本，包含 PubMed 引用信息。 | `{"provenance": {"ref": "33689730", …}, …}` |
| `study_context` | `string` | 记录从文献中提取的研究人群、暴露、结局、调整和识别信息的 JSON 文本。 | `{"iota": {"X": "patient sex", …}, …}` |
| `pair_paper_count` | `int64` | 有向证据概念对的已存论文数。 | `1` |
| `pair_claim_count` | `int64` | 该概念对的已存主张数。 | `1` |
| `pair_occurrence_count` | `int64` | 该概念对在索引中记录的证据条目数。 | `1` |
| `pair_numeric_occurrence_count` | `int64` | 索引中该概念对的数值证据条目数。 | `0` |
| `pair_rct_count` | `int64` | 概念对汇总中的随机对照试验（randomized controlled trial, RCT）计数。 | `1` |
| `pair_cohort_count` | `int64` | 概念对汇总中的队列研究（cohort study）计数。 | `0` |
| `pair_mr_count` | `int64` | 概念对汇总中的孟德尔随机化（Mendelian randomization, MR）计数。 | `0` |
| `pair_cross_sectional_count` | `int64` | 概念对汇总中的横断面研究（cross-sectional study）计数。 | `0` |
| `pair_increase_count` | `int64` | 概念对汇总中效应方向为升高的记录数。 | `0` |
| `pair_decrease_count` | `int64` | 概念对汇总中效应方向为降低的记录数。 | `0` |
| `pair_no_change_count` | `int64` | 概念对汇总中效应方向为无变化的记录数。 | `0` |
| `pair_direction_conflict` | `bool` | 该概念对的已存方向冲突标记。 | `false` |
| `pair_minimum_reported_n` | `int64` | 概念对汇总中报告的最小样本量 n。 | `629` |
| `pair_maximum_reported_n` | `int64` | 概念对汇总中报告的最大样本量 n。 | `629` |

### `nodes.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `relation_node_id` | `string` | 发布版的图关系端点节点键。 | `concept:10 year mortality` |
| `label` | `string` | 图节点的显示标签。 | `10 year mortality` |
| `normalized_label` | `string` | 用于检索的规范化标签。 | `10 year mortality` |
| `canonical_exact_id_match` | `bool` | 映射到规范概念时记录的标识符精确匹配标记。请使用成员列进行连接。 | `true` |
| `out_degree` | `int64` | 由该节点指向其他节点的图关系数。 | `0` |
| `in_degree` | `int64` | 由其他节点指向该节点的图关系数。 | `3` |
| `total_degree` | `int64` | 记录的节点总度数，即与该节点相接的关系总数。 | `3` |

### `canonical_nodes.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `canonical_id` | `string` | 发布版的规范概念标识符。 | `canon:0000bf4f13ba` |
| `canonical_label` | `string` | 规范概念的显示标签。 | `length of stay` |
| `normalized_label` | `string` | 规范概念的规范化标签。 | `length of stay` |
| `normalized_label_group_id` | `string` | 规范化标签分组的标识符。 | `label_group:86818721a2403b2eab7962f8` |
| `normalized_label_duplicate_count` | `int64` | 规范化标签重复组的已存计数。 | `65` |
| `kind` | `string` | 概念的大类。 | `phenotype` |
| `layer` | `string` | 规范概念所在行记录的图类别。 | Provenance label omitted |
| `n_members` | `int64` | 已存成员标识符的数量。 | `2` |
| `status` | `string` | 规范概念的已记录映射状态。 | `dropped` |
| `member_ids` | `string` | 由分号分隔的发布版成员节点 ID 字符串。请先拆分再连接。 | `concept:post operative length of stay;concept:postoperative length of stay` |

### `relation_evidence.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `relation_id` | `string` | 有向图关系的键。 | `ie_0000be51d5ed` |
| `evidence_id` | `string` | 与该关系相连的文献效应记录的键。 | `bfev1_c680ae4aa405d1ed20727b1174f0cdd1` |

### `evidence_pairs.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `source_node_id` | `string` | 概念对索引中规范化的暴露节点键。 | `concept:limbus morphology` |
| `target_node_id` | `string` | 概念对索引中规范化的结局节点键。 | `concept:time to concentricity transformation` |
| `source_label` | `string` | 暴露的显示标签。 | `limbus morphology` |
| `target_label` | `string` | 结局的显示标签。 | `time to concentricity transformation` |
| `occurrence_count` | `int64` | 该概念对在索引中记录的证据条目数。 | `1` |
| `numeric_occurrence_count` | `int64` | 有可用数值效应的证据条目数。 | `1` |
| `null_effect_occurrence_count` | `int64` | 缺少可用数值效应的证据条目数。 | `0` |
| `claim_count` | `int64` | 该概念对的已存主张数。 | `1` |
| `paper_count` | `int64` | 该概念对的已存论文数。 | `1` |
| `source_edge_count` | `int64` | 概念对汇总涵盖的来源主张或边的已存计数。 | `1` |
| `study_design_count` | `int64` | 已存的不同研究设计（study design）类别数。 | `1` |
| `measure_count` | `int64` | 已存的不同效应度量类别数。 | `1` |
| `scale_count` | `int64` | 已存的不同效应尺度数。 | `1` |
| `increase_count` | `int64` | 效应方向为升高的已存记录数。 | `1` |
| `decrease_count` | `int64` | 效应方向为降低的已存记录数。 | `0` |
| `no_change_count` | `int64` | 效应方向为无变化的已存记录数。 | `0` |
| `rct_count` | `int64` | 概念对汇总中的随机对照试验计数。 | `0` |
| `cohort_count` | `int64` | 概念对汇总中的队列研究计数。 | `1` |
| `mr_count` | `int64` | 概念对汇总中的孟德尔随机化计数。 | `0` |
| `cross_sectional_count` | `int64` | 概念对汇总中的横断面研究计数。 | `0` |
| `minimum_reported_n` | `int64` | 概念对汇总中报告的最小样本量 n。 | `35` |
| `maximum_reported_n` | `int64` | 概念对汇总中报告的最大样本量 n。 | `35` |
| `direction_conflict` | `bool` | 概念对汇总中的已存方向冲突标记。 | `false` |
| `example_evidence_id` | `string` | 效应记录的示例键。 | `bfev1_42c886cd226ebefa415e524d536eef8b` |
| `example_claim_id` | `string` | 主张的示例键。 | `bfclm1_eb5af0ead21337e86ea79e6a0ee6ef39` |
| `example_paper_id` | `string` | 论文的示例标识符。 | `32349601` |

### `evidence.parquet`

| 列名 | Arrow 类型 | 含义 | 发布版示例值 |
| --- | --- | --- | --- |
| `schema_version` | `string` | 单条效应记录所记载的版本。 | `1.1.0` |
| `evidence_id` | `string` | 发布版的效应记录键。 | `bfev1_748c542367005ddf8b4fb49a54a26136` |
| `claim_id` | `string` | 将同一主张的记录归为一组的键。 | `bfclm1_8f77e911b255aaa11138fab8529de538` |
| `semantic_fingerprint` | `string` | 记录中语义字段的哈希值。 | `sha256:d61e58ab7ef3ad604e6f388e35fab27267af706b079b2f6924ac3d2c889d125f` |
| `numeric_fingerprint` | `string` | 数值表示的哈希值（如有）。 | `sha256:bee5a0b41aa6018a157cef6d50796eaff3ab954d373423883c5cb6ba79489e1b` |
| `source_variant` | `string` | 该记录上游版本的来源类别。 | Provenance label omitted |
| `paper_id` | `string` | 记录中的论文标识符。 | `10638900` |
| `pmid` | `string` | 用于核查来源的 PubMed 标识符。 | `10638900` |
| `source_edge_id` | `string` | 上游主张的来源标识符。 | Provenance label omitted |
| `analysis_id` | `string` | 来源论文记录中某项分析的来源标签。 | Provenance label omitted |
| `intervention_class` | `string` | 干预类别（如有）。 | `drug` |
| `layer` | `string` | 效应记录所载的图类别。 | `intervention` |
| `source_label` | `string` | 提取的暴露标签。 | `epidural bupivacaine blockade` |
| `target_label` | `string` | 提取的结局标签。 | `whole-body protein breakdown` |
| `source_node_id` | `string` | 来源记录所载的暴露标识符。 | `intervention_drug_a48264a06bee45753fa83b2e` |
| `target_node_id` | `string` | 来源记录所载的结局标识符。 | `rawconcept_b092e4f52d82a492be029ba6` |
| `internal_source_node_id` | `string` | 用于连接有向概念对索引的规范化暴露键。 | `concept:epidural bupivacaine blockade` |
| `internal_target_node_id` | `string` | 用于连接有向概念对索引的规范化结局键。 | `concept:whole body protein breakdown` |
| `equation_type` | `string` | 结局或模型的大类。 | `E1` |
| `equation_subtype` | `string` | 更具体的模型类别。 | `E1-continuous` |
| `study_design` | `string` | 提取的研究设计。 | `RCT` |
| `evidence_grade` | `string` | 记录的证据等级。采用该等级前，请查阅研究本身。 | `A` |
| `identification_strategy` | `string` | 从文献提取的、用于识别或估计该关系的策略。 | `conditional_ignorability` |
| `identification_status` | `string` | 记录的识别状态。 | `identified` |
| `population` | `string` | 提取的研究人群描述。 | `healthy volunteers after a 12-h overnight fast without surgery` |
| `contrast` | `string` | 所比较的处理方式、暴露水平或暴露变化量。 | `epidural blockade with bupivacaine vs no epidural blockade in the fasted state` |
| `contrast_type` | `string` | 暴露对比的类别。 | `level_contrast` |
| `subgroup` | `string` | 估计值对应的研究亚组。 | `null` |
| `time_horizon` | `string` | 报告的随访时长或结局评估时间范围。 | `P1W` |
| `exposure_unit` | `string` | 报告的暴露单位。 | `null` |
| `outcome_unit` | `string` | 报告的结局单位。 | `umol/kg/min` |
| `outcome_definition` | `string` | 文献中对所测结局的定义。 | `rate of appearance of leucine used as whole-body protein breakdown` |
| `model` | `string` | 报告的统计模型或检验。 | `two-factorial ANOVA` |
| `link_function` | `string` | 拟合模型所用的连接函数（link function），如有记录。 | `identity` |
| `model_formula` | `string` | 模型方程的提取文本或结构化描述。 | `E[whole-body protein breakdown \| epidural bupivacaine blockade] = beta_0 + beta_1 * epidural bupivacaine blockade` |
| `measure` | `string` | 规范化的效应度量。 | `beta` |
| `measure_raw` | `string` | 来源提取记录中的效应度量。 | `BETA` |
| `measure_family` | `string` | 效应度量的大类，例如差值或比值。 | `difference` |
| `reported_scale` | `string` | 效应值在原报告中使用的尺度。 | `identity` |
| `reported_value` | `double` | 原报告尺度上的数值效应估计值。 | `-18.0` |
| `reported_ci_lower` | `double` | 原报告尺度上的置信区间下限。 | `0.82` |
| `reported_ci_upper` | `double` | 原报告尺度上的置信区间上限。 | `1.26` |
| `reported_value_raw` | `string` | 来源估计值的字符串表示。 | `-18` |
| `reported_ci_raw` | `string` | 来源区间的字符串表示。 | `[null,null]` |
| `analysis_scale` | `string` | 标准化数值表示所用的尺度。 | `identity` |
| `analysis_value` | `double` | 分析尺度上的数值效应估计值。 | `-18.0` |
| `analysis_ci_lower` | `double` | 分析尺度上的置信区间下限。 | `-0.198451` |
| `analysis_ci_upper` | `double` | 分析尺度上的置信区间上限。 | `0.231112` |
| `analysis_transform` | `string` | 从原报告尺度到分析尺度的变换（如有记录）。 | `identity` |
| `ci_level` | `double` | 用比例表示的置信水平。 | `0.95` |
| `p_value` | `double` | 解析得到的 p 值或其界限。请结合运算符解读。 | `0.001` |
| `p_value_operator` | `string` | 与记录的 p 值一起使用的运算符。 | `<` |
| `p_value_raw` | `string` | 来源中显著性检验结果的表示形式。 | `not significant` |
| `n` | `int64` | 从报告中解析得到的分析样本量 n（如可解析）。 | `50` |
| `n_raw` | `string` | 来源中样本量的表示形式。 | `50` |
| `direction` | `string` | 记录的效应方向类别（如有）。 | `decrease` |
| `adjustment_set` | `list<element: string>` | 提取的协变量或调整项列表。 | `[]` |
| `numeric_status` | `string` | 数值表示的状态。 | `null_effect` |
| `source_qc_verdict` | `string` | 来源记录所载的质量判定。 | `not_assessed` |
| `qc_status` | `string` | 发布版的质量控制判定。 | `warn` |
| `qc_flags` | `list<element: string>` | 记录的质量或解读问题列表。 | `['missing_numeric_effect', 'p_value_unparsed', 'source_qc_not_assessed', 'target_node_unresolved']` |

### 方程类别的含义

`E1` 对应单个时间点的结局，`E2` 对应事件或状态，`E3` 对应轨迹或重复测量。在效应记录表中，`equation_subtype` 给出更具体的模型类别。比较估计值之前，请先核对实际采用的度量、尺度、时间点和暴露对比。[数据集文档](https://huggingface.co/datasets/DoAtlas/doatlas-literature-network)

## 表连接与查询示例

请在仓库根目录运行下列命令。输出来自发布版数据，省略号表示有行未展示。

### 查找图关系及其相连的记录

用 [quickstart.py](../examples/quickstart.py) 在 `relations` 中定位有向概念对，再用 [evidence_for_pair.py](../examples/evidence_for_pair.py) 沿链接表查询相连的证据。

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

### 检索范围更广的文献索引

用 [evidence_for_pair.py](../examples/evidence_for_pair.py) 读取概念对汇总信息，并通过两个规范化键从 `evidence` 中抽取示例记录。跨表查询时，优先使用节点 ID，以便精确匹配和复现结果。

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

### 浏览概念邻域

用 [concept_neighbourhood.py](../examples/concept_neighbourhood.py) 筛选任一端点为指定概念的关系。终端预览按有向概念对对记录分组。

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

### 通过共同概念连接关系

用 [candidate_paths.py](../examples/candidate_paths.py) 将第一段关系的目标键与第二段关系的源键匹配。用 [confounder_candidates.py](../examples/confounder_candidates.py) 将两条文献主张按其源键匹配。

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

### 标记研究设计覆盖范围有限的概念对

用 [evidence_gaps.py](../examples/evidence_gaps.py) 读取概念对的方向标记及各类研究设计的计数。若索引只报告一种研究设计，且横断面研究计数大于零，则标记为仅有横断面证据。请核查原始记录，尤其是研究设计缺失或不明确时。

```sh
python examples/evidence_gaps.py age 'diastolic blood pressure response'
```

```text
Literature pairs: 1
source_label                      target_label  paper_count  study_design_count  cross_sectional_count  increase_count  decrease_count  no_change_count  direction_conflict  cross_sectional_only
         age diastolic blood pressure response            1                   1                      1               0               0                0               False                  True
```

## 使用注意事项

- **文献提取。** 语言模型可能误读标签、暴露对比、效应、区间及方向。请通过 `pmid` 查阅原始论文，尤其是在引用数值之前。
- **质量控制。** 发布版保留 `qc_status` 的 `pass`、`warn` 和 `fail` 三种取值。查看 `qc_flags` 了解判定原因，例如无法解析端点或缺少数值效应。`pass` 表示记录通过了已有的检查，仍需另行审查原研究的设计与分析。
- **缺失效应。** `numeric_status = null_effect` 表示发布版中该记录缺少可用的数值效应。汇总或训练模型时应保留为缺失值。若要判断原研究是否报告无关联，需查阅论文中的证据。
- **因果解读。** 箭头表示从文献提取的主张。请根据研究设计、测量时间顺序、调整集（adjustment set）、暴露对比和识别假设评估因果识别。横断面设计能够提供的时间顺序信息有限。设计和分析合理的随机试验可为随机分配所对应的对比提供证据。孟德尔随机化有赖于工具变量的有效性，所得估计目标（estimand）可能不同。
- **独立性。** 同一篇论文可能报告来自同一队列的多个模型、亚组或估计值。有些论文也会重复纳入同一批参与者。请先检查证据来源及队列间的参与者重叠，再统计独立研究的数量。

## 常见问题

**为什么找不到某个概念对？** 请检查方向、拼写和概念的细化程度。可先用 `--regex` 检索候选标签，确定标识符后再用 `--ids` 查询。没有匹配项反映的是本发布版在当前查询条件下的覆盖情况。

**为什么 `pair_paper_count` 会重复？** 该字段按有向概念对汇总。如果在概念对层面分析，请每个概念对键只保留一行，或直接使用 `evidence_pairs`。

**能否合并各段关系的估计值来计算中介效应？** 应使用适合该问题的数据估计中介效应（mediation effect），并确保测量指标相容、时间顺序合理、识别假设有依据。发布版中的路径可用于筛选候选中介。

**在哪里可以找到队列结果？** 请参阅[每日发现](../discoveries/README_zh.md)、[按医学轴查看结果](results_zh.md)和[数据缺口与后续研究](next-studies_zh.md)，或下载 [HPP 发现结果数据集](https://huggingface.co/datasets/DoAtlas/doatlas-hpp-discoveries)。

## 版本管理与引用

本手册适用于 v1。为便于复现分析，请保留所用版本的原始文件，并记录 Hugging Face 数据集的修订版本。请用发布文件的校验和清单核对文件，并在连接各表时保持文件版本一致。

请引用技术报告和所用数据集。使用文献中的估计值时，请按 PMID 引用原始论文。[引用元数据](../CITATION.cff)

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
