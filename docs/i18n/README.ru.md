# Учись на работе (Learn on the Job)

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
**Русский** ·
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

Превращает **память проекта** в курируемые, автоматически загружаемые навыки — и не даёт им протухать.

Большинство систем памяти только **накапливают**. Этот пакет замыкает цикл двумя навыками:

| Навык | Роль |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Память → проверенный `SKILL.md` + ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Дрейф / пересечения / раздутость → **KEEP · REFRESH · MERGE · PRUNE** |

Любой хост [Agent Skills](https://agentskills.io). Установка: [`npx skills`](https://github.com/vercel-labs/skills). Каталог: [skills.sh](https://skills.sh).

## Зачем это

Кодинг-агенты сильнее, когда переиспользуют знания **из вашего репо**. Сырая память плохо подходит как триггер auto-load: смешивает устойчивое с разовым, устаревает, не говорит *когда* грузить. **Agent Skills** — discovery; **Learn on the Job** — мост от memory к skills и audit гнили.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Для кого

- Ежедневные агенты на долгоживущих репо
- Есть memory, нет reusable skills
- Нужны skills-карты **живых файлов**
- Multi-agent (`.agents/skills` / `.claude/skills`)

## Возможности

- **Двухнавыковый цикл** — distill + audit
- **Проверка по живым файлам**
- **Ledger** (`source_of_truth` + `last_verified_git`)
- **Backend-agnostic memory**, fail-closed
- Портативность, safety by default, placement hard-fail, progressive disclosure

## Установка

### Рекомендуется

```bash
npx skills add alexio777/learn-on-the-job
```

### Только выбранные skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Глобально

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Конкретные агенты

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Список

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Без установки

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Локальный clone

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Обновление

```bash
npx skills update distill-skill skill-audit
```

## Требования

| Требование | Зачем |
|------------|-------|
| **Git** | short SHA; `git log` |
| **Память проекта** | вход distill |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**Бэкенды:** 1) mem0 2) claude-mem 3) заметки. Без memories — чистый stop.

## Быстрый старт

1. Несколько сессий с памятью.
2. **distill-skill**: «Дистиллируй skill про деплой».
3. Ревью `.agents/skills/<name>/SKILL.md` + ledger → commit.
4. **skill-audit**: «Проаудируй skills на гниль».
5. `skill-audit --fix` · 6. `distill-skill <name>`.

## Как устроен цикл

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

### Жёсткие правила

1. Память сырая; skills курируемые.
2. Сверять с живыми файлами.
3. Audit детектит; distill перепроверяет.
4. Placement hard-fail.
5. Human review gate.

## Справка

### distill-skill

**Когда:** кристаллизовать memory в auto-loading skills.

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Пайплайн:** memory → cluster → dedup → verify → write → ledger → gate → report.

Пишет в `.agents/skills/` (или `.claude/skills/`). **Одно дерево.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Когда:** audit / refresh / prune.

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

## Ledger происхождения

Sidecar (не под `skills/`):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

Поля: `source_of_truth`, `last_verified_git`, `source_memory_ids`, optional `behavior_tested`.

[schema](../../skills/distill-skill/references/ledger-schema.md) · [пример](../../examples/sample-ledger.json)

## Хороший distilled skill

- description = точный trigger
- body = карта + шаги + gotchas
- 40–90 строк
- [шаблон](../../skills/distill-skill/assets/skill-template.md)

## Структура пакета

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## Хосты

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## Безопасность

- Report-only без `--fix`
- Не трогает global skills
- Нет silent delete/commit
- Память ваша; без секретов в skills

## FAQ

**Нужен mem0?** Нет.

**Перезапишет skills?** Только выбранные UPDATE.

**Куда?** `.agents/skills/` предпочтительно.

**Почему stale хуже?** Auto-load врёт в контекст.

**Один skill?** Можно, цикл слабее.

**Affiliation?** Нет.

## Разработка

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Правила

1. Lean SKILL.md; depth в references/.
2. description = triggers only.
3. Portable.
4. name = directory.
5. version + CHANGELOG.
6. demos in examples/.

English README — source of truth.

## Лицензия

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Ссылки

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
