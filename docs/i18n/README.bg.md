# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Езици:**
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
[Română](README.ro.md) ·
**Български** ·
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
[всички преводи](README.md)

---

Умения за агенти, които превръщат **паметта на проекта в подбрани, автоматично зареждащи се умения** — и не позволяват тези умения да се развалят.

Повечето системи за памет само **натрупват**. Помнят всичко: задънени улици, временни хакове, остарели заключения. Този пакет затваря цикъла с две допълващи се умения:

| Умение | Роля |
|--------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Памет → проверен `SKILL.md` + регистър на произхода |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Отклонение / припокриване / подуване → **KEEP · REFRESH · MERGE · PRUNE** |

Работи с всеки [Agent Skills](https://agentskills.io)–съвместим хост: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot и подобни. Инсталация веднъж чрез [`npx skills`](https://github.com/vercel-labs/skills); откриване на [skills.sh](https://skills.sh).

## Защо съществува

Кодиращите агенти стават по-умни, когато могат да преизползват наученото **в твоето хранилище**. Паметта от сесия (mem0, claude-mem, бележки) е добра за натрупване — но суровата памет е слаб сигнал за автоматично зареждане:

- смесва трайни факти с еднократна отстраняване на грешки
- остарява, когато кодът се премести
- не учи агента *кога* да зареди знанието

**Agent Skills** решават откриването и постепенното зареждане. **Learn on the Job** е липсващият мост: кристализира проверени модели в умения, после ги одитира, за да не отровят остарелите карти следващата задача.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## За кого е

- Екипи, които **ежедневно** пускат кодиращи агенти върху дълготрайни хранилища
- Всеки, чийто агент вече пази проектна памет, но никога не я превръща в преизползваеми умения
- Поддържащи, които искат умения, които **сочат към живи файлове**, а не wiki-копия, които се разминават
- Хора, които доставят умения в мулти-агентни настройки (`.agents/skills` / `.claude/skills`)

## Възможности

- **Цикъл от две умения** — учене (`distill-skill`) и забравяне на грешното (`skill-audit`)
- **Проверка върху живи файлове** — всяко носещо твърдение се проверява спрямо текущото дърво
- **Регистър на произхода** — евтин сигнал за отклонение (`source_of_truth` + `last_verified_git`)
- **Памет, независима от бекенда** — mem0, claude-mem или обикновени бележки; спира чисто, ако няма източник
- **Преносимо** — без ID-та на инструменти, специфични за хоста; работи през Agent Skills клиенти
- **Безопасно по подразбиране** — одитът е само доклад, освен ако не подадеш `--fix`; без тихи изтривания
- **Твърд отказ при грешно разположение** — предпочита код/конфиг/тестове пред измисляне на умение
- **Постепенно разкриване** — стройни тела на `SKILL.md`; детайли в `references/`

## Инсталация

### Препоръчително

```bash
npx skills add alexio777/learn-on-the-job
```

### Само определени умения

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Глобална инсталация (всички проекти)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Целеви конкретни агенти

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Списък със съдържанието на пакета (без инсталация)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Еднократна употреба без инсталация

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### От локално клониране

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### По-късна актуализация

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Предварителни изисквания

| Изискване | Защо |
|-----------|------|
| **Git хранилище** | Регистърът пази кратки SHA; отклонението ползва `git log` |
| **Проектна памет** | Нещо, което distill да чете (виж по-долу) |
| **Хост Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Бекендове за памет (първият наличен печели)

1. **mem0** (или подобен MCP/API за проектна памет) — филтрирай към това хранилище
2. **claude-mem** / локално хранилище за наблюдения
3. **Бележки във файловата система** — `MEMORY.md`, `docs/memory/`, транскрипти на сесии, към които сочиш

Ако нищо не дава памети в обхвата на проекта, `distill-skill` **спира чисто** и докладва какво е търсил. Никога не измисля памети.

## Бърз старт

1. Работи няколко сесии в хранилище с включена памет (или постави бележки от сесия).
2. Помоли агента да пусне **distill-skill**:

   > Дестилирай умение за това как деплойваме това приложение.

   Или пакетен режим (без тема):

   > Пусни distill-skill в пакетен режим за всеки плътен клъстер памет.

3. Прегледай предложения `.agents/skills/<name>/SKILL.md` и записа в регистъра. Commit-ни, когато си доволен.
4. След повече работа пусни **skill-audit**:

   > Одитирай уменията на хранилището за разваляне.

5. Само за механичен lint:

   > skill-audit --fix

6. За освежаване на съдържанието пусни отпечатаните следващи стъпки:

   > distill-skill deploy-wrangler

## Как работи цикълът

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

### Твърди правила (и двете умения)

1. **Паметта е сурова; уменията са подбрани.** Никога не изсипвай паметта дословно.
2. **Проверявай спрямо живи файлове.** Непроверените твърдения стават уговорки, не твърдения.
3. **Одитът открива; distill пре-проверява.** Одитът не пренаписва тихо телата на уменията.
4. **Твърд отказ при разположение.** Предпочитай код/конфиг/тестове пред измислено умение.
5. **Човешка врата за преглед.** Не commit-вай тихо дестилирани умения.

## Справка за уменията

### distill-skill

**Кога да ползваш:** кристализирай памет в автоматично зареждащи се умения; преминаване learn-on-the-job; превърни повтарящи се модели в `SKILL.md`.

| Режим | Вход | Поведение |
|-------|------|-----------|
| Единичен | Тема или име на умение | Дестилира едно умение |
| Пакетен | Празна тема | Всеки плътен клъстер (ако >5 умения, първо план) |

**Конвейер:** намери памет → клъстерирай → дедуплицирай/етикетирай (NEW/UPDATE/SKIP/PRUNE) → изтегли и маркирай → провери наживо → запиши → регистър → врата keep-iff-improves → доклад.

**Етикети:**

| Етикет | Действие |
|--------|----------|
| NEW | Създай `SKILL.md` |
| UPDATE | Компактно пренаписване (никога append / никога „Recent updates“) |
| SKIP | Остави недокоснато |
| PRUNE | Предложи изтриване (без тих `rm`) |

**Записва:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Ако хранилището вече ползва `.claude/skills/`, се ползва това дърво + съответният път до регистъра. **Едно дърво на хранилище — без двойно писане.**

Подробности: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) и `references/`.

