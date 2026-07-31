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
[Deutsch](README.de.md) ·
[Français](README.fr.md) ·
[Español](README.es.md) ·
**Italiano** ·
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

Trasforma la **memoria di progetto** in skill curate a caricamento automatico — e ne impedisce il marciume.

La maggior parte dei sistemi di memoria **accumula soltanto**. Questo package chiude il ciclo con due skill:

| Skill | Ruolo |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memoria → `SKILL.md` verificato + ledger di provenienza |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / sovrapposizione / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Qualsiasi host [Agent Skills](https://agentskills.io). Installa con [`npx skills`](https://github.com/vercel-labs/skills). Scopri su [skills.sh](https://skills.sh).

## Perché esiste

Gli agent di coding sono più forti quando riusano ciò che hanno imparato **nel tuo repo**. La memoria grezza è un cattivo trigger di auto-load. **Learn on the Job** cristallizza pattern verificati e li audita.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Per chi

- Team con agent quotidiani su repo longevi
- Memoria di progetto senza skill riusabili
- Skill che puntano a file vivi
- Setup multi-agent

## Funzionalità

- Loop a due skill
- Verifica su file vivi
- Ledger di provenienza
- Memoria indipendente dal backend
- Portabile e sicuro di default

## Installazione

### Consigliato

```bash
npx skills add alexio777/learn-on-the-job
```

### Solo skill specifiche

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globale

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Agent specifici

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Solo elenco

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Usa senza installare

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Clone locale

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Aggiorna

```bash
npx skills update distill-skill skill-audit
```

## Prerequisiti

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Memoria:** 1) mem0 2) claude-mem 3) note. Altrimenti stop pulito.

## Avvio rapido

1. Lavora alcune sessioni con memoria.
2. **distill-skill**: «Distilla una skill su come deployiamo».
3. Rivedi `.agents/skills/<name>/SKILL.md` e fai commit.
4. **skill-audit**: «Audita le skill del repo per marciume».
5. `skill-audit --fix` · 6. `distill-skill <name>`

## Come funziona il loop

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

### Regole rigide

1. Memoria grezza; skill curate.
2. Verifica i file vivi.
3. Audit rileva; distill ri-verifica.
4. Prima codice/config/test.
5. Niente commit silenzioso.

## Riferimento skill

### distill-skill

**Quando: cristallizzare memoria in skill auto-load.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Quando: audit KEEP/REFRESH/MERGE/PRUNE.**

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

## Ledger di provenienza

Sidecar (non sotto `skills/`):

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

## Una buona skill distillata

- description = trigger preciso
- corpo = mappa + passi + insidie
- obiettivo 40–90 righe

[template](../../skills/distill-skill/assets/skill-template.md)

## Struttura del package

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Compatibilità host

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Sicurezza e privacy

- Non distruttivo di default
- Non modifica skill globali
- Elimina solo con conferma
- Niente commit silenzioso
- Niente secret nelle skill

## FAQ

**mem0 required?** No.

**Overwrite skills?** Solo gli UPDATE scelti.

**Where to put skills?** Preferisci `.agents/skills/`.

**Why is stale worse?** L’auto-load inietta una mappa sbagliata.

**Only one skill?** Sì, loop più debole.

**Official affiliation?** No.

## Sviluppo

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md snello 2. description=trigger 3. portabile 4. name=cartella 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## Licenza

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Correlati

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
