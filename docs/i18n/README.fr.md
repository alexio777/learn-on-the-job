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
**Français** ·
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

Transforme la **mémoire de projet** en compétences curatées à chargement automatique — et empêche qu’elles pourrissent.

La plupart des systèmes de mémoire ne font qu’**accumuler**. Ce package ferme la boucle avec deux skills :

| Skill | Rôle |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Mémoire → `SKILL.md` vérifié + registre de provenance |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Dérive / chevauchement / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Tout hôte [Agent Skills](https://agentskills.io). Installer avec [`npx skills`](https://github.com/vercel-labs/skills). Découvrir sur [skills.sh](https://skills.sh).

## Pourquoi ça existe

Les agents de code sont plus forts quand ils réutilisent ce qu’ils ont appris **dans votre dépôt**. La mémoire brute est un mauvais déclencheur d’auto-chargement. **Learn on the Job** cristallise les motifs vérifiés et les audite.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Pour qui

- Équipes avec agents quotidiens sur des dépôts durables
- Mémoire projet sans skills réutilisables
- Skills qui pointent vers des fichiers vivants
- Setups multi-agents

## Fonctionnalités

- Boucle à deux skills
- Vérification sur fichiers vivants
- Registre de provenance
- Mémoire indépendante du backend
- Portable et sûr par défaut

## Installation

### Recommandé

```bash
npx skills add alexio777/learn-on-the-job
```

### Skills spécifiques

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Agents ciblés

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Lister seulement

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Utiliser sans installer

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Clone local

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Mettre à jour

```bash
npx skills update distill-skill skill-audit
```

## Prérequis

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Mémoire :** 1) mem0 2) claude-mem 3) notes. Sinon arrêt propre.

## Démarrage rapide

1. Travaillez quelques sessions avec mémoire.
2. **distill-skill**: « Distille un skill sur le déploiement ».
3. Relisez `.agents/skills/<name>/SKILL.md` puis commit.
4. **skill-audit**: « Audite les skills du dépôt pour la pourriture ».
5. `skill-audit --fix` · 6. `distill-skill <name>`

## Comment marche la boucle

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

### Règles dures

1. Mémoire brute ; skills curatés.
2. Vérifier les fichiers vivants.
3. L’audit détecte ; distill re-vérifie.
4. Code/config/tests d’abord.
5. Pas de commit silencieux.

## Référence des skills

### distill-skill

**Quand : cristalliser la mémoire en skills auto-chargés.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Quand : audit KEEP/REFRESH/MERGE/PRUNE.**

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

## Registre de provenance

Fichier sidecar (pas sous `skills/`) :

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

## Un bon skill distillé

- description = déclencheur précis
- corps = carte + étapes + pièges
- cible 40–90 lignes

[template](../../skills/distill-skill/assets/skill-template.md)

## Structure du package

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Compatibilité hôtes

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Sécurité et vie privée

- Non destructif par défaut
- N’édite pas les skills globaux
- Suppression avec confirmation
- Pas de commit silencieux
- Pas de secrets dans les skills

## FAQ

**mem0 required?** Non.

**Overwrite skills?** Seulement les UPDATE choisis.

**Where to put skills?** Préférer `.agents/skills/`.

**Why is stale worse?** L’auto-load injecte une mauvaise carte.

**Only one skill?** Oui, boucle plus faible.

**Official affiliation?** Non.

## Développement

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md léger 2. description=déclencheurs 3. portable 4. name=dossier 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## Licence

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Liens

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