### skill-audit

**Кога да ползваш:** одитирай / освежи / отрежи умения; провери разваляне; класифицирай KEEP/REFRESH/MERGE/PRUNE.

| Флаг | Значение |
|------|----------|
| `--report-only` | Никога не пише (подразбиране при много умения) |
| `--fix` | Само механичен lint + стесняване на описания + потвърдени PRUNE |
| `--changed-since <ref>` | Само умения, чиито източници са се променили от `<ref>` |

**Основни етикети:**

| Етикет | Значение | Пренаписване на съдържание |
|--------|----------|----------------------------|
| KEEP | Източниците са чисти, тригерът е ясен | — |
| REFRESH | Отклонение или остарели твърдения | Пусни `distill-skill <name>` |
| MERGE | Припокриване върху едни и същи източници | Потребителят избира собственик |
| PRUNE | Предметът е изчезнал | Потвърди изтриване + махни от регистъра |

**Странични флагове** (никога не заместват основния етикет): `prime?`, `untested-gate?`, опционални флагове за употреба `never-loaded` / `hot-but-flagged`.

Подробности: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Регистър на произхода (provenance ledger)

Страничен файл (никога под `skills/`, за да не се зарежда автоматично):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Поле | Предназначение |
|------|----------------|
| `source_of_truth` | Живите файлове, които умението картографира — евтин сигнал за отклонение |
| `last_verified_git` | Кратък SHA, когато твърденията са били потвърдени за последно |
| `source_memory_ids` | Произход обратно към паметта |
| `behavior_tested` | Опционален RED/GREEN резултат за дисциплинарни умения |

