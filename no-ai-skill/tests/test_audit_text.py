import importlib.util
import json
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_text.py"
SPEC = importlib.util.spec_from_file_location("audit_text", SCRIPT)
audit_text = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit_text)


class AuditTextTests(unittest.TestCase):
    def test_filler_is_reported(self):
        result = audit_text.audit("值得注意的是，导出功能支持 CSV。")
        self.assertIn("filler-opener", [item["rule"] for item in result["findings"]])

    def test_protected_code_is_skipped(self):
        text = "```text\n值得注意的是，导出失败。\n```\n行内 `值得注意的是` 和 https://example.com/值得注意的是"
        result = audit_text.audit(text)
        self.assertEqual(result["findings"], [])
        self.assertGreaterEqual(result["protected_spans_skipped"], 3)

    def test_clean_technical_text_is_not_flagged(self):
        text = "闭环控制器每 20 ms 读取一次传感器。配置中的 retry_limit 为 3，超过后记录错误并退出。"
        self.assertEqual(audit_text.audit(text)["findings"], [])

    def test_binary_contrast_is_low_severity_only(self):
        result = audit_text.audit("报错不是因为内存不足，而是缺了联合索引。")
        finding = next(item for item in result["findings"] if item["rule"] == "binary-contrast")
        self.assertEqual(finding["severity"], "low")
        self.assertIn("保留", finding["suggestion"])

    def test_json_output_is_serializable(self):
        result = audit_text.audit("总而言之，这套方案意义重大。")
        self.assertEqual(json.loads(json.dumps(result, ensure_ascii=False))["counts"]["low"], 2)

    def test_english_sentences_are_split_at_periods(self):
        first = "This sentence stays below the threshold and contains enough words for an audit. "
        second = "This second sentence also stays short, so the combined paragraph is not a long sentence."
        result = audit_text.audit(first + second)
        self.assertNotIn("long-sentence", [item["rule"] for item in result["findings"]])

    def test_long_english_sentence_is_still_reported(self):
        result = audit_text.audit("word " * 30 + "end.")
        self.assertIn("long-sentence", [item["rule"] for item in result["findings"]])

    def test_masked_url_padding_is_not_a_long_sentence(self):
        text = "See https://example.com/" + "a" * 120 + " for details."
        result = audit_text.audit(text)
        self.assertNotIn("long-sentence", [item["rule"] for item in result["findings"]])

    def test_mask_preserves_offsets(self):
        text = "甲 `abc` 乙\n丙 https://example.com 丁"
        masked = audit_text.mask_protected(text)
        self.assertEqual(len(masked), len(text))
        self.assertEqual(masked.count("\n"), text.count("\n"))
        self.assertNotIn("abc", masked)
        self.assertNotIn("example.com", masked)


if __name__ == "__main__":
    unittest.main()
