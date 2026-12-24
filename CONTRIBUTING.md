# 贡献指南

本文件说明如何为 `NO-AI_skill` 提交修改。中文文档为基准文本，译文与中文不一致时以中文为准。

## 可以贡献什么

- **规则与参考文档**：`no-ai-skill/SKILL.md` 与 `no-ai-skill/references/` 下的表达模式、诊断方法、误报边界、修订清单和改写对照。
- **脚本与测试**：`no-ai-skill/scripts/audit_text.py` 及 `no-ai-skill/tests/test_audit_text.py`。
- **文档**：`README.md`、`README.en.md`、`README.fr.md`、`changelog/` 与示例。
- **问题反馈**：误报、漏检、事实或许可描述错误，附具体原文与位置。

## 提交前先确认

1. 本 Skill 不判断文本作者身份，不输出“AI 含量”，也不承诺绕过或通过任何 AI 检测器。以这类目标为前提的提议不在范围内。
2. 规则冲突按 `SKILL.md` 的优先级处理：事实与语义 > 用户授权与范围 > 作者声音与文体 > 表达经济性。
3. 受保护内容保持原样，除非明确要求修改：代码、命令、路径、URL、ID、YAML front matter、数字、单位、版本、参数、日期、引文、归因、条件、否定与范围，以及指定区域外的文字。
4. 不添加原文没有的经历、情绪、人物、数据、机制或结论。材料不足时保持概括或标 `[待补：具体项]`，不用虚构细节让文字显得更像人写的。
5. 单个词、标点、三项列表、四字词、短句或破折号都不是修改理由；每个命中都要回到上下文判断是否真的空泛、重复、歧义、机械或与文体不符。

## 本地流程

```bash
git clone https://github.com/SchmedesKamaron/NO-AI_skill.git
cd NO-AI_skill
python -m unittest discover -s no-ai-skill/tests -v
```

- 一次提交只做一件事，提交信息用一句话说明改了什么和为什么。
- 改动 `no-ai-skill/SKILL.md` 中的 `metadata.version` 时，同步更新 `changelog/README.md` 的版本索引，并新增或补充对应的 `changelog/v<主版本>.<次版本>.<修订号>.md`。未发布改动先放入对应版本的“未发布”部分，发布后再补齐日期和提交信息。
- 新增或修改诊断规则、改写边界时，在 `no-ai-skill/references/examples.md` 补充可核对的前后对照。

## 变更记录必须同步

仓库内 `changelog/` 之外的任何变动都要同步更新 `changelog/`，包括合并分支、文档修订、脚本与测试、许可与署名、配置与 CI 工作流、回滚和重命名。唯一的例外是 `changelog/` 自身的编排调整，此时无需再为其新增记录。

- 按 `changelog/README.md` 的规则归类到「新增 / 变更 / 修复 / 其他 / 验证」，写明具体变化，不用“合并分支”或“常规更新”代替。
- 合并分支时汇总该分支引入的全部变化，注明来源分支或 PR 编号；回滚写明被撤销的内容与原因。
- 未发布改动写入当前版本的“未发布”部分；正式发布时补齐日期、提交信息，并同步更新版本索引与 `no-ai-skill/SKILL.md` 的 `metadata.version`。
- 提交前用 `git status` 自查；`.github/workflows/changelog-check.yml` 会对 Pull Request 和推送到 `main` 的改动做强制检查。

## 验证

```bash
python -m unittest discover -s no-ai-skill/tests -v
python no-ai-skill/scripts/audit_text.py README.md
python no-ai-skill/scripts/audit_text.py README.en.md
python no-ai-skill/scripts/audit_text.py README.fr.md
python no-ai-skill/scripts/check_readmes.py
python no-ai-skill/scripts/audit_text.py <改动过的文档>
```

`audit_text.py` 会跳过代码块、行内代码和 URL，只报告可见的编辑线索；它不修改文件，也不判断作者身份。脚本提示需要人工复核，22 特征诊断、语义保护和作者声音判断仍由 Agent 结合上下文完成。修改脚本或规则时补充对应单元测试。

## 许可与署名

- 本仓库原创与改编内容采用 MIT + NO CLAUDE License（MITNC-1.0，SPDX `LicenseRef-MITNC-1.0`），允许使用、修改、再分发和销售，但排除 Anthropic, PBC 及其条款定义的关联方。它属于源代码可用许可，不是 OSI 认可的开源许可证。
- 三个上游项目保留原始 MIT 许可，固定提交与用途见 `THIRD_PARTY_NOTICES.md`；MITNC-1.0 不移除上游 MIT 权限或声明。
- `no-ai-skill/references/dbs-features.md` 中的 dbs-ai-check 内容依据 dontbesilent 的单独书面授权纳入，保留 dontbesilent 署名、来源与授权说明；MITNC-1.0 和上游 MIT 条款均不对该部分重新许可。
- 再分发时必须保留 `LICENSE`、`THIRD_PARTY_NOTICES.md` 和上游 MIT 声明。

## 提交 Pull Request

- 说明改动动机、涉及文件和验证结果。
- 修改诊断或改写规则时，附一处具体原文与前后对照，不用笼统的“更自然”作为理由。
- 涉及许可或第三方来源的改动，同步更新 `THIRD_PARTY_NOTICES.md` 和 `LICENSE` 附录。