Пълна схема: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Пример: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Как изглежда добро дестилирано умение

- **Description** = точен тригер за автоматично зареждане (задачи, файлове, глаголи) — не изхвърляне на работен поток
- **Тяло** = карта + стъпки + капани; предпочитай връзки към живи файлове пред копирано съдържание
- **Бюджет редове** = цел 40–90; предупреждение над 120; разделяй около ~160
- **Карта срещу дисциплина** = картите на факти се нуждаят от жива проверка; правилата-врати могат да ползват опционален RED/GREEN

Шаблон: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Пример: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Структура на пакета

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

## Съвместимост с хостове

| Примери за хостове | Типичен път за проектни умения |
|--------------------|--------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Глобални потребителски умения | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` инсталира в избраните от теб агенти. Distill **записва** локални за проекта умения, за да могат да се commit-ват и споделят с екипа.

## Сигурност и поверителност

- **Недеструктивно по подразбиране** — skill-audit е само доклад, освен ако няма `--fix`
- **Никога не редактира глобалните потребителски умения** — само докладва припокриване
- **Никога не изтрива директории с умения без потвърждение**
- **Без тихи commit-и** — човешка врата за преглед върху изхода на distill
- **Паметта остава твоя** — пакетът носи само инструкции; не звъни вкъщи
- **Поведенческият RED/GREEN** е опционален, когато хостът няма подагенти (маркирано `untested-gate?`)

Не слагай тайни в дестилираните умения. Предпочитай указатели към *имена* на env променливи, не стойности.

## Често задавани въпроси

**Трябва ли ми mem0?**  
Не. Всяка повърхност за памет работи, включително бележки, които поставяш. Без източник на памет distill спира с ясно съобщение.

**Ще презапише ли съществуващите ми умения?**  
Само тези, които избереш за UPDATE по време на distill. Одитът никога не пренаписва тела; REFRESH винаги минава обратно през distill.

**Къде трябва да живеят уменията?**  
Предпочитай `.agents/skills/` за мулти-агентни хранилища. Остани последователен с дървото, което екипът вече ползва.

**Защо остарялото умение е по-лошо от никакво?**  
Автоматичното зареждане вкарва грешна карта в контекста на агента при съвпадащи задачи. skill-audit съществува, за да хване това.

**Мога ли да ползвам само едно от двете умения?**  
Да, но цикълът е по-слаб. Distill без одит натрупва разваляне; одит без distill няма качествено съдържание за поддръжка.

**Свързано ли е с Anthropic / Vercel / OpenAI?**  
Не. Следва отворения формат [Agent Skills](https://agentskills.io) и се инсталира чрез общностния CLI `npx skills`.

## Разработка

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Бележки за сътрудници: [AGENTS.md](../../AGENTS.md). Дневник на промените: [CHANGELOG.md](../../CHANGELOG.md).

### Насоки за редактиране

1. Дръж всеки `skills/*/SKILL.md` строен; слагай дълбочината в `references/`.
2. Описанията са **само тригери** — без изхвърляне на работен поток във frontmatter.
3. Остани преносим: без ID-та на инструменти на хоста, без абсолютни home пътища.
4. `name` във frontmatter трябва да е равен на името на родителската директория.
5. Вдигай `metadata.version` и обновявай `CHANGELOG.md` при видими за потребителя промени.
6. Демото живее под `examples/`, никога под `skills/` (иначе се инсталира).

### Обновяване на преводите

Английският (`README.md`) е източникът на истина. Преводите живеят в `docs/i18n/README.<lang>.md`. Когато променяш видима за потребителя документация, първо обнови английския, после преводите.

## Лиценз

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Свързано

- [Спецификация Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — открий и инсталирай умения
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Този пакет в GitHub](https://github.com/alexio777/learn-on-the-job)
