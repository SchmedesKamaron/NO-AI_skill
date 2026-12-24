# NO-AI_skill

[中文](README.md) | [English](README.en.md) | [Français](README.fr.md)

[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-Compatible-2563eb)](no-ai-skill/SKILL.md)

[![Version](https://img.shields.io/badge/Version-1.1.1-2563eb)](changelog/v1.1.1.md)

[![Documentation](https://img.shields.io/badge/Docs-中文%20%7C%20English%20%7C%20Français-64748b)](README.md)

[![Tests](https://img.shields.io/badge/Tests-9%20passing-16a34a)](no-ai-skill/tests)

[![License](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

> The Chinese version is the authoritative text. If a translation differs from it, the Chinese version takes precedence.

Turn AI drafts into clear, natural, accountable writing. Preserve facts, conditions, and the author's voice.

`no-ai-skill` is an installable Agent Skill for Chinese and English writing.
It brings three capabilities into one workflow:

- Writing constraints: cut filler, false contrasts, mechanical lists, translationese, and clutter.
- In-depth diagnosis: use 22 dbs-ai-check features to locate problems and explain why they matter.
- Safe editing: protect numbers, versions, commands, code, quotations, attribution, and certainty.

It does not determine who wrote a text, produce an “AI score,” or guarantee a detector pass.
The goal is to make writing more accurate and easier to read while preserving the author's voice.

## Quick installation

```bash
npx skills add SchmedesKamaron/NO-AI_skill --skill no-ai-skill
```

Alternatively, copy `no-ai-skill/` into the skills directory used by a tool that supports
Agent Skills.

Once installed, make your request directly. No additional configuration is required.

## Suitable use cases

| Use case | Typical purpose |
|---|---|
| Articles and WeChat posts | Remove formulaic openings, vague conclusions, and stock endings |
| Technical documentation and READMEs | Preserve commands, parameters, versions, and limits; cut jargon |
| Weekly reports and project updates | Separate progress, plans, and results; invent no owners or data |
| Issues and chat replies | Cut pleasantries and repetition; preserve conditions and commitments |
| Interviews and press releases | Protect speakers, quotations, sources, and attribution |
| English text | Remove filler, promotional language, and mechanical transitions |

## Six working modes

| Mode | When to use it | What you get |
|---|---|---|
| In-depth diagnosis | “Check for AI traces” | Quoted passages, feature numbers, severity, and revision directions |
| Intent-guided revision | “I want to revise this” | One open question at a time to establish intent |
| Direct revision | “Remove the AI feel,” “make it natural” | Minimal changes, with usable copy delivered by default |
| Revision checklist | “List the changes one by one” | An itemized checklist, with guesses grouped separately |
| Drafting from materials | “Turn these points into…” | A source-based draft, with `[To supply: item]` for missing facts |
| File review | “Only check this file; do not change it” | Locations, problems, and suggestions; no file changes |

When a request is ambiguous, conservative revision is the default. Ask a question only when
intent would materially affect the revision and cannot be inferred from context.

## Usage examples

### 1. Diagnose without rewriting

```text
Check this draft against the 22 dbs features. Give me the diagnostic report first; do not revise it.
```

The output identifies specific passages, feature numbers, and severity levels in text order.
If there is no obvious problem, it says so instead of manufacturing findings.

### 2. Confirm intent before revising

```text
I want to revise item 2 in the report. Ask me why I wrote it that way first.
```

The Skill asks one question at a time and waits for an answer before suggesting a direction.
It provides a concrete revision only after you explicitly say “revise it for me.”

### 3. Remove stock phrasing directly

```text
Make this passage sound more natural. Preserve the numbers, conditions, and conclusion, and do not expand it.
```

### 4. Produce a reversible revision checklist

```text
List the revisions and group guesses separately. Do not change code, links, or quotations.
```

### 5. Draft from key points

```text
Turn these three update entries into a release note. Mark any missing data as needing input.
```

## Core principles

### Preserve information before style

Resolve conflicts in this order:

1. **Facts and meaning**: Preserve facts, numbers, quotations, sources, responsibilities,
   conditions, negations, scope, timing, and completion status.
2. **User authorization and scope**: Do not modify files during review only. Respect boundaries.
3. **Author voice and genre**: Preserve attitude, humor, hesitation, irony, and genre conventions.
4. **Economy of expression**: Address only problems that genuinely impede understanding.

### Patterns are not blacklists

A single word, punctuation mark, three-item list, short sentence, or dash is never sufficient
reason to make a change. Evaluate every match in context: is it vague, repetitive, ambiguous,
mechanical, or inappropriate for the genre?

### Do not fabricate “authenticity”

Do not add experiences, emotions, people, data, mechanisms, or conclusions absent from the
original. When material is insufficient, remain general or mark items as needing input.
Do not use invented details to make the writing sound more human.

## Protected content

Unless you explicitly request changes, the following remain unchanged:

- Code blocks, inline code, commands, paths, URLs, link targets, IDs, and YAML front matter.
- Numbers, units, versions, parameters, metric definitions, dates, and completion status.
- Quotations, references, specifications, interface text, and wording under discussion.
- Author-defined concepts, roles, and method names.
- Real applicability conditions, warnings, responsibilities, commitments, and negations.
- Text outside a specified region, including heading levels, anchors, and list order.

## Deterministic checking script

```bash
python no-ai-skill/scripts/audit_text.py article.md
python no-ai-skill/scripts/audit_text.py article.md --format json
```

The script skips code blocks, inline code, and URLs. It reports visible editing cues without
modifying files or determining authorship.

Script checks are a supporting tool. The Agent still performs 22-feature diagnosis, semantic
preservation, and author-voice judgment in context. Every finding requires human review.

The three READMEs (Chinese, English, French) are maintained in parallel. A structure check script
ensures their heading levels, tables, and code blocks do not drift out of sync:

```bash
python no-ai-skill/scripts/check_readmes.py
```

## Project structure

```text
no-ai-skill/
├── SKILL.md                    # Core rules, modes, and delivery workflow
├── references/
│   ├── patterns.md             # 15 expression patterns and preservation boundaries
│   ├── diagnosis.md            # General diagnostic method
│   ├── dbs-features.md         # 22 dbs features and intent guidance
│   ├── revision.md             # Revision checklists and file safety
│   └── examples.md             # Before-and-after revisions
├── scripts/
│   ├── audit_text.py           # Deterministic text audit
│   └── check_readmes.py        # Three-language README structure check
└── tests/
    ├── test_audit_text.py
    └── test_check_readmes.py
```

## Development and verification

```bash
python -m unittest discover -s no-ai-skill/tests -v
python no-ai-skill/scripts/audit_text.py README.md
python no-ai-skill/scripts/audit_text.py README.en.md
python no-ai-skill/scripts/audit_text.py README.fr.md
```

See the [changelog](changelog/README.md) for version history.

## Frequently asked questions

### Does it determine whether an article was written by AI?

No. It identifies expression problems without inferring authorship or producing an “AI score.”

### Will it help me pass an AI detector?

There is no guarantee. Detectors vary in accuracy and criteria. This Skill does not evade detection.

### Do all 22 features need to match?

No. The features are diagnostic cues, not a scoring rubric. If there is no obvious problem,
the correct output is “No obvious problems found.”

### Will it change code or technical parameters?

Not by default. Code, commands, paths, versions, parameters, URLs, and structured data are
protected. They are handled only when you explicitly request it.

### Can I redistribute it?

Yes. Original content and adaptations use MITNC-1.0, which permits use, modification,
redistribution, and sale, but excludes Anthropic, PBC and the parties defined in its terms.
Redistribution must retain `LICENSE`, `THIRD_PARTY_NOTICES.md`, and the upstream MIT notices.
The dbs-ai-check material is included under separate written authorization. Redistribution
must preserve the dontbesilent attribution, source, and authorization notice.

## Sources and licensing

Original content and adaptations use the [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE).
It permits commercial use but excludes Anthropic, PBC and the parties defined in its terms.
It is a source-available license, not an OSI-approved open-source license.

This Skill synthesizes the following projects:

- [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop), MIT
- [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh), MIT
- [MrGeDiao/shuorenhua](https://github.com/MrGeDiao/shuorenhua), MIT
- [dontbesilent2025/dbskill](https://github.com/dontbesilent2025/dbskill), dbs-ai-check material

The repository owner has written permission from dontbesilent to publish and redistribute
the dbs-ai-check material. `references/dbs-features.md` retains the original attribution,
pinned commit, and description of the 22 features.

See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [LICENSE](LICENSE) for pinned commits,
copyright information, and licensing boundaries.

## Contact

If you have any questions, email [zoexiong@fantastic-studio.top](mailto:zoexiong@fantastic-studio.top).
