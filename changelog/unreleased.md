# 未发布

本文件用于记录尚未随某个版本发布的改动。按 `changelog/README.md` 的规则，`changelog/` 之外的任何变动都应先在对应分类下登记；正式发布时，将这里的内容移入对应版本文件（`v<主版本>.<次版本>.<修订号>.md`），补齐日期与提交信息，并更新版本索引与 `no-ai-skill/SKILL.md` 的 `metadata.version`。

## 新增

- 增加 `.github/PULL_REQUEST_TEMPLATE.md` 与 `.github/ISSUE_TEMPLATE/`（误报/漏检反馈、功能建议两类）。
- 增加 `.gitattributes`，统一跨平台换行符。
- 增加 `no-ai-skill/scripts/check_readmes.py` 及对应单元测试，校验三语 README 的标题层级、表格与代码块结构一致性。

## 变更

- `.github/workflows/changelog-check.yml` 更名为 `CI`，新增 `test` job 运行单元测试与三语 README 骨架校验，供动态徽章引用。
- `changelog/README.md`、`CONTRIBUTING.md` 与 CI 统一 changelog 必录规则的例外表述。
- 补充 `.gitignore`（Python 虚拟环境、覆盖率、编辑器与系统文件）。
- 三语 README 的「确定性检查脚本」章节补充 `check_readmes.py` 说明，并同步更新项目结构树。

## 修复

- 无。

## 其他

- 无。

## 验证

- 无。

## 相关提交

- 无。
