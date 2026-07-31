# 边干边学（Learn on the Job）

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
**中文** ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
[Deutsch](README.de.md) ·
[Français](README.fr.md) ·
[Español](README.es.md) ·
[Italiano](README.it.md) ·
[Português](README.pt.md) ·
[Nederlands](README.nl.md) ·
[Polski](README.pl.md) ·
[Čeština](README.cs.md) ·
[Slovenčina](README.sk.md) ·
[Slovenščina](README.sl.md) ·
[Magyar](README.hu.md) ·
[Română](README.ro.md) ·
[Български](README.bg.md) ·
[Hrvatski](README.hr.md) ·
[Ελληνικά](README.el.md) ·
[Dansk](README.da.md) ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md)

---

把**项目记忆**提炼成可自动加载的精选技能，并防止这些技能腐烂。

大多数记忆系统只会**堆积**。本包用两个互补技能闭环：

| 技能 | 作用 |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | 记忆 → 已验证的 `SKILL.md` + 溯源账本 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | 漂移 / 重叠 / 臃肿 → **KEEP · REFRESH · MERGE · PRUNE** |

兼容任何 [Agent Skills](https://agentskills.io) 宿主。通过 [`npx skills`](https://github.com/vercel-labs/skills) 安装；在 [skills.sh](https://skills.sh) 发现。

## 为什么需要它

编码智能体在能复用**本仓库**所学时更强。会话记忆擅长堆积，但不适合自动加载：混入一次性调试、随代码过时、不说明何时加载。**Agent Skills** 负责发现；**Learn on the Job** 是桥梁——固化已验证模式并审计腐烂。

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 适合谁

- 在长期仓库上每天使用编码智能体的团队
- 已有项目记忆却未变成可复用技能的人
- 希望技能指向真实文件的维护者
- 多智能体布局（`.agents/skills` / `.claude/skills`）

## 特性

- **双技能闭环** — `distill-skill` 学习，`skill-audit` 清除错误
- **对照实文件验证**
- **溯源账本**（`source_of_truth` + `last_verified_git`）
- **记忆后端无关**；没有则安全停止
- **可移植**、默认安全、放置硬失败、渐进披露

## 安装

### 推荐

```bash
npx skills add alexio777/learn-on-the-job
```

### 仅指定技能

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### 全局安装

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 指定宿主

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### 仅列表

```bash
npx skills add alexio777/learn-on-the-job --list
```

### 不安装使用

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### 本地克隆

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### 更新

```bash
npx skills update distill-skill skill-audit
```

## 前置条件

| 要求 | 原因 |
|------|------|
| **Git 仓库** | 短 SHA；`git log` |
| **项目记忆** | distill 输入 |
| **Agent Skills 宿主** | Claude Code、Codex、Cursor 等 |

**记忆后端：** 1) mem0 2) claude-mem 3) 笔记。无记忆则干净停止，从不编造。

## 快速开始

1. 在仓库中带记忆工作几轮（或粘贴笔记）。
2. 运行 **distill-skill**：「把部署方式提炼成技能」。
3. 审阅 `.agents/skills/<name>/SKILL.md` 与账本后提交。
4. 运行 **skill-audit**：「审计技能是否腐烂」。
5. `skill-audit --fix` · 6. `distill-skill <name>`。

## 循环如何工作

```text
  session work
       │
       ▼
  memory store  ──distill-skill──►  .agents/skills/<name>/SKILL.md
       │                                    │
       │                                    ├── distill-skill-ledger.json
       │                                    │     (source_of_truth + sha)
       │                                    ▼
       └────────────── skill-audit ◄── drift / overlap / bloat
                              │
                    KEEP / REFRESH / MERGE / PRUNE
                              │
                    REFRESH ──► distill-skill again
```

### 硬性规则

1. 记忆原始；技能精选。
2. 对照实文件验证。
3. 审计只发现；distill 再验证。
4. 放置硬失败。
5. 人工审阅门。

## 技能参考

### distill-skill

**何时：** 把记忆固化为自动加载技能。

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**流水线：** memory → cluster → dedup → verify → write → ledger → gate → report。

写入 `.agents/skills/`（或 `.claude/skills/`）。**每仓一棵树。**

详情：[SKILL.md](../../skills/distill-skill/SKILL.md)。

### skill-audit

**何时：** 审计腐烂；KEEP/REFRESH/MERGE/PRUNE。

| Flag | Meaning |
|------|---------|
| `--report-only` | never write (default multi) |
| `--fix` | mechanical lint + confirmed PRUNEs only |
| `--changed-since <ref>` | only skills whose sources changed since `<ref>` |

| Label | Meaning | Next |
|-------|---------|------|
| KEEP | sources clean | — |
| REFRESH | drift / stale | `distill-skill <name>` |
| MERGE | overlap | user picks owner |
| PRUNE | subject gone | confirm delete + ledger |

详情：[SKILL.md](../../skills/skill-audit/SKILL.md)。

## 溯源账本

旁路文件（不在 `skills/` 下）：

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

字段：`source_of_truth`、`last_verified_git`、`source_memory_ids`、可选 `behavior_tested`。

[schema](../../skills/distill-skill/references/ledger-schema.md) · [示例](../../examples/sample-ledger.json)

## 好的提炼技能

- description = 精确触发
- 正文 = 地图 + 步骤 + 坑点
- 目标 40–90 行
- [模板](../../skills/distill-skill/assets/skill-template.md)

## 包结构

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## 宿主兼容性

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## 安全与隐私

- 默认非破坏
- 不改全局技能
- 删除需确认
- 无静默提交
- 记忆不外传；勿写密钥

## 常见问题

**必须 mem0？** 否。

**会覆盖技能？** 仅你选择 UPDATE 的。

**放哪？** 优先 `.agents/skills/`。

**过时为何更糟？** 自动加载注入错误地图。

**只用一个？** 可以，闭环更弱。

**官方关联？** 无。

## 开发

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### 编辑指南

1. SKILL.md 精简；细节在 references/。
2. description 只写触发。
3. 可移植。
4. name = 目录名。
5. 更新 version 与 CHANGELOG。
6. 演示在 examples/。

英文 README 是翻译源。

## 许可

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 相关

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
