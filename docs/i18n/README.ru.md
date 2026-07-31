# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Языки:**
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
[Malti](README.mt.md) ·
[все переводы](README.md)

---

Навыки агента, которые превращают **память проекта в отобранные, автоматически загружаемые навыки** — и не дают этим навыкам протухнуть.

Большинство систем памяти только **накапливают**. Они помнят всё: тупики, временные хаки, устаревшие выводы. Этот пакет замыкает цикл двумя дополняющими навыками:

| Навык | Роль |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Память → проверенный `SKILL.md` + журнал происхождения |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Дрейф / пересечение / раздувание → **KEEP · REFRESH · MERGE · PRUNE** |

Работает с любым хостом, совместимым с [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot и аналогами. Установка один раз через [`npx skills`](https://github.com/vercel-labs/skills); поиск на [skills.sh](https://skills.sh).

## Зачем это существует

Кодовые агенты сильнее, когда могут повторно использовать то, что узнали **в вашем репозитории**. Память сессии (mem0, claude-mem, заметки) хороша для накопления — но сырая память — плохой триггер автозагрузки:

- Смешивает устойчивые факты с разовой отладкой
- Устаревает, когда код меняется
- Не учит агента, *когда* загружать знание

**Agent Skills** решают обнаружение и постепенную загрузку. **Learn on the Job** — недостающий мост: кристаллизовать проверенные шаблоны в навыки и аудировать их, чтобы устаревшие карты не отравляли следующую задачу.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Для кого

- Команды, которые **ежедневно** запускают кодовых агентов на долгоживущих репозиториях
- Те, чей агент уже ведёт память проекта, но никогда не превращает её в переиспользуемые навыки
- Сопровождающие, которым нужны навыки, **указывающие на живые файлы**, а не wiki-копипаст, который уезжает
- Те, кто поставляет навыки в мультиагентные схемы (`.agents/skills` / `.claude/skills`)

## Возможности

- **Цикл из двух навыков** — учиться (`distill-skill`) и забывать неверное (`skill-audit`)
- **Проверка по живым файлам** — каждое несущее утверждение сверяется с текущим деревом
- **Журнал происхождения** — дешёвый сигнал дрейфа (`source_of_truth` + `last_verified_git`)
- **Память без привязки к backend** — mem0, claude-mem или простые заметки; чисто останавливается, если ничего нет
- **Портативность** — без ID инструментов, привязанных к хосту; работает между клиентами Agent Skills
- **Безопасно по умолчанию** — аудит только отчёт, кроме `--fix`; без тихих удалений
- **Жёсткий отказ при неверном размещении** — лучше код/конфиг/тесты, чем выдумывать навык
- **Постепенное раскрытие** — тонкие тела `SKILL.md`; детали в `references/`

## Установка

### Рекомендуется

```bash
npx skills add alexio777/learn-on-the-job
```

### Только конкретные навыки

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Глобальная установка (все проекты)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Целевые агенты

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Список содержимого пакета (без установки)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Разовое использование без установки

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Из локального клона

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Обновление позже

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Требования

| Требование | Зачем |
|------------|-------|
| **Git-репозиторий** | Журнал хранит короткие SHA; дрейф использует `git log` |
| **Память проекта** | То, что distill будет читать (см. ниже) |
| **Хост Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backend памяти (побеждает первый доступный)

1. **mem0** (или похожий MCP/API памяти проекта) — фильтр на этот репозиторий
2. **claude-mem** / локальное хранилище наблюдений
3. **Заметки в файловой системе** — `MEMORY.md`, `docs/memory/`, транскрипты сессий, на которые вы укажете

Если ничего не даёт памяти в области проекта, `distill-skill` **чисто останавливается** и сообщает, что искал. Он никогда не выдумывает память.

## Быстрый старт

1. Поработайте в репозитории несколько сессий с включённой памятью (или вставьте заметки сессии).
2. Попросите агента запустить **distill-skill**:

   > Дистиллируй навык о том, как мы деплоим это приложение.

   Или пакетный режим (без темы):

   > Запусти distill-skill в пакетном режиме для каждого плотного кластера памяти.

3. Просмотрите предложенный `.agents/skills/<name>/SKILL.md` и запись журнала. Сделайте commit, когда довольны.
4. После дальнейшей работы запустите **skill-audit**:

   > Проаудируй навыки репозитория на протухание.

5. Только механический lint:

   > skill-audit --fix

6. Для обновления содержимого выполните выведенные follow-up:

   > distill-skill deploy-wrangler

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

### Жёсткие правила (оба навыка)

1. **Память сырая; навыки отобраны.** Никогда не сваливайте память дословно.
2. **Проверяйте по живым файлам.** Непроверенные утверждения становятся оговорками, а не ассертами.
3. **Аудит обнаруживает; distill перепроверяет.** Аудит не переписывает тела навыков молча.
4. **Жёсткий отказ при неверном размещении.** Лучше код/конфиг/тесты, чем выдумывать навык.
5. **Шлюз человеческого ревью.** Не коммитьте дистиллированные навыки молча.

## Справка по навыкам

### distill-skill

**Когда использовать:** кристаллизовать память в автозагружаемые навыки; проход learn-on-the-job; превратить повторяющиеся шаблоны в `SKILL.md`.

| Режим | Вход | Поведение |
|-------|------|-----------|
| Одиночный | Тема или имя навыка | Дистиллировать один навык |
| Пакетный | Пустая тема | Каждый плотный кластер (лимит: сначала план, если >5 навыков) |

**Конвейер:** найти память → кластеризация → дедуп/метки (NEW/UPDATE/SKIP/PRUNE) → извлечь и пометить → live-проверка → запись → журнал → шлюз keep-iff-improves → отчёт.

**Метки:**

| Метка | Действие |
|-------|----------|
| NEW | Создать `SKILL.md` |
| UPDATE | Компактная перезапись (никогда append / никогда «Recent updates») |
| SKIP | Оставить без изменений |
| PRUNE | Предложить удаление (без тихого `rm`) |

**Пишет:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Если репозиторий уже использует `.claude/skills/`, применяются это дерево и соответствующий путь журнала. **Одно дерево на репозиторий — без двойной записи.**

Подробности: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) и его `references/`.

### skill-audit

**Когда использовать:** аудировать / обновлять / прореживать навыки; проверять протухание; классифицировать KEEP/REFRESH/MERGE/PRUNE.

| Флаг | Значение |
|------|----------|
| `--report-only` | Никогда не пишет (по умолчанию для multi-skill запусков) |
| `--fix` | Только механический lint + ужесточение description + подтверждённые PRUNE |
| `--changed-since <ref>` | Только навыки, чьи источники изменились с `<ref>` |

**Основные метки:**

| Метка | Значение | Перепись содержимого |
|-------|----------|---------------------|
| KEEP | Источники чисты, триггер чёткий | — |
| REFRESH | Дрейф или устаревшие утверждения | Запустить `distill-skill <name>` |
| MERGE | Пересечение на тех же источниках | Пользователь выбирает владельца |
| PRUNE | Предмет исчез | Подтвердить удаление + убрать из журнала |

**Побочные флаги** (никогда не заменяют основную метку): `prime?`, `untested-gate?`, опциональные флаги использования `never-loaded` / `hot-but-flagged`.

Подробности: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Журнал происхождения

Сайдкар (никогда не под `skills/`, чтобы не автозагружался):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Поле | Назначение |
|------|------------|
| `source_of_truth` | Живые файлы, которые навык отображает — дешёвый сигнал дрейфа |
| `last_verified_git` | Короткий SHA, когда утверждения в последний раз подтверждены |
| `source_memory_ids` | Происхождение обратно к памяти |
| `behavior_tested` | Опциональный исход RED/GREEN для дисциплинарных навыков |

Полная схема: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Пример: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Как выглядит хороший дистиллированный навык

- **Description** = точный триггер автозагрузки (задачи, файлы, глаголы) — не дамп workflow
- **Тело** = карта + шаги + ловушки; лучше ссылки на живые файлы, чем скопированное содержимое
- **Бюджет строк** = цель 40–90 строк; предупреждение после 120; делить после ~160
- **Карта vs дисциплина** = карты фактов нуждаются в live-проверке; правила-шлюзы могут использовать опциональный RED/GREEN

Шаблон: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Пример: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Структура пакета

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

## Совместимость хостов

| Примеры хостов | Типичный путь навыков проекта |
|----------------|-------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Глобальные пользовательские навыки | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` устанавливает в выбранных агентов. Distill **пишет** проектные навыки, чтобы их можно было закоммитить и разделить с командой.

## Безопасность и конфиденциальность

- **Неразрушающе по умолчанию** — skill-audit только отчёт, кроме `--fix`
- **Никогда не правит глобальные пользовательские навыки** — только сообщает о пересечении
- **Никогда не удаляет каталоги навыков без подтверждения**
- **Без тихих commit** — шлюз человеческого ревью на выходе distill
- **Память остаётся вашей** — пакет поставляет только инструкции; никуда «домой» не звонит
- **Поведенческий RED/GREEN** опционален, если у хоста нет субагентов (флаг `untested-gate?`)

Не кладите секреты в дистиллированные навыки. Лучше указатели на *имена* переменных окружения, не значения.

## Частые вопросы

**Нужен ли mem0?**  
Нет. Подойдёт любая поверхность памяти, включая вставленные заметки. Без источника памяти distill останавливается с ясным сообщением.

**Перезапишет ли это мои существующие навыки?**  
Только навыки, которые вы выберете для UPDATE во время distill. Аудит никогда не переписывает тела; REFRESH всегда возвращает к distill.

**Где должны жить навыки?**  
Предпочитайте `.agents/skills/` для мультиагентных репозиториев. Будьте последовательны с деревом, которое уже использует команда.

**Почему устаревший навык хуже, чем никакого?**  
Автозагрузка впрыскивает неверную карту в контекст агента на совпадающих задачах. skill-audit существует, чтобы это ловить.

**Можно ли использовать только один из двух навыков?**  
Да, но цикл слабее. Distill без аудита копит протухание; аудит без distill нечем качественно поддерживать.

**Это связано с Anthropic / Vercel / OpenAI?**  
Нет. Следует открытому формату [Agent Skills](https://agentskills.io) и устанавливается через community CLI `npx skills`.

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

Заметки для участников: [AGENTS.md](../../AGENTS.md). Журнал изменений: [CHANGELOG.md](../../CHANGELOG.md).

### Правила редактирования

1. Держите каждый `skills/*/SKILL.md` тонким; глубину — в `references/`.
2. Description — **только триггеры** — без дампов workflow в frontmatter.
3. Оставайтесь портативными: без ID инструментов хоста, без абсолютных home-путей.
4. `name` в frontmatter должен совпадать с именем родительского каталога.
5. Поднимайте `metadata.version` и `CHANGELOG.md` при видимых пользователю изменениях.
6. Демо лежат в `examples/`, никогда в `skills/` (иначе установятся).

### Обновление переводов

Английский (`README.md`) — источник истины. Переводы живут в `docs/i18n/README.<lang>.md`. При изменении пользовательской документации сначала обновите английский, затем освежите переводы.

## Лицензия

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Связанное

- [Спецификация Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — поиск и установка навыков
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Этот пакет на GitHub](https://github.com/alexio777/learn-on-the-job)
