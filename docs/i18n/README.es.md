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
**Español** ·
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

Convierte la **memoria del proyecto** en skills curadas de carga automática — y evita que se pudran.

La mayoría de sistemas de memoria solo **acumulan**. Este paquete cierra el bucle con dos skills:

| Skill | Rol |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memoria → `SKILL.md` verificado + libro de procedencia |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Deriva / solapamiento / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Cualquier host [Agent Skills](https://agentskills.io). Instala con [`npx skills`](https://github.com/vercel-labs/skills). Descubre en [skills.sh](https://skills.sh).

## Por qué existe

Los agentes de código son más fuertes cuando reutilizan lo aprendido **en tu repo**. La memoria cruda es un mal disparador de auto-carga. **Learn on the Job** cristaliza patrones verificados y los audita.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Para quién

- Equipos con agentes diarios en repos longevos
- Memoria de proyecto sin skills reutilizables
- Skills que apuntan a archivos vivos
- Setups multi-agente

## Funciones

- Bucle de dos skills
- Verificación en archivos vivos
- Libro de procedencia
- Memoria agnóstica del backend
- Portable y seguro por defecto

## Instalación

### Recomendado

```bash
npx skills add alexio777/learn-on-the-job
```

### Solo skills concretas

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Agentes concretos

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Solo listar

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Usar sin instalar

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

### Actualizar

```bash
npx skills update distill-skill skill-audit
```

## Requisitos

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Memoria:** 1) mem0 2) claude-mem 3) notas. Si no hay, parada limpia.

## Inicio rápido

1. Trabaja varias sesiones con memoria.
2. **distill-skill**: «Destila un skill de cómo desplegamos».
3. Revisa `.agents/skills/<name>/SKILL.md` y haz commit.
4. **skill-audit**: «Audita skills del repo por pudrición».
5. `skill-audit --fix` · 6. `distill-skill <name>`

## Cómo funciona el bucle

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

### Reglas duras

1. Memoria cruda; skills curadas.
2. Verificar archivos vivos.
3. Audit detecta; distill re-verifica.
4. Código/config/tests primero.
5. Sin commit silencioso.

## Referencia de skills

### distill-skill

**Cuándo: cristalizar memoria en skills auto-cargables.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Cuándo: auditar KEEP/REFRESH/MERGE/PRUNE.**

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

## Libro de procedencia

Sidecar (no bajo `skills/`):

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

## Un buen skill destilado

- description = disparador preciso
- cuerpo = mapa + pasos + trampas
- objetivo 40–90 líneas

[template](../../skills/distill-skill/assets/skill-template.md)

## Estructura del paquete

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Compatibilidad de hosts

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Seguridad y privacidad

- No destructivo por defecto
- No edita skills globales
- Borrar solo con confirmación
- Sin commit silencioso
- Sin secretos en skills

## FAQ

**mem0 required?** No.

**Overwrite skills?** Solo UPDATEs elegidos.

**Where to put skills?** Preferir `.agents/skills/`.

**Why is stale worse?** El auto-load inyecta un mapa falso.

**Only one skill?** Sí, bucle más débil.

**Official affiliation?** No.

## Desarrollo

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md ligero 2. description=disparadores 3. portable 4. name=directorio 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## Licencia

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relacionado

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
