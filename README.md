# NO-AI_skill

[中文](README.md) | [English](README.en.md) | [Français](README.fr.md)

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Compatible-2563eb)](no-ai-skill/SKILL.md)

[![版本](https://img.shields.io/badge/Version-1.1.1-2563eb)](changelog/v1.1.1.md)

[![文档语言](https://img.shields.io/badge/Docs-中文%20%7C%20English%20%7C%20Français-64748b)](README.md)

[![测试](https://img.shields.io/badge/Tests-9%20passing-16a34a)](no-ai-skill/tests)

[![许可](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

> 中文版为基准文本；如译文与中文版存在差异，以中文版为准。

把 AI 初稿改成清楚、自然、可负责的文字，同时不丢事实、条件和作者声音。

`no-ai-skill` 是一个可安装的 Agent Skill，面向中文和英文写作。它把三类能力放在同一套流程里：

- 写作约束：减少空泛铺垫、假对比、机械排比、翻译腔和装饰性排版。
- 深度诊断：使用 dbs-ai-check 的 22 个特征定位具体问题，并说明为什么值得改。
- 安全编辑：保护数字、版本、命令、代码、引文、归因、确定程度和编辑范围。

它不判断文本作者身份，不输出“AI 含量”，也不保证通过任何 AI 检测器。目标是让表达更准确、更易读，同时保留作者自己的声音。

## 快速安装

```bash
npx skills add SchmedesKamaron/NO-AI_skill --skill no-ai-skill
```

也可以将 `no-ai-skill/` 目录复制到支持 Agent Skills 的工具所使用的技能目录。

安装后直接提出请求即可，无需额外配置。

## 适合哪些场景

| 场景 | 典型用途 |
|---|---|
| 文章与公众号 | 清理模板开头、空泛升华、假对比和套路收尾 |
| 技术文档与 README | 保留命令、参数、版本和限制，删掉工程师腔与伪清单 |
| 周报与项目更新 | 分清进展、计划和结果，不补写未提供的负责人或数据 |
| Issue 与聊天回复 | 去掉客套和重复，同时保留真实条件与应承 |
| 访谈与新闻稿 | 保护说话人、引语、信源和报道归属 |
| 英文文本 | 删除空话、宣传腔、机械转折和过度铺陈 |

## 六种工作模式

| 模式 | 何时使用 | 会交付什么 |
|---|---|---|
| 深度诊断 | “检查 AI 味 / AI 痕迹” | 按 22 个特征逐处引用原文，标注特征编号、严重度和修改方向；默认只诊断 |
| 意图引导改写 | 已拿到报告，说“我想改” | 每次只问一个开放问题，确认表达意图后再继续 |
| 直接改写 | “去 AI 味”“说人话”“改自然点” | 在原文上做最小有效修改，默认直接交付正文 |
| 修订清单 | “逐条列出改动” | 输出可逐条取舍的清单，猜测项单独分组 |
| 按材料起草 | “把这些要点写成……” | 只用给定材料成稿，缺必填事实时标 `[待补：具体项]` |
| 文件审稿 | “只检查这个文件，不要改” | 报告位置、问题和建议，不修改文件 |

请求不明确时，默认采用保守改写；只有意图会实质影响改法且无法从上下文确定时，才追问。

## 使用示例

### 1. 只诊断，不改写

```text
用 dbs 的 22 个特征检查这篇稿子，先给检测报告，不要修改。
```

输出会按文本顺序指出具体片段、特征编号和严重度。没有明显问题时会直接说明，不为了凑数量硬找。

### 2. 确认意图后再改

```text
报告里第 2 处我想改，先问我为什么这么写。
```

Skill 每次只问一个问题，等待回答后再给修改方向。用户明确说“帮我改”后，才给出具体改法。

### 3. 直接清理套话

```text
把这段文字改得自然一点，保留数字、条件和结论，不要扩写。
```

### 4. 输出可撤销的修订清单

```text
列修订清单，猜测项单独放。代码、链接和引文不要动。
```

### 5. 按要点起草

```text
把这三条更新记录写成一段发布说明，缺数据的地方标待补。
```

## 核心原则

### 先保信息，再谈风格

按以下优先级处理冲突：

1. **事实与语义**：不新增或丢失事实、数字、引文、来源、责任、条件、否定、范围、时间和完成状态。
2. **用户授权与范围**：只审稿时不改文件；只改指定区域时不动其他部分。
3. **作者声音与文体**：保留态度、幽默、犹豫、反讽和必要文体。
4. **表达经济性**：只处理确实妨碍理解的空话、重复、歧义、模板结构或装饰性排版。

### 模式不是黑名单

单个词、标点、三项列表、四字词、短句或破折号都不是修改理由。每个命中都要回到上下文判断：它是否空泛、重复、歧义、机械或与文体不符？

### 不编造“真实感”

不添加原文没有的经历、情绪、人物、数据、机制或结论。材料不足时保持概括或标待补，不用虚构细节让文字显得更像人写的。

## 受保护内容

除非用户明确要求修改，否则保持以下内容原样：

- 代码块、行内代码、命令、路径、URL、链接目标、显式 ID 和 YAML front matter。
- 数字、单位、版本、参数、指标口径、日期和完成状态。
- 引文、文献、规范、界面文字、被讨论的措辞，以及作者定义的概念、角色和方法名。
- 真实适用条件、警告、责任、承诺、否定及其范围。
- 用户指定区域外的所有文字，包括标题层级、锚点和列表顺序。

## 确定性检查脚本

```bash
python no-ai-skill/scripts/audit_text.py article.md
python no-ai-skill/scripts/audit_text.py article.md --format json
```

脚本会跳过代码块、行内代码和 URL，报告可见的编辑线索，但不会修改文件，也不会判断作者身份。

脚本检查是辅助手段。22 特征诊断、语义保护和作者声音判断仍由 Agent 结合上下文完成；所有脚本提示都需要人工复核。

三语 README（中文、英文、法文）内容平行，另有一份结构骨架校验脚本，确保三者标题层级、表格与代码块不会因漏同步而漂移：

```bash
python no-ai-skill/scripts/check_readmes.py
```

## 项目结构

```text
no-ai-skill/
├── SKILL.md                    # 核心规则、模式与交付流程
├── references/
│   ├── patterns.md             # 15 组表达模式与保留边界
│   ├── diagnosis.md            # 通用诊断方法
│   ├── dbs-features.md         # dbs 22 特征与意图引导
│   ├── revision.md             # 修订清单与文件安全
│   └── examples.md             # 改写对照
├── scripts/
│   ├── audit_text.py           # 确定性文本审计
│   └── check_readmes.py        # 三语 README 骨架校验
└── tests/
    ├── test_audit_text.py
    └── test_check_readmes.py
```

## 开发与验证

```bash
python -m unittest discover -s no-ai-skill/tests -v
python no-ai-skill/scripts/audit_text.py README.md
python no-ai-skill/scripts/audit_text.py README.en.md
python no-ai-skill/scripts/audit_text.py README.fr.md
```

版本变更见 [更新日志](changelog/README.md)。

## 常见问题

### 它会判断一篇文章是不是 AI 写的吗？

不会。它只定位具体表达问题，不推断作者身份，也不输出“AI 含量”。

### 用了就能通过 AI 检测器吗？

不能保证。不同检测器的准确性和标准差异很大，本 Skill 也不以绕过检测为目标。

### 22 个特征需要全部命中吗？

不需要。特征是检查线索，不是评分表。没有明显问题时，正确输出是“未发现明显问题”。

### 会修改代码和技术参数吗？

默认不会。代码、命令、路径、版本、参数、URL 和结构化数据均受保护，只有用户明确要求时才处理对应部分。

### 可以再分发吗？

可以。本项目原创内容与改编内容采用 MITNC-1.0，允许使用、修改、再分发和销售，但排除 Anthropic, PBC 及其条款定义的关联方。再分发时必须保留 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和上游 MIT 声明。dbs-ai-check 内容依据单独书面授权纳入，仍需保留 dontbesilent 署名、来源和授权说明。

## 来源与许可

本仓库原创内容与改编内容采用 [MIT + NO CLAUDE License（MITNC-1.0）](LICENSE)。它允许商业使用，但明确排除 Anthropic, PBC 及其条款定义的关联方；该许可证属于源代码可用许可，并非 OSI 认可的开源许可证。

本 Skill 综合以下项目：

- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)，MIT
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)，MIT
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua)，MIT
- [dontbesilent2025/dbskill](https://github.com/dontbesilent2025/dbskill)，dbs-ai-check 内容

仓库所有者已取得 dontbesilent 的书面许可，允许将 dbs-ai-check 内容公开发布和再分发。`references/dbs-features.md` 保留原始署名、固定提交和 22 特征说明。

固定提交、版权与许可边界详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 和 [LICENSE](LICENSE)。

## 联系

若有疑问，可发邮件至 [zoexiong@fantastic-studio.top](mailto:zoexiong@fantastic-studio.top)。
