#!/usr/bin/env python3
"""校验三语 README 的结构骨架一致性。

三份 README（README.md / README.en.md / README.fr.md）内容平行，
但标题、表格、代码块分别用不同语言书写。本脚本不比较具体文字，
只比较它们的**结构骨架**，确保三者不会因漏同步而漂移：

- 标题层级序列（`#` / `##` / `###` 的数量、层级与顺序）必须一致。
- 每个二级标题（`##`）下的表格行数必须一致。
- 围栏代码块（```）的数量必须一致。

用法：
    python no-ai-skill/scripts/check_readmes.py
    python no-ai-skill/scripts/check_readmes.py --root <仓库根目录>

退出码：0 表示骨架一致；1 表示存在不一致。
"""

import argparse
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+")
TABLE_ROW_RE = re.compile(r"^\|")
FENCE_RE = re.compile(r"^```")


def headings(lines):
    """返回 (层级, 行号) 列表，忽略标题文字。"""
    result = []
    for i, line in enumerate(lines, 1):
        m = HEADING_RE.match(line)
        if m:
            result.append((len(m.group(1)), i))
    return result


def heading_levels(lines):
    """返回标题层级序列（仅层级，用于跨语言比较）。"""
    return [level for level, _ in headings(lines)]


def table_rows(lines):
    """返回每个二级标题段内的表格行数列表。

    统计每个 `##` 标题段内所有以 `|` 起始的行（含表头、分隔行与数据行），
    因为三份 README 的表格结构应完全一致，连表头与分隔行也不例外。
    """
    result = []
    current = None  # None 表示尚未进入任何二级标题段
    for line in lines:
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) == 2:
            if current is not None:
                result.append(current)
            current = 0
            continue
        if current is not None and TABLE_ROW_RE.match(line):
            current += 1
    if current is not None:
        result.append(current)
    return result


def fence_count(lines):
    """返回围栏代码块起始标记数量（成对出现，故为偶数）。"""
    return sum(1 for line in lines if FENCE_RE.match(line))


def read_lines(path):
    return path.read_text(encoding="utf-8").splitlines()


def main(argv=None):
    parser = argparse.ArgumentParser(description="校验三语 README 结构骨架一致性")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="仓库根目录（默认取脚本位置的上一级目录）",
    )
    args = parser.parse_args(argv)

    files = {
        "README.md": args.root / "README.md",
        "README.en.md": args.root / "README.en.md",
        "README.fr.md": args.root / "README.fr.md",
    }

    missing = [name for name, p in files.items() if not p.exists()]
    if missing:
        print(f"缺少文件：{', '.join(missing)}")
        return 1

    parsed = {name: read_lines(p) for name, p in files.items()}

    errors = []

    # 1) 标题层级序列
    levels = {name: heading_levels(parsed[name]) for name in files}
    baseline_name = "README.md"
    baseline = levels[baseline_name]
    for name in ("README.en.md", "README.fr.md"):
        if levels[name] != baseline:
            errors.append(
                f"{name} 的标题层级序列与 {baseline_name} 不一致：\n"
                f"  {baseline_name}: {baseline}\n"
                f"  {name}: {levels[name]}"
            )

    # 2) 表格行数
    tables = {name: table_rows(parsed[name]) for name in files}
    for name in ("README.en.md", "README.fr.md"):
        if tables[name] != tables[baseline_name]:
            errors.append(
                f"{name} 的表格行数与 {baseline_name} 不一致：\n"
                f"  {baseline_name}: {tables[baseline_name]}\n"
                f"  {name}: {tables[name]}"
            )

    # 3) 代码块数量
    fences = {name: fence_count(parsed[name]) for name in files}
    for name in ("README.en.md", "README.fr.md"):
        if fences[name] != fences[baseline_name]:
            errors.append(
                f"{name} 的代码块数与 {baseline_name} 不一致：\n"
                f"  {baseline_name}: {fences[baseline_name]}\n"
                f"  {name}: {fences[name]}"
            )

    if errors:
        print("三语 README 骨架不一致：\n")
        for err in errors:
            print(err)
            print()
        return 1

    print(
        "三语 README 骨架一致："
        f"标题层级 {len(baseline)} 处、表格行数 {sum(tables[baseline_name])} 行、"
        f"代码块 {fences[baseline_name]} 个标记，三者均对齐。"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
