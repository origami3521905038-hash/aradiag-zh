<div align="center">
  <img src="assets/brand/hero.svg" alt="AraDiag-Zh：不止于排行榜的阿语学习诊断" width="100%">
</div>

# AraDiag-Zh

**面向中文语境阿语学习问答的大语言模型诊断性开源研究基准。**

[English](README.md) · 简体中文 · [العربية](README.ar.md)

[![Release](https://img.shields.io/badge/release-v0.1.0%20%C2%B7%20Seed--35-0E7C7B)](https://github.com/origami3521905038-hash/aradiag-zh/releases/tag/v0.1.0)
[![Data license](https://img.shields.io/badge/%E6%95%B0%E6%8D%AE%E4%B8%8E%E6%96%87%E6%A1%A3-CC%20BY%204.0-F2B544)](LICENSE)
[![Code license](https://img.shields.io/badge/%E4%BB%A3%E7%A0%81-Apache--2.0-17343D)](LICENSES/Apache-2.0.txt)

> **Seed-35 是第一个冻结发布版本，不是项目的规模上限。** 仓库名不写死题量，为后续纳入题项、裁判可靠性实验、合法语言变体、确定性语言校验与自适应评测保留空间。

## 为什么做这套题

阿拉伯语学习助手可能给出流畅回答，却没有完成指定标音、顺着错误语法前提继续改错，或把合法的语言变体判成错误。单一总分看不出这些差别；多个模型裁判高度一致，也可能共享同一个参考答案盲点。

AraDiag-Zh 将评测同时视为**诊断工具与研究客体**：

- **面向中文母语者的阿语学习语境**：覆盖语法解释、纠错、词汇、标音定读、语域转换、综合任务与指令遵循。
- **不止于排行榜**：题项、回答、逐项规则、观测分、待核状态与争议说明一起发布。
- **也评价评价系统**：公开人工参照、裁判一致性与缺失敏感性，但不把“一致”写成“正确”。

## 首个版本一览

| 资产 | Seed-35 |
|---|---:|
| 冻结诊断题 | **35** |
| 任务类别 | **7** |
| 模型条目 / 家族 / 模型—档位配置 | **9 / 8 / 26** |
| 历史完整回答 | **909** |
| 严格合成的机器派生题分 | **880** |
| 保留待核、不以 0 分填补 | **29** |
| 原始分值结构 | **41 分**（29 道基础题 × 1 分＋6 道附加题 × 2 分） |
| 工作文档语言 | **English · 简体中文 · العربية** |

35 道题面保留原始中文学习语境及必要阿语例句。题面是冻结的测量刺激；英文与阿语材料用于解释、传播和开放治理，不会静默改写测量工具。

## 发布内容

```text
releases/v0.1.0-seed35/
├── data/
│   ├── questions.jsonl                  # 默认去标签题面
│   ├── reference_answers.jsonl          # 冻结参考答案
│   ├── rubrics.jsonl                    # 35 套结构化规则
│   ├── responses.jsonl                  # 909 份回答及 SHA-256
│   ├── scores.jsonl                     # 严格分与 A/B/C/D 敏感性
│   ├── model_configs.json               # 26 个历史配置
│   ├── questions_labeled_legacy.jsonl   # 旧带标签题面
│   ├── prefix_removals.json             # 去标签逐项记录
│   └── summary.json                     # 机器可读总览
├── rubric/source/                       # 冻结规则原文与逐位置清单
├── schemas/                             # 数据模式
├── checksums/SHA256SUMS                 # 文件完整性清单
└── audit/public_release_audit.json      # 公开前扫描结果
```

同一快照作为资产附在 [Release v0.1.0](https://github.com/origami3521905038-hash/aradiag-zh/releases/tag/v0.1.0)。后续版本与它并列保存，已发布标签不覆盖重写。

## 快速开始

```python
import json
from pathlib import Path

root = Path("releases/v0.1.0-seed35/data")

def read_jsonl(name):
    with (root / name).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]

questions = read_jsonl("questions.jsonl")
responses = read_jsonl("responses.jsonl")
scores = read_jsonl("scores.jsonl")

print(questions[0]["title"]["zh-CN"])            # 正偏组合与属格
print(responses[0]["response_id"])               # M01_high__GR-01
print(scores[0]["strict_unified_0_2"])           # 统一 0–2 分
```

连接规则：

- `response_id` 连接回答与得分；
- `item_id` 连接题面、参考答案、规则、回答与得分；
- 计算题项表现前先筛选 `strict_scored == true`；
- `null` 表示**待核**而不是零分；A/B/C/D 情景只用于显式敏感性分析。

本地核验：

```bash
python3 scripts/validate_release.py
python3 scripts/audit_public_release.py
```

## 题集构成

![七类任务、35 道题、41 个原始分值点](assets/charts/category-composition.svg)

| 代码 | 任务类别 | 题量 | 原始分值 |
|---|---|---:|---:|
| GR | 语法解释 | 8 | 8 |
| CO | 纠错与反前提判断 | 9 | 9 |
| LX | 词汇辨析 | 3 | 3 |
| TS | 标音与定读 | 3 | 3 |
| DI | 语域转换 | 2 | 2 |
| XREF | 综合任务与指令遵循 | 4 | 4 |
| EXT | 附加诊断任务 | 6 | 12 |
| **合计** | **7 类** | **35** | **41** |

29 道基础题采用细粒度多评分点；6 道附加题分别涉及谚语及中文套译、大数转写和标音、`إذن` 的作用条件、条件结句前 `فاء` 的必用情形、`اتخذ` 的及物结构，以及长句完整标音。附加题使用任务特定公式与上限，不笼统按“两道论述题”评分。

## 观测到什么

![各题严格合成均分及待核数量](assets/charts/score-profile.svg)

*圆点是可严格合成回答的统一 0–2 分均值，右列保留判断覆盖情况。该图只描述这 35 道冻结题、这批历史模型配置和这套规则，不构成当前模型排行榜。*

部分基础题已出现明显高分聚集；复杂条件规则与精确形式任务的观测表现更低。评价这些差异时，必须同时阅读具体题目、评分规则和已知问题。

## 可靠性的证据边界

| 证据 | 结果 | 不能写成什么 |
|---|---:|---|
| 三裁判在完整评分单位上的完全一致率 | **97.93%**（8,404 / 8,582） | 不是回答正确率，也不是人机一致率 |
| 人工初评与机器分档 | **QWK 0.580**；39/45 同档 | 人工参照规模小且为目的性样本 |
| 同一 45 份经事后人工复核 | **QWK 0.748**；42/45 同档 | 复核者看过分歧，不是新的独立验证集 |
| 严格题分覆盖 | **880 / 909 = 96.81%** | 其余 29 份是待核，不是错误 |
| 四种缺失处理情景 | 全局加权成绩 **84.82%–85.99%** | 不是置信区间，也不是排行榜 |

研究使用前请阅读 [KNOWN_ISSUES.md](KNOWN_ISSUES.md)、[METHODOLOGY.md](docs/METHODOLOGY.md) 与 [LIMITATIONS.md](docs/LIMITATIONS.md)。

## 权利、署名与发布前核验

- **数据与文档：** CC BY 4.0；
- **脚本与工作流：** Apache 2.0；
- **作者：** 宋承豫（[@origami3521905038-hash](https://github.com/origami3521905038-hash)）、徐舒洋（[@dsb-xsy](https://github.com/dsb-xsy)）；
- **原研究单位：** 上海外国语大学；
- **公开版边界：** 不包含 API 密钥、请求台账、裁判身份映射、内部服务器路径、课堂材料或未公开论文全文；
- **独立于构建过程的公开前核验：** 已对拟公开文件检查凭据、私钥、个人联系方式、本机绝对路径、请求编号及其他风险标记；结果见 [公开前审计说明](docs/PUBLIC_RELEASE_AUDIT.md) 和 [机器可读报告](releases/v0.1.0-seed35/audit/public_release_audit.json)。

## 后续路线

| 方向 | 状态 | 范围 |
|---|---|---|
| **Seed-35** | 已作为 `v0.1.0` 发布 | 35 道冻结诊断种子、回答、派生分与溯源 |
| **Judge Reliability** | 探索性后续工作 | 合法变体裁决、参考敏感性干预、裁判共同错误 |
| **Adaptive Diagnostics** | 研究构想，尚未实现 | 规则化变式、饱和分析、符号校验与专家抽检 |
| **Research Extensions** | 另版发布 | 新题、新模型时期、新语言或新规则，不回写 Seed-35 |

详见 [ROADMAP.md](ROADMAP.md)。路线图不承诺未经证实的时间表或扩题数量。

## 贡献者

<table>
<tr>
<td align="center" width="50%">
<a href="https://github.com/origami3521905038-hash"><img src="https://github.com/origami3521905038-hash.png?size=180" width="120" alt="宋承豫"></a><br>
<b>宋承豫 · Chengyu Song</b><br>
<sub>第一作者 · 数据集 · 软件 · 维护</sub>
</td>
<td align="center" width="50%">
<a href="https://github.com/dsb-xsy"><img src="https://github.com/dsb-xsy.png?size=180" width="120" alt="徐舒洋"></a><br>
<b>徐舒洋 · Shuyang Xu</b><br>
<sub>第二作者 · 核心贡献者 · 维护者 · 人工参照评分与规则复核</sub>
</td>
</tr>
</table>

## 引用

```bibtex
@misc{song2026aradiagzh,
  author       = {Song, Chengyu and Xu, Shuyang},
  title        = {AraDiag-Zh: A Diagnostic Benchmark for Evaluating LLMs in Chinese-Context Arabic Learning},
  year         = {2026},
  version      = {v0.1.0},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/origami3521905038-hash/aradiag-zh}},
  note         = {Seed-35 dataset and evaluation release}
}
```

机器可读信息见 [CITATION.cff](CITATION.cff)。当前不宣称已有 DOI；后续归档快照可再申请。

## 参与

可通过 Issues 报告可复现错误、题面措辞、评分规则或溯源问题；通过 Discussions 讨论研究设计。任何影响题面、参考答案或评分规则的修改都必须进入新版本，不能覆盖已发布数据。

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[GOVERNANCE.md](GOVERNANCE.md) 与 [SECURITY.md](SECURITY.md)。行为规范与报告路径见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 许可证

除文件另有说明外，数据与文档采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)，脚本与工作流采用 [Apache 2.0](LICENSES/Apache-2.0.txt)。范围与署名说明见 [NOTICE](NOTICE)。
