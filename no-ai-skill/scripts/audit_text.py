#!/usr/bin/env python3
"""Conservative, deterministic writing-pattern audit.

This script never identifies authorship, never rewrites text, and never claims
that a passage is AI-generated. Findings require human editorial review.
"""

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

PROTECTED_RE = re.compile(
    r"(?P<fence>^```[^\n]*\n.*?^```[ \t]*$)"
    r"|(?P<inline>`[^`\n]+`)"
    r"|(?P<url>https?://[^\s<>]+)",
    re.MULTILINE | re.DOTALL,
)

RULES = [
    (
        "filler-opener",
        "medium",
        re.compile(
            r"值得注意的是|简而言之|让我们(?:深入)?看看|以下是你需要知道的|"
            r"本文将介绍|在这篇文章中，我们将|It's worth noting|"
            r"Let that sink in|Here's the thing",
            re.IGNORECASE,
        ),
        "引导语只预告下文，可直接删除。",
        "删除引导语，保留后面的实质内容。",
    ),
    (
        "binary-contrast",
        "low",
        re.compile(r"不是[^，。；\n]{1,35}，而是[^，。；\n]{1,50}"),
        "出现对比结构；需要确认否定部分是否排除真实误解。",
        "若否定部分没有独立信息，直接陈述后半句；否则保留。",
    ),
    (
        "vague-significance",
        "low",
        re.compile(
            r"意义重大|影响深远|奠定[^，。；\n]{0,20}基础|"
            r"标志着[^，。；\n]{0,25}(?:新时代|新阶段|全新)|"
            r"赋能|抓手|颠覆性|极致体验|game-changer|deep dive",
            re.IGNORECASE,
        ),
        "词语可能空泛或承担宣传功能，需结合上下文判断。",
        "换成材料中已有的具体动作、结果或评价；准确术语保留。",
    ),
    (
        "empty-triad",
        "medium",
        re.compile(
            r"创新[、，][^，。；\n]{0,10}突破[、，][^，。；\n]{0,18}(?:可能|未来)|"
            r"Speed\.\s*Quality\.\s*Cost\.",
            re.IGNORECASE,
        ),
        "疑似空泛三项式，检查是否只是同义夸饰。",
        "删除重复项；若三项承载独立信息则保留。",
    ),
    (
        "customer-service",
        "low",
        re.compile(r"好问题[！!]|希望这对您有帮助|希望这对你有帮助|Great question|Hope this helps", re.IGNORECASE),
        "礼貌或客服表达可能不适用于当前独立文本。",
        "邮件、客服回复可保留；独立文章可删除空壳。",
    ),
    (
        "formulaic-ending",
        "low",
        re.compile(r"总而言之|综上所述|让我们拭目以待|你值得拥有|In conclusion|Let's wait and see", re.IGNORECASE),
        "出现套话式收尾，检查是否提供新信息。",
        "前文已完整表达时删除；有实际总结或行动计划时保留。",
    ),
]


def mask_protected(text):
    """Replace protected spans with spaces while preserving offsets/newlines."""
    chars = list(text)
    for match in PROTECTED_RE.finditer(text):
        for index in range(match.start(), match.end()):
            if chars[index] not in "\r\n":
                chars[index] = " "
    return "".join(chars)


def line_number(text, offset):
    return text.count("\n", 0, offset) + 1


def excerpt(text, start, end, radius=42):
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    value = text[left:right].replace("\n", " ").strip()
    return ("…" if left else "") + value + ("…" if right < len(text) else "")


def find_pattern_findings(original, visible):
    findings = []
    for rule_id, severity, regex, issue, suggestion in RULES:
        for match in regex.finditer(visible):
            findings.append(
                {
                    "rule": rule_id,
                    "severity": severity,
                    "line": line_number(original, match.start()),
                    "excerpt": excerpt(original, match.start(), match.end()),
                    "issue": issue,
                    "suggestion": suggestion,
                }
            )
    return findings


