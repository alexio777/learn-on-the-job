# 边干边学（Learn on the Job）

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**语言：**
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
[Malti](README.mt.md) ·
[全部翻译](README.md)

---

把**项目记忆**提炼成可自动加载的精选技能，并防止这些技能腐烂。

大多数记忆系统只会**堆积**。它们记住一切：死胡同、临时补丁、过时结论。本包用两个互补技能闭环：

| 技能 | 作用 |
|------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | 记忆 → 已验证的 `SKILL.md` + 溯源账本 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | 漂移 / 重叠 / 臃肿 → **KEEP · REFRESH · MERGE · PRUNE** |

兼容任何 [Agent Skills](https://agentskills.io) 宿主：Claude Code、Codex、Cursor、Kimi Code、Grok Build、OpenCode、Copilot 等。通过 [`npx skills`](https://github.com/vercel-labs/skills) 一次安装；在 [skills.sh](https://skills.sh) 发现。

## 为什么需要它

编码智能体在能复用**本仓库**所学时更强。会话记忆（mem0、claude-mem、笔记）擅长堆积——但原始记忆是糟糕的自动加载触发器：

- 把持久事实与一次性调试混在一起
- 代码一变就过时
- 不告诉智能体*何时*加载知识

**Agent Skills** 解决发现与渐进加载。**Learn on the Job** 是缺失的桥梁：把已验证模式固化为技能，再审计它们，以免陈旧地图毒害下一次任务。

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 适合谁

- 在长期仓库上**每天**运行编码智能体的团队
- 智能体已有项目记忆却从未变成可复用技能的人
- 希望技能**指向真实文件**、而非会漂移的 wiki 式复制粘贴的维护者
- 向多智能体布局（`.agents/skills` / `.claude/skills`）交付技能的人

## 特性

- **双技能闭环** — 学习（`distill-skill`）与忘掉错误（`skill-audit`）
- **对照实文件验证** — 每条关键断言都对照当前树检查
- **溯源账本** — 廉价的漂移信号（`source_of_truth` + `last_verified_git`）
- **记忆后端无关** — mem0、claude-mem 或普通笔记；没有则干净停止
- **可移植** — 无宿主专用工具 ID；跨 Agent Skills 客户端可用
- **默认安全** — 审计仅报告，除非传入 `--fix`；无静默删除
- **放置硬失败** — 宁可代码/配置/测试，也不凭空制造技能
- **渐进披露** — 精简的 `SKILL.md` 正文；细节放在 `references/`

## 安装

### 推荐

```bash
npx skills add alexio777/learn-on-the-job
```

### 仅特定技能

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### 全局安装（所有项目）

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 针对特定智能体

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### 列出包内容（不安装）

```bash
npx skills add alexio777/learn-on-the-job --list
```

### 不安装、一次性使用

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### 从本地检出

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### 稍后更新

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## 前置条件

| 要求 | 原因 |
|------|------|
| **Git 仓库** | 账本存储短 SHA；漂移使用 `git log` |
| **项目记忆** | distill 要读取的内容（见下） |
| **Agent Skills 宿主** | Claude Code、Codex、Cursor、Kimi、Grok、OpenCode、… |

### 记忆后端（第一个可用的优先）

1. **mem0**（或类似的项目记忆 MCP/API）— 过滤到本仓库
2. **claude-mem** / 本地观察存储
3. **文件系统笔记** — `MEMORY.md`、`docs/memory/`、你指向的会话记录

若没有任何项目范围内的记忆，`distill-skill` 会**干净停止**并报告它查找了什么。它从不编造记忆。

## 快速开始

1. 在仓库中开启记忆工作几个会话（或粘贴会话笔记）。
2. 让智能体运行 **distill-skill**：

   > 把我们如何部署这个应用提炼成一个技能。

   或批量模式（无主题）：

   > 对每个密集记忆簇以批量模式运行 distill-skill。

3. 审阅提议的 `.agents/skills/<name>/SKILL.md` 与账本条目。满意后提交。
4. 继续工作后运行 **skill-audit**：

   > 审计仓库技能是否腐烂。

5. 仅机械 lint：

   > skill-audit --fix

6. 内容刷新则运行打印出的后续命令：

   > distill-skill deploy-wrangler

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

### 硬性规则（两个技能）

1. **记忆是原始的；技能是精选的。** 切勿原样倾倒记忆。
2. **对照实文件验证。** 未验证的断言变成保留语气，而非断定。
3. **审计检测；distill 再验证。** 审计不会静默改写技能正文。
4. **放置硬失败。** 宁可代码/配置/测试，也不凭空制造技能。
5. **人工审阅门槛。** 不要静默提交蒸馏出的技能。

## 技能参考

### distill-skill

**何时使用：** 把记忆固化为自动加载技能；learn-on-the-job 流程；把重复模式写成 `SKILL.md`。

| 模式 | 输入 | 行为 |
|------|------|------|
| 单个 | 主题或技能名 | 蒸馏一个技能 |
| 批量 | 空主题 | 每个密集簇（上限：超过 5 个技能时先做计划） |

**流水线：** 定位记忆 → 聚类 → 去重/打标（NEW/UPDATE/SKIP/PRUNE）→ 拉取并标记 → 实文件验证 → 写入 → 账本 → keep-iff-improves 门槛 → 报告。

**标签：**

| 标签 | 动作 |
|------|------|
| NEW | 创建 `SKILL.md` |
| UPDATE | 紧凑重写（从不追加 / 从不写「Recent updates」） |
| SKIP | 保持不动 |
| PRUNE | 提议删除（无静默 `rm`） |

**写入：**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

若仓库已使用 `.claude/skills/`，则使用该树及对应账本路径。**每仓库一棵树——不双写。**

详情：[skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) 及其 `references/`。

### skill-audit

**何时使用：** 审计 / 刷新 / 裁剪技能；检查腐烂；分类 KEEP/REFRESH/MERGE/PRUNE。

| 标志 | 含义 |
|------|------|
| `--report-only` | 永不写入（多技能运行的默认） |
| `--fix` | 仅机械 lint + 收紧 description + 已确认的 PRUNE |
| `--changed-since <ref>` | 仅源自 `<ref>` 以来有变化的技能 |

**主标签：**

| 标签 | 含义 | 内容重写 |
|------|------|----------|
| KEEP | 源干净、触发清晰 | — |
| REFRESH | 漂移或陈旧断言 | 运行 `distill-skill <name>` |
| MERGE | 同源重叠 | 用户选定所有者 |
| PRUNE | 主题已消失 | 确认删除 + 从账本移除 |

**侧标志**（从不取代主标签）：`prime?`、`untested-gate?`，可选使用标志 `never-loaded` / `hot-but-flagged`。

详情：[skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md)。

## 溯源账本

旁路文件（从不放在 `skills/` 下，以免自动加载）：

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| 字段 | 用途 |
|------|------|
| `source_of_truth` | 技能映射的实文件——廉价漂移信号 |
| `last_verified_git` | 断言最后确认时的短 SHA |
| `source_memory_ids` | 回溯到记忆的出处 |
| `behavior_tested` | 纪律类技能可选的 RED/GREEN 结果 |

完整 schema：[skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md)。  
示例：[examples/sample-ledger.json](../../examples/sample-ledger.json)。

## 好的蒸馏技能长什么样

- **Description** = 精确的自动加载触发（任务、文件、动词）——不是工作流倾倒
- **正文** = 地图 + 步骤 + 坑点；优先链接实文件，而非复制内容
- **行数预算** = 目标 40–90 行；超过 120 警告；超过约 160 拆分
- **地图 vs 纪律** = 事实地图需要实文件验证；门槛规则可用可选 RED/GREEN

模板：[skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md)。  
样例：[examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md)。

## 包结构

```text
skills/
  distill-skill/
    SKILL.md
    assets/skill-template.md
    references/
      memory-backends.md
      skill-shape.md
      ledger-schema.md
      behavioral-gate.md
  skill-audit/
    SKILL.md
    references/
      labels.md
      report-format.md
examples/
  sample-ledger.json
  sample-skill/SKILL.md
docs/i18n/
  README.<lang>.md          # translations of this document
```

## 宿主兼容性

| 宿主示例 | 典型项目技能路径 |
|----------|------------------|
| Amp、Cursor、Codex、Gemini CLI、Kimi、Cline、… | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| 全局用户技能 | `~/.agents/skills/`、`~/.claude/skills/`、… |

`npx skills add` 安装到你选择的智能体。Distill **写入**项目本地技能，以便提交并与团队共享。

## 安全与隐私

- **默认非破坏** — skill-audit 仅报告，除非 `--fix`
- **从不编辑用户全局技能** — 只报告重叠
- **从不在未确认时删除技能目录**
- **无静默提交** — distill 输出有人工审阅门槛
- **记忆仍归你** — 本包只提供指令；不会回拨服务器
- **行为 RED/GREEN** 在宿主无子智能体时可选（标志 `untested-gate?`）

不要把密钥放进蒸馏技能。优先指向环境变量*名称*，而非值。

## 常见问题

**我需要 mem0 吗？**  
不需要。任何记忆面都行，包括粘贴的笔记。没有记忆源时，distill 会以清晰消息停止。

**会覆盖我已有的技能吗？**  
仅覆盖你在 distill 中选为 UPDATE 的技能。审计从不改写正文；REFRESH 总是回到 distill。

**技能应该放在哪里？**  
多智能体仓库优先 `.agents/skills/`。与团队已在用的树保持一致。

**为什么陈旧技能比没有技能更糟？**  
自动加载会在匹配任务时把错误地图注入智能体上下文。skill-audit 就是为抓住这一点而存在。

**可以只用两个技能中的一个吗？**  
可以，但闭环更弱。没有审计的 distill 会堆积腐烂；没有 distill 的审计则没有高质量内容可维护。

**与 Anthropic / Vercel / OpenAI 有关联吗？**  
没有。它遵循开放的 [Agent Skills](https://agentskills.io) 格式，并通过社区 `npx skills` CLI 安装。

## 开发

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

贡献者说明：[AGENTS.md](../../AGENTS.md)。变更日志：[CHANGELOG.md](../../CHANGELOG.md)。

### 编辑准则

1. 保持每个 `skills/*/SKILL.md` 精简；深度放在 `references/`。
2. description 是**仅触发器**——frontmatter 中不要倾倒工作流。
3. 保持可移植：无宿主专用工具 ID、无绝对 home 路径。
4. frontmatter 中的 `name` 必须等于父目录名。
5. 用户可见变更时提升 `metadata.version` 与 `CHANGELOG.md`。
6. 演示放在 `examples/`，切勿放在 `skills/`（否则会被安装）。

### 更新翻译

英文（`README.md`）是事实来源。翻译位于 `docs/i18n/README.<lang>.md`。变更面向用户的文档时，先更新英文，再刷新翻译。

## 许可

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 相关

- [Agent Skills 规范](https://agentskills.io)
- [skills.sh](https://skills.sh) — 发现与安装技能
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [本包 GitHub](https://github.com/alexio777/learn-on-the-job)
