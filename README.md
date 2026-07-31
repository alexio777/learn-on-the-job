# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:** [English](README.md) · [中文](docs/i18n/README.zh.md) · [日本語](docs/i18n/README.ja.md) · [한국어](docs/i18n/README.ko.md) · [العربية](docs/i18n/README.ar.md) · [Русский](docs/i18n/README.ru.md) · [Deutsch](docs/i18n/README.de.md) · [Français](docs/i18n/README.fr.md) · [Español](docs/i18n/README.es.md) · [Italiano](docs/i18n/README.it.md) · [Português](docs/i18n/README.pt.md) · [Nederlands](docs/i18n/README.nl.md) · [Polski](docs/i18n/README.pl.md) · [Čeština](docs/i18n/README.cs.md) · [Slovenčina](docs/i18n/README.sk.md) · [Slovenščina](docs/i18n/README.sl.md) · [Magyar](docs/i18n/README.hu.md) · [Română](docs/i18n/README.ro.md) · [Български](docs/i18n/README.bg.md) · [Hrvatski](docs/i18n/README.hr.md) · [Ελληνικά](docs/i18n/README.el.md) · [Dansk](docs/i18n/README.da.md) · [Svenska](docs/i18n/README.sv.md) · [Suomi](docs/i18n/README.fi.md) · [Eesti](docs/i18n/README.et.md) · [Latviešu](docs/i18n/README.lv.md) · [Lietuvių](docs/i18n/README.lt.md) · [Gaeilge](docs/i18n/README.ga.md) · [Malti](docs/i18n/README.mt.md) · [all translations](docs/i18n/README.md)

---

Agent skills that turn **project memory into curated, auto-loading skills** — and keep those skills from rotting.

Most memory systems only **accumulate**. They remember everything: dead ends, temporary hacks, outdated conclusions. This package closes the loop with two complementary skills:

