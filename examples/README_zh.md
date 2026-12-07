# 可运行示例

[English](README.md)

请在仓库根目录运行以下示例。

```sh
python -m pip install -r examples/requirements.txt
export DOATLAS_NETWORK_DIR="/path/to/literature-network"
```

如需离线运行，请将 `DOATLAS_NETWORK_DIR` 指向存放发布版 Parquet 文件的目录。若未设置该变量，脚本会通过 `huggingface_hub` 从 Hugging Face 获取数据集快照（dataset snapshot），并使用本地缓存。用 `--help` 查看命令行选项。

| 脚本 | 读取内容 |
| --- | --- |
| [quickstart.py](quickstart.py) | 给定有向概念对的图关系。 |
| [evidence_for_pair.py](evidence_for_pair.py) | 概念对汇总信息，可选取带有 PubMed 来源的证据记录作为示例。用 `--linked --rows N` 沿关系链接查找记录，或用 `--numeric-only --rows N` 抽取有报告数值的记录。 |
| [concept_neighbourhood.py](concept_neighbourhood.py) | 指向给定概念和由该概念指向其他概念的关系。用 `--csv` 生成包含关系和节点 ID 的边列表（edge list）。 |
| [candidate_paths.py](candidate_paths.py) | 通过可能的中间概念连接起来的概念对。 |
| [confounder_candidates.py](confounder_candidates.py) | 可能具有共同上游概念的概念对。 |
| [evidence_gaps.py](evidence_gaps.py) | 报告的效应方向冲突、仅有横断面研究（cross-sectional study）证据，或索引未覆盖的概念对。 |

概念对查询脚本默认匹配完整标签，忽略大小写。用 `--ids` 精确匹配节点 ID，或在 `evidence_for_pair.py` 中用 `--regex` 搜索标签。邻域脚本用 `--id` 精确匹配节点 ID。各表中的标签和标点可能不同，连接时应使用有方向的节点键。

已验证的命令见[用户手册](../docs/manual_zh.md)，完整的用法示例见[应用指南](../docs/applications_zh.md)。
