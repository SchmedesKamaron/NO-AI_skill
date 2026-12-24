import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_readmes.py"
SPEC = importlib.util.spec_from_file_location("check_readmes", SCRIPT)
check_readmes = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_readmes)


class CheckReadmesTests(unittest.TestCase):
    def test_heading_levels_identical(self):
        lines = ["# A", "## B", "### C", "## D"]
        self.assertEqual(check_readmes.heading_levels(lines), [1, 2, 3, 2])

    def test_heading_levels_ignores_text(self):
        # 标题文字不同，但层级序列应一致
        zh = ["# 标题", "## 快速安装", "### 第一步"]
        en = ["# Title", "## Quick install", "### Step one"]
        self.assertEqual(check_readmes.heading_levels(zh), check_readmes.heading_levels(en))

    def test_table_rows_groups_by_h2(self):
        lines = [
            "## A",
            "| a | b |",
            "|---|---|",
            "| 1 | 2 |",
            "## B",
            "| x |",
            "|---|",
        ]
        self.assertEqual(check_readmes.table_rows(lines), [3, 2])

    def test_table_rows_ignores_text_outside_tables(self):
        lines = [
            "# Title",
            "正文段落，不是表格",
            "## A",
            "| a |",
            "| 1 |",
        ]
        self.assertEqual(check_readmes.table_rows(lines), [2])

    def test_fence_count(self):
        lines = ["```bash", "echo hi", "```", "```text", "foo", "```"]
        self.assertEqual(check_readmes.fence_count(lines), 4)

    def test_real_readmes_are_consistent(self):
        root = Path(__file__).resolve().parents[2]
        levels = {
            name: check_readmes.heading_levels(
                check_readmes.read_lines(root / name)
            )
            for name in ("README.md", "README.en.md", "README.fr.md")
        }
        self.assertEqual(levels["README.en.md"], levels["README.md"])
        self.assertEqual(levels["README.fr.md"], levels["README.md"])


if __name__ == "__main__":
    unittest.main()
