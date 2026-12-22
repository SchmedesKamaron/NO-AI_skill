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
- “把这篇 README 改得自然一点，保留命令、版本和限制。”
- “按 no-ai-skill 列修订清单，猜测项单独放。”
- “把这些要点写成更新说明，缺数据的地方标待补。”
- “只审阅这个文件，不要修改。”

## 工作模式

| 模式 | 用途 |
|---|---|
| 诊断 | 逐处引用原文，说明问题、影响、严重度和修改方向 |
| 改写 | 在原文上做最小有效修改，默认直接交付正文 |
| 修订清单 | 输出可逐条取舍的清单，支持撤销和只保留稳妥项 |
| 起草 | 只按材料成稿，缺必填事实时标待补 |
| 文件审稿 | 默认只读；用户明确要求时才写回并回读 |

## 确定性检查脚本

```bash
python no-ai-skill/scripts/audit_text.py article.md
python no-ai-skill/scripts/audit_text.py article.md --format json
```

脚本跳过代码块、行内代码和 URL，只报告可见的编辑线索，不修改文件。所有提示都需要人工复核，单个命中不构成修改理由。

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
│   ├── revision.md
│   └── examples.md
├── scripts/
│   └── audit_text.py
└── tests/
    └── test_audit_text.py
```

## 来源与许可

本 Skill 是对三个 MIT 项目的原创综合与重写：

- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop)
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh)
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua)

[dontbesilent2025/dbskill](https://github.com/dontbesilent2025/dbskill) 仅作为“先诊断、再确认意图、后改写”的方法论参考。其当前许可证禁止再分发、打包进其他 Skill 合集和公开发布修改版，因此其规则文本、特征编号、报告模板和追问话术未纳入本仓库。

固定提交、版权与许可详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
