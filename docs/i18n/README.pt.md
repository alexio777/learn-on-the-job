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
[Italiano](README.it.md) ·
**Português** ·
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

Transforma a **memória do projeto** em skills curadas de carregamento automático — e impede que apodreçam.

A maioria dos sistemas de memória só **acumula**. Este pacote fecha o ciclo com duas skills:

| Skill | Papel |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memória → `SKILL.md` verificado + ledger de proveniência |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Deriva / sobreposição / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Qualquer host [Agent Skills](https://agentskills.io). Instale com [`npx skills`](https://github.com/vercel-labs/skills). Descubra em [skills.sh](https://skills.sh).

## Por que existe

Agentes de código ficam mais fortes quando reutilizam o que aprenderam **no seu repo**. Memória bruta é um mau gatilho de auto-load. **Learn on the Job** cristaliza padrões verificados e os audita.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Para quem

- Equipas com agentes diários em repos de longa vida
- Memória de projeto sem skills reutilizáveis
- Skills que apontam para ficheiros vivos
- Setups multi-agente

## Funcionalidades

- Ciclo de duas skills
- Verificação em ficheiros vivos
- Ledger de proveniência
- Memória agnóstica do backend
- Portátil e seguro por omissão

## Instalação

### Recomendado

```bash
npx skills add alexio777/learn-on-the-job
```

### Só skills específicas

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Global

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Agentes específicos

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Só listar

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Usar sem instalar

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

### Atualizar

```bash
npx skills update distill-skill skill-audit
```

## Pré-requisitos

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Memória:** 1) mem0 2) claude-mem 3) notas. Caso contrário, paragem limpa.

## Início rápido

1. Trabalhe algumas sessões com memória.
2. **distill-skill**: «Destila uma skill de como fazemos deploy».
3. Revise `.agents/skills/<name>/SKILL.md` e faça commit.
4. **skill-audit**: «Audita skills do repo para apodrecimento».
5. `skill-audit --fix` · 6. `distill-skill <name>`

## Como funciona o ciclo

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

### Regras rígidas

1. Memória bruta; skills curadas.
2. Verificar ficheiros vivos.
3. Audit deteta; distill re-verifica.
4. Código/config/testes primeiro.
5. Sem commit silencioso.

## Referência de skills

### distill-skill

**Quando: cristalizar memória em skills auto-load.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Quando: auditar KEEP/REFRESH/MERGE/PRUNE.**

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

## Ledger de proveniência

Sidecar (não sob `skills/`):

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

## Uma boa skill destilada

- description = gatilho preciso
- corpo = mapa + passos + armadilhas
- meta 40–90 linhas

[template](../../skills/distill-skill/assets/skill-template.md)

## Estrutura do pacote

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Compatibilidade de hosts

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Segurança e privacidade

- Não destrutivo por omissão
- Não edita skills globais
- Apagar só com confirmação
- Sem commit silencioso
- Sem segredos nas skills

## FAQ

**mem0 required?** Não.

**Overwrite skills?** Só UPDATEs escolhidos.

**Where to put skills?** Preferir `.agents/skills/`.

**Why is stale worse?** O auto-load injeta um mapa errado.

**Only one skill?** Sim, ciclo mais fraco.

**Official affiliation?** Não.

## Desenvolvimento

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md enxuto 2. description=gatilhos 3. portátil 4. name=pasta 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## Licença

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relacionado

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
