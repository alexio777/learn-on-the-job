# Learn on the Job (Română)

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
[中文](README.zh.md) ·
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
**Română** ·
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

Transformă **memoria proiectului** în skill-uri curate cu încărcare automată — și previne putrezirea.

Majoritatea sistemelor de memorie doar **acumulează**. Acest pachet închide bucla cu două skill-uri:

| Skill | Role |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memory → verified `SKILL.md` + provenance ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / overlap / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Any [Agent Skills](https://agentskills.io) host. Install with [`npx skills`](https://github.com/vercel-labs/skills). Discover on [skills.sh](https://skills.sh).

## Why this exists

Coding agents are stronger when they reuse what they learned **in your repo**. Raw memory is a poor auto-load trigger. **Learn on the Job** crystallizes verified patterns into skills and audits them so stale maps do not poison the next task.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Who it is for

- Teams running agents daily on long-lived repos
- Project memory without reusable skills
- Maintainers who want skills that point at live files
- Multi-agent layouts (`.agents/skills` / `.claude/skills`)

## Features

- Two-skill loop (distill / audit)
- Live-file verification
- Provenance ledger
- Backend-agnostic memory
- Portable, safe by default, progressive disclosure

## Install

### Recommended

```bash
npx skills add alexio777/learn-on-the-job
```

### Specific skills only

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Specific agents

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### List only

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Use without installing

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Local clone

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Update

```bash
npx skills update distill-skill skill-audit
```

## Prerequisites

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Memory backends:** 1) mem0 2) claude-mem 3) notes. If none, `distill-skill` stops cleanly. (Română)

## Quickstart

1. Work a few sessions with memory on.
2. **distill-skill**: “Distill a skill for how we deploy.”
3. Review `.agents/skills/<name>/SKILL.md` and commit.
4. **skill-audit**: “Audit repo skills for rot.”
5. `skill-audit --fix` · 6. `distill-skill <name>`

## How the loop works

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

### Hard rules

1. Memory is raw; skills are curated.
2. Verify against live files.
3. Audit detects; distill re-verifies.
4. Prefer code/config/tests first.
5. No silent commits.

## Skill reference

### distill-skill

**When: crystallize memory into auto-loading skills.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**When: audit rot KEEP/REFRESH/MERGE/PRUNE.**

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

[SKILL.md](../../skills/skill-audit/SKILL.md).

## Provenance ledger

Sidecar (not under `skills/`):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

Fields: `source_of_truth`, `last_verified_git`, `source_memory_ids`, optional `behavior_tested`.

[schema](../../skills/distill-skill/references/ledger-schema.md) · [example](../../examples/sample-ledger.json)

## What a good distilled skill looks like

- description = precise trigger
- body = map + steps + gotchas
- target 40–90 lines

[template](../../skills/distill-skill/assets/skill-template.md)

## Package layout

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Host compatibility

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Safety and privacy

- Non-destructive by default
- Never edits global skills
- No deletes without confirmation
- No silent commits
- No secrets in skills

## FAQ

**mem0 required?** No.

**Overwrite skills?** Only chosen UPDATEs.

**Where to put skills?** Prefer `.agents/skills/`.

**Why is stale worse?** Auto-load injects a wrong map.

**Only one skill?** Yes, weaker loop.

**Official affiliation?** No.

## Development

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. Lean SKILL.md 2. description=triggers only 3. portable 4. name=directory 5. version/CHANGELOG 6. demos in examples/

English (`README.md`) is the source of truth for translations.

## License

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Related

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
