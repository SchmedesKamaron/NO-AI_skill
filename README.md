# NO-AI_skill

一个可安装的 Agent Skill，用于诊断和编辑中文、英文文本中的模板腔、空泛铺垫、机械排比、翻译腔与装饰性排版，同时保护事实、数字、条件、归因、作者声音和代码。

它不判断文本作者身份，不输出“AI 含量”，不保证通过任何 AI 检测器。目标是让文字清楚、自然、可负责，而不是洗成另一种统一腔调。

## 安装

```bash
npx skills add SchmedesKamaron/NO-AI_skill --skill no-ai-skill
```

也可以把 `no-ai-skill/` 目录复制到支持 Agent Skills 的工具所使用的技能目录。

## 使用

安装后，可以提出以下请求：

- “用 no-ai-skill 检查这段文字哪里有模板腔，只标问题，不改写。”
- “用 dbs 的 22 个特征检查这篇稿子，先给检测报告。”
- “报告里第 2 处我想改，先问我意图。”
- “把这篇 README 改得自然一点，保留命令、版本和限制。”
- “按 no-ai-skill 列修订清单，猜测项单独放。”
- “把这些要点写成更新说明，缺数据的地方标待补。”
- “只审阅这个文件，不要修改。”

## 工作模式

| 模式 | 用途 |
|---|---|
| 深度诊断 | 按 dbs 22 特征逐处引用原文，标注特征编号和严重度；默认只诊断 |
| 意图引导改写 | 每次只问一个开放问题，确认作者意图后再给修改方向和具体改法 |
| 改写 | 在原文上做最小有效修改，默认直接交付正文 |
| 修订清单 | 输出可逐条取舍的清单，支持撤销和只保留稳妥项 |
| 起草 | 只按材料成稿，缺必填事实时标待补 |
| 文件审稿 | 默认只读；用户明确要求时才写回并回读 |

## 确定性检查脚本

```bash
python no-ai-skill/scripts/audit_text.py article.md
python no-ai-skill/scripts/audit_text.py article.md --format json
```

脚本跳过代码块、行内代码和 URL，只报告可见的编辑线索，不修改文件。所有提示都需要人工复核，单个命中不构成修改理由。22 特征诊断仍由 Agent 结合上下文完成。

## 开发与验证

```bash
python -m unittest discover -s no-ai-skill/tests -v
python no-ai-skill/scripts/audit_text.py README.md
```

## 结构

```text
no-ai-skill/
├── SKILL.md
├── references/
│   ├── patterns.md
│   ├── diagnosis.md
│   ├── dbs-features.md
│   ├── revision.md
│   └── examples.md
├── scripts/
│   └── audit_text.py
└── tests/
    └── test_audit_text.py
```

## 来源与许可

本 Skill 综合以下项目：

- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)，MIT
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)，MIT
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua)，MIT
- [dontbesilent2025/dbskill](https://github.com/dontbesilent2025/dbskill)，dbs-ai-check 内容

仓库所有者已取得 dontbesilent 的书面许可，允许将 dbs-ai-check 内容公开发布和再分发。`references/dbs-features.md` 保留 dontbesilent 署名、固定提交和 22 特征说明。再分发本 Skill 时应同时保留 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

固定提交、版权与许可详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
