# Learn on the Job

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
**Deutsch** ·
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

Wandelt **Projektgedächtnis** in kuratierte, automatisch ladende Skills um — und verhindert Verrottung.

Die meisten Memory-Systeme **sammeln nur**. Dieses Paket schließt den Kreislauf mit zwei Skills:

| Skill | Rolle |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memory → verifiziertes `SKILL.md` + Provenance-Ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / Überlappung / Aufblähung → **KEEP · REFRESH · MERGE · PRUNE** |

Jeder [Agent Skills](https://agentskills.io)-Host. Install: [`npx skills`](https://github.com/vercel-labs/skills). Entdeckung: [skills.sh](https://skills.sh).

## Warum es das gibt

Coding-Agenten werden stärker, wenn sie lernen **in Ihrem Repo** wiederverwenden. Rohes Memory ist ein schlechter Auto-Load-Trigger. **Learn on the Job** kristallisiert verifizierte Muster und auditiert sie.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Für wen

- Tägliche Agenten auf langlebigen Repos
- Memory ohne reusable Skills
- Skills als Karten auf Live-Dateien
- Multi-Agent-Setups

## Funktionen

- Zwei-Skill-Loop
- Live-Datei-Verifikation
- Provenance-Ledger
- Backend-agnostisches Memory
- Portabel, safe by default

## Installation

### Empfohlen

```bash
npx skills add alexio777/learn-on-the-job
```

### Nur bestimmte Skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Bestimmte Agents

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Nur listen

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Ohne Install nutzen

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Lokaler Clone

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Update

```bash
npx skills update distill-skill skill-audit
```

## Voraussetzungen

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Memory:** 1) mem0 2) claude-mem 3) Notizen. Sonst clean stop.

## Schnellstart

1. Einige Sessions mit Memory.
2. **distill-skill**: „Destilliere einen Deploy-Skill“.
3. `.agents/skills/<name>/SKILL.md` prüfen und committen.
4. **skill-audit**: „Auditiere Repo-Skills auf Verrottung“.
5. `skill-audit --fix` · 6. `distill-skill <name>`

## So funktioniert der Loop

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

### Harte Regeln

1. Memory roh; Skills kuratiert.
2. Live-Dateien prüfen.
3. Audit erkennt; distill re-verifiziert.
4. Code/Config/Tests zuerst.
5. Kein stiller Commit.

## Skill-Referenz

### distill-skill

**Wann: Memory zu auto-loading Skills.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Wann: Audit KEEP/REFRESH/MERGE/PRUNE.**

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

## Provenance-Ledger

Sidecar (nicht unter `skills/`):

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

## Guter destillierter Skill

- description = präziser Trigger
- Body = Karte + Schritte + Gotchas
- Ziel 40–90 Zeilen

[template](../../skills/distill-skill/assets/skill-template.md)

## Paketstruktur

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Host-Kompatibilität

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Sicherheit

- Standard nicht-destruktiv
- Keine globalen Skills editieren
- Löschen nur mit Bestätigung
- Keine stillen Commits
- Keine Secrets in Skills

## FAQ

**mem0 required?** Nein.

**Overwrite skills?** Nur gewählte UPDATEs.

**Where to put skills?** Bevorzugt `.agents/skills/`.

**Why is stale worse?** Auto-Load injiziert falsche Karte.

**Only one skill?** Ja, Loop schwächer.

**Official affiliation?** Nein.

## Entwicklung

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md schlank 2. description=Trigger 3. portabel 4. name=Ordner 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## Lizenz

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Verwandtes

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
