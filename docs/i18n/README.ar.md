# تعلّم أثناء العمل (Learn on the Job)

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
**العربية** ·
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

تحويل **ذاكرة المشروع** إلى مهارات منسّقة تُحمَّل تلقائيًا — ومنع تعفّنها.

معظم أنظمة الذاكرة **تتراكم فقط**. هذه الحزمة تغلق الحلقة بمهارتين:

| المهارة | الدور |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | الذاكرة → `SKILL.md` مُتحقَّق + سجلّ المصدر |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | انحراف / تداخل / تضخّم → **KEEP · REFRESH · MERGE · PRUNE** |

يعمل مع أي مضيف [Agent Skills](https://agentskills.io). التثبيت عبر [`npx skills`](https://github.com/vercel-labs/skills). الاكتشاف على [skills.sh](https://skills.sh).

## لماذا هذا موجود

وكلاء البرمجة أقوى عندما يعيدون استخدام ما تعلّموه **في مستودعك**. الذاكرة الخام سيئة كمحفّز تحميل تلقائي. **Learn on the Job** يجسّر من الذاكرة إلى مهارات مُتحقَّقة ثم يراجعها.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## لمن

- فرق تستخدم الوكلاء يوميًا على مستودعات طويلة العمر
- من لديهم ذاكرة مشروع بلا مهارات قابلة لإعادة الاستخدام
- من يريد مهارات تشير إلى ملفات حيّة
- إعدادات متعددة الوكلاء

## الميزات

- حلقة مهارتين (distill / audit)
- التحقق من الملفات الحيّة
- سجلّ المصدر
- ذاكرة بلا ارتباط بخلفية معيّنة
- قابلية النقل والأمان الافتراضي

## التثبيت

### موصى به

```bash
npx skills add alexio777/learn-on-the-job
```

### مهارات محددة فقط

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### عام (كل المشاريع)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### وكلاء محددون

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### عرض القائمة فقط

```bash
npx skills add alexio777/learn-on-the-job --list
```

### استخدام دون تثبيت

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### استنساخ محلي

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### تحديث

```bash
npx skills update distill-skill skill-audit
```

## المتطلبات

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**الذاكرة:** 1) mem0 2) claude-mem 3) ملاحظات. إن لم توجد — يتوقف distill بأمان.

## بداية سريعة

1. اعمل عدة جلسات مع تفعيل الذاكرة.
2. **distill-skill**: «استخرج مهارة عن كيفية النشر».
3. راجع `.agents/skills/<name>/SKILL.md` والسجلّ ثم اعمل commit.
4. **skill-audit**: «دقّق مهارات المستودع بحثًا عن التعفّن».
5. `skill-audit --fix` · 6. `distill-skill <name>`

## كيف تعمل الحلقة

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

### قواعد صارمة

1. الذاكرة خام؛ المهارات منسّقة.
2. تحقق من الملفات الحيّة.
3. التدقيق يكتشف؛ distill يعيد التحقق.
4. فضّل الكود/الإعداد/الاختبارات.
5. لا commit صامت.

## مرجع المهارات

### distill-skill

**متى: بلورة الذاكرة إلى مهارات تلقائية.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**متى: تدقيق التعفّن KEEP/REFRESH/MERGE/PRUNE.**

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

## سجلّ المصدر

ملف جانبي (ليس تحت `skills/`):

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

## مهارة مستخرجة جيدة

- description = محفّز دقيق
- المحتوى = خريطة + خطوات + مزالق
- هدف 40–90 سطرًا

[template](../../skills/distill-skill/assets/skill-template.md)

## هيكل الحزمة

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## توافق المضيفين

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## الأمان والخصوصية

- غير مدمّر افتراضيًا
- لا يعدّل المهارات العامة
- لا حذف بلا تأكيد
- لا commit صامت
- لا تضع أسرارًا في المهارات

## الأسئلة الشائعة

**mem0 required?** لا.

**Overwrite skills?** فقط ما تختاره UPDATE.

**Where to put skills?** يفضَّل `.agents/skills/`.

**Why is stale worse?** التحميل التلقائي يحقن خريطة خاطئة.

**Only one skill?** ممكن لكن الحلقة أضعف.

**Official affiliation?** لا.

## التطوير

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md مختصر 2. description للمحفّزات فقط 3. قابل للنقل 4. name=اسم المجلد 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## الترخيص

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## ذات صلة

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