| Skill | Role |
|-------|------|
| **[distill-skill](./skills/distill-skill/SKILL.md)** | Memory → verified `SKILL.md` + provenance ledger |
| **[skill-audit](./skills/skill-audit/SKILL.md)** | Drift / overlap / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Works with any [Agent Skills](https://agentskills.io)–compatible host: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot, and peers. Install once via [`npx skills`](https://github.com/vercel-labs/skills); discover on [skills.sh](https://skills.sh).

## Why this exists

Coding agents get smarter when they can reuse what they learned **in your repo**. Session memory (mem0, claude-mem, notes) is great for accumulation — but raw memory is a poor auto-load trigger:

- It mixes durable facts with one-off debugging
- It goes stale when the code moves
- It does not teach the agent *when* to load the knowledge

**Agent Skills** solve discovery and progressive loading. **Learn on the Job** is the missing bridge: crystallize verified patterns into skills, then audit them so stale maps do not poison the next task.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Who it is for

- Teams that run coding agents **daily** on long-lived repos
- Anyone whose agent already keeps project memory but never turns it into reusable skills
- Maintainers who want skills that **point at live files**, not wiki-style copy-paste that drifts
- People shipping skills to multi-agent setups (`.agents/skills` / `.claude/skills`)

## Features

- **Two-skill loop** — learn (`distill-skill`) and forget-what's-wrong (`skill-audit`)
- **Live-file verification** — every load-bearing claim is checked against the current tree
- **Provenance ledger** — cheap drift signal (`source_of_truth` + `last_verified_git`)
- **Backend-agnostic memory** — mem0, claude-mem, or plain notes; fails closed if none
- **Portable** — no host-specific tool IDs; works across Agent Skills clients
- **Safe by default** — audit is report-only unless you pass `--fix`; no silent deletes
- **Placement hard-fail** — prefers code/config/tests over manufacturing a skill
- **Progressive disclosure** — lean `SKILL.md` bodies; detail in `references/`

## Install

### Recommended

```bash
npx skills add alexio777/learn-on-the-job
```

### Specific skills only

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global install (all projects)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Target specific agents

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### List package contents (no install)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### One-shot use without installing

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### From a local checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Update later

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Prerequisites

| Requirement | Why |
|-------------|-----|
| **Git repository** | Ledger stores short SHAs; drift uses `git log` |
| **Project memory** | Something for distill to read (see below) |
| **Agent Skills host** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Memory backends (first available wins)

1. **mem0** (or similar project-memory MCP/API) — filter to this repo
2. **claude-mem** / local observation store
3. **Filesystem notes** — `MEMORY.md`, `docs/memory/`, session transcripts you point at

If nothing yields project-scoped memories, `distill-skill` **stops cleanly** and reports what it looked for. It never invents memories.

## Quickstart

1. Work in a repo for a few sessions with memory on (or paste session notes).
2. Ask the agent to run **distill-skill**:

   > Distill a skill for how we deploy this app.

   Or batch mode (no topic):

   > Run distill-skill in batch mode for every dense memory cluster.

3. Review the proposed `.agents/skills/<name>/SKILL.md` and ledger entry. Commit when happy.
4. After more work, run **skill-audit**:

   > Audit our repo skills for rot.

5. For mechanical lint only:

   > skill-audit --fix

6. For content refresh, run the printed follow-ups:

   > distill-skill deploy-wrangler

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

### Hard rules (both skills)

1. **Memory is raw; skills are curated.** Never dump memory verbatim.
2. **Verify against live files.** Unverified claims become hedges, not assertions.
3. **Audit detects; distill re-verifies.** Audit does not silently rewrite skill bodies.
4. **Placement hard-fail.** Prefer code/config/tests over manufacturing a skill.
5. **Human review gate.** Do not silent-commit distilled skills.

## Skill reference

### distill-skill

**When to use:** crystallize memory into auto-loading skills; learn-on-the-job pass; turn repeated patterns into `SKILL.md`.

| Mode | Input | Behavior |
|------|-------|----------|
| Single | Topic or skill name | Distil one skill |
| Batch | Empty topic | Every dense cluster (cap: plan first if >5 skills) |

**Pipeline:** locate memory → cluster → dedup/label (NEW/UPDATE/SKIP/PRUNE) → pull & tag → verify live → write → ledger → keep-iff-improves gate → report.

**Labels:**

| Label | Action |
|-------|--------|
| NEW | Create `SKILL.md` |
| UPDATE | Compact rewrite (never append / never “Recent updates”) |
| SKIP | Leave untouched |
| PRUNE | Propose delete (no silent `rm`) |

**Writes:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

If the repo already uses `.claude/skills/`, that tree + matching ledger path are used instead. **One tree per repo — no dual-write.**

Details: [skills/distill-skill/SKILL.md](./skills/distill-skill/SKILL.md) and its `references/`.

### skill-audit

**When to use:** audit / refresh / prune skills; check rot; classify KEEP/REFRESH/MERGE/PRUNE.

| Flag | Meaning |
|------|---------|
| `--report-only` | Never write (default for multi-skill runs) |
| `--fix` | Mechanical lint + description tightening + confirmed PRUNEs only |
| `--changed-since <ref>` | Only skills whose sources changed since `<ref>` |

**Primary labels:**

| Label | Meaning | Content rewrite |
|-------|---------|-----------------|
| KEEP | Sources clean, trigger crisp | — |
| REFRESH | Drift or stale claims | Run `distill-skill <name>` |
| MERGE | Overlap on same sources | User picks owner |
| PRUNE | Subject gone | Confirm delete + ledger drop |

**Side flags** (never replace the primary label): `prime?`, `untested-gate?`, optional usage flags `never-loaded` / `hot-but-flagged`.

Details: [skills/skill-audit/SKILL.md](./skills/skill-audit/SKILL.md).

## Provenance ledger

Sidecar (never under `skills/`, so it never auto-loads):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Field | Purpose |
|-------|---------|
| `source_of_truth` | Live files the skill maps — cheap drift signal |
| `last_verified_git` | Short SHA when claims were last confirmed |
| `source_memory_ids` | Provenance back to memory |
| `behavior_tested` | Optional RED/GREEN outcome for discipline skills |

Full schema: [skills/distill-skill/references/ledger-schema.md](./skills/distill-skill/references/ledger-schema.md).  
Example: [examples/sample-ledger.json](./examples/sample-ledger.json).

## What a good distilled skill looks like

- **Description** = precise auto-load trigger (tasks, files, verbs) — not a workflow dump
- **Body** = map + steps + gotchas; prefer links to live files over copied content
- **Line budget** = target 40–90 lines; warn past 120; split past ~160
- **Map vs discipline** = fact maps need live verification; gate rules may use optional RED/GREEN

Template: [skills/distill-skill/assets/skill-template.md](./skills/distill-skill/assets/skill-template.md).  
Sample: [examples/sample-skill/SKILL.md](./examples/sample-skill/SKILL.md).

## Package layout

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

## Host compatibility

| Host examples | Typical project skill path |
|---------------|----------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global user skills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installs into the agents you select. Distill **writes** project-local skills so they can be committed and shared with the team.

## Safety and privacy

- **Non-destructive by default** — skill-audit is report-only unless `--fix`
- **Never edits user-global skills** — only reports overlap
- **Never deletes skill directories without confirmation**
- **No silent commits** — human review gate on distill output
- **Memory stays yours** — this package ships instructions only; it does not phone home
- **Behavioral RED/GREEN** is optional when the host lacks subagents (flagged `untested-gate?`)

Do not put secrets into distilled skills. Prefer pointers to env var *names*, not values.

## FAQ

**Do I need mem0?**  
No. Any memory surface works, including notes you paste. Without any memory source, distill stops with a clear message.

**Will this overwrite my existing skills?**  
Only skills you select for UPDATE during distill. Audit never rewrites bodies; REFRESH always routes back to distill.

**Where should skills live?**  
Prefer `.agents/skills/` for multi-agent repos. Stay consistent with the tree your team already uses.

**Why is a stale skill worse than no skill?**  
Auto-load injects a wrong map into the agent’s context on matching tasks. skill-audit exists to catch that.

**Can I use only one of the two skills?**  
Yes, but the loop is weaker. Distill without audit accumulates rot; audit without distill has nothing high-quality to maintain.

**Is this affiliated with Anthropic / Vercel / OpenAI?**  
No. It follows the open [Agent Skills](https://agentskills.io) format and installs via the community `npx skills` CLI.

## Development

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Contributor notes: [AGENTS.md](./AGENTS.md). Changelog: [CHANGELOG.md](./CHANGELOG.md).

### Editing guidelines

1. Keep each `skills/*/SKILL.md` lean; put depth in `references/`.
2. Descriptions are **triggers only** — no workflow dumps in frontmatter.
3. Stay portable: no host-specific tool IDs, no absolute home paths.
4. `name` in frontmatter must equal the parent directory name.
5. Bump `metadata.version` and `CHANGELOG.md` on user-visible changes.
6. Demos live under `examples/`, never under `skills/` (or they get installed).

### Updating translations

English (`README.md`) is the source of truth. Translations live in `docs/i18n/README.<lang>.md`. When you change user-facing docs, update English first, then refresh translations.

## License

[MIT](./LICENSE) © [alexio777](https://github.com/alexio777)

## Related

- [Agent Skills specification](https://agentskills.io)
- [skills.sh](https://skills.sh) — discover and install skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [This package on GitHub](https://github.com/alexio777/learn-on-the-job)