def find_density_findings(original, visible):
    findings = []
    checks = [
        ("connector-density", "medium", r"然而|事实上|与此同时|值得注意的是", 4, "连接词重复出现，检查是否承担真实逻辑关系。", "删除不承担逻辑关系的连接词。"),
        ("em-dash-density", "low", r"—|——", 3, "破折号较密，检查是否用于制造悬念。", "承担解释、插入或转折时保留。"),
        ("bold-density", "low", r"\*\*[^*\n]+\*\*", 5, "粗体较密，检查是否只作装饰。", "保留跳读和警告重点，删除装饰性强调。"),
    ]
    for rule_id, severity, pattern, threshold, issue, suggestion in checks:
        matches = list(re.finditer(pattern, visible))
        if len(matches) >= threshold:
            first = matches[0]
            findings.append(
                {
                    "rule": rule_id,
                    "severity": severity,
                    "line": line_number(original, first.start()),
                    "excerpt": excerpt(original, first.start(), first.end()),
                    "issue": f"{issue} 共 {len(matches)} 处。",
                    "suggestion": suggestion,
                }
            )

    sentences = [
        match.group(0).strip()
        for match in re.finditer(r"[^。！？!?；;.\n]+[。！？!?；;.]?", visible)
        if len(match.group(0).strip()) >= 8
    ]
    lengths = [len(sentence) for sentence in sentences]
    if len(lengths) >= 6 and statistics.mean(lengths) >= 12:
        ratio = statistics.pstdev(lengths) / statistics.mean(lengths)
        if ratio < 0.18:
            findings.append(
                {
                    "rule": "uniform-rhythm",
                    "severity": "low",
                    "line": 1,
                    "excerpt": excerpt(original, 0, min(len(original), 120)),
                    "issue": f"检测到 {len(lengths)} 个句子，长度差异较小；可能呈机械节奏。",
                    "suggestion": "仅在影响阅读时调整，不为变化而硬拆或合并句子。",
                }
            )

    long_matches = [
        match
        for match in re.finditer(r"[^。！？!?；;.\n]{101,}[。！？!?；;.]?", visible)
        if len(re.sub(r"\s", "", match.group(0))) >= 101
    ]
    if long_matches:
        match = long_matches[0]
        findings.append(
            {
                "rule": "long-sentence",
                "severity": "low",
                "line": line_number(original, match.start()),
                "excerpt": excerpt(original, match.start(), match.end()),
                "issue": "存在超过 100 字的长句，检查修饰关系是否过载。",
                "suggestion": "必要时拆句或调整语序，保留条件、否定和归因。",
            }
        )
    return findings


def audit(text):
    visible = mask_protected(text)
    findings = find_pattern_findings(text, visible) + find_density_findings(text, visible)
    findings.sort(key=lambda item: (item["line"], item["rule"]))
    counts = {"high": 0, "medium": 0, "low": 0}
    for finding in findings:
        counts[finding["severity"]] += 1
    return {
        "notice": "编辑线索，不是作者身份或 AI 概率判断；所有结果需人工复核。",
        "protected_spans_skipped": len(list(PROTECTED_RE.finditer(text))),
        "counts": counts,
        "findings": findings,
    }


def format_text(result):
    lines = [result["notice"], ""]
    counts = result["counts"]
    lines.append(f"提示：高 {counts['high']}，中 {counts['medium']}，低 {counts['low']}。")
    if not result["findings"]:
        lines.append("未命中当前确定性规则；这不代表文本无需编辑或通过任何检测。")
        return "\n".join(lines)
    for index, finding in enumerate(result["findings"], 1):
        lines.extend(
            [
                "",
                f"{index}. [{finding['severity']}] {finding['rule']}（第 {finding['line']} 行）",
                f"   片段：{finding['excerpt']}",
                f"   问题：{finding['issue']}",
                f"   方向：{finding['suggestion']}",
            ]
        )
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="审计模板化表达；不判断作者身份，不修改文件。")
    parser.add_argument("path", nargs="?", default="-", help="UTF-8 文本文件；省略或使用 - 时读取标准输入")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    try:
        text = sys.stdin.read() if args.path == "-" else Path(args.path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    result = audit(text)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_text(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
