# تعلّم أثناء العمل (Learn on the Job)

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**اللغات:**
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
[Malti](README.mt.md) ·
[جميع الترجمات](README.md)

---

مهارات للوكلاء تحوّل **ذاكرة المشروع إلى مهارات منسّقة تُحمَّل تلقائيًا** — وتمنع تعفّن تلك المهارات.

معظم أنظمة الذاكرة **تتراكم فقط**. تتذكّر كل شيء: الطرق المسدودة، الحلول المؤقتة، والاستنتاجات القديمة. تغلق هذه الحزمة الحلقة بمهارتين متكاملتين:

| المهارة | الدور |
|---------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | الذاكرة → `SKILL.md` مُتحقَّق + سجلّ المصدر |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | انحراف / تداخل / تضخّم → **KEEP · REFRESH · MERGE · PRUNE** |

تعمل مع أي مضيف متوافق مع [Agent Skills](https://agentskills.io): Claude Code، وCodex، وCursor، وKimi Code، وGrok Build، وOpenCode، وCopilot وغيرها. التثبيت مرة واحدة عبر [`npx skills`](https://github.com/vercel-labs/skills)؛ الاكتشاف على [skills.sh](https://skills.sh).

## لماذا هذا موجود

وكلاء البرمجة أقوى عندما يعيدون استخدام ما تعلّموه **في مستودعك**. ذاكرة الجلسة (mem0، claude-mem، الملاحظات) ممتازة للتراكم — لكن الذاكرة الخام محفّز سيئ للتحميل التلقائي:

- تخلط الحقائق الدائمة مع تصحيح أخطاء لمرة واحدة
- تتقادم عندما تتحرّك الشيفرة
- لا تعلّم الوكيل *متى* يحمّل المعرفة

**Agent Skills** تحلّ الاكتشاف والتحميل التدريجي. **Learn on the Job** هو الجسر المفقود: صَلِّب الأنماط المُتحقَّقة في مهارات، ثم راجعها حتى لا تسمّم الخرائط القديمة المهمة التالية.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## لمن هذا

- الفرق التي تشغّل وكلاء البرمجة **يوميًا** على مستودعات طويلة العمر
- من لدى وكيلهم ذاكرة مشروع بالفعل لكن لا يحوّلها إلى مهارات قابلة لإعادة الاستخدام
- الصائنون الذين يريدون مهارات **تشير إلى ملفات حيّة**، لا نسخًا بأسلوب ويكي تنحرف
- من ينشرون مهارات في إعدادات متعددة الوكلاء (`.agents/skills` / `.claude/skills`)

## الميزات

- **حلقة مهارتين** — التعلّم (`distill-skill`) ونسيان ما هو خاطئ (`skill-audit`)
- **التحقق من الملفات الحيّة** — كل ادّعاء جوهري يُفحص مقابل الشجرة الحالية
- **سجلّ المصدر** — إشارة انحراف رخيصة (`source_of_truth` + `last_verified_git`)
- **ذاكرة بلا ارتباط بخلفية معيّنة** — mem0 أو claude-mem أو ملاحظات بسيطة؛ تتوقف نظيفًا إن لم يوجد شيء
- **قابلة للنقل** — بلا معرّفات أدوات خاصة بمضيف؛ تعمل عبر عملاء Agent Skills
- **آمنة افتراضيًا** — المراجعة تقرير فقط ما لم تمرّر `--fix`؛ بلا حذف صامت
- **رفض صارم لوضع خاطئ** — فضّل الشيفرة/الإعداد/الاختبارات على اختراع مهارة
- **إفصاح تدريجي** — أجسام `SKILL.md` نحيفة؛ التفاصيل في `references/`

## التثبيت

### الموصى به

```bash
npx skills add alexio777/learn-on-the-job
```

### مهارات محدّدة فقط

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### تثبيت عام (كل المشاريع)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### استهداف وكلاء محدّدين

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### سرد محتويات الحزمة (دون تثبيت)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### استخدام لمرة واحدة دون تثبيت

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### من نسخة محلية

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### التحديث لاحقًا

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## المتطلبات المسبقة

| المتطلب | السبب |
|---------|-------|
| **مستودع Git** | السجلّ يخزّن SHA قصيرة؛ الانحراف يستخدم `git log` |
| **ذاكرة المشروع** | شيء يقرأه distill (انظر أدناه) |
| **مضيف Agent Skills** | Claude Code، Codex، Cursor، Kimi، Grok، OpenCode، … |

### خلفيات الذاكرة (الأولى المتاحة تفوز)

1. **mem0** (أو MCP/API مشابه لذاكرة المشروع) — صفِّ على هذا المستودع
2. **claude-mem** / مخزن ملاحظات محلي
3. **ملاحظات نظام الملفات** — `MEMORY.md`، `docs/memory/`، نصوص الجلسات التي تشير إليها

إذا لم يُنتج شيء ذكريات في نطاق المشروع، يتوقّف `distill-skill` **بنظافة** ويُبلّغ عمّا بحث عنه. لا يخترع ذكريات أبدًا.

## البداية السريعة

1. اعمل في مستودع لعدة جلسات مع تفعيل الذاكرة (أو الصق ملاحظات الجلسة).
2. اطلب من الوكيل تشغيل **distill-skill**:

   > استخرج مهارة حول كيفية نشر هذا التطبيق.

   أو وضع الدفعة (بدون موضوع):

   > شغّل distill-skill في وضع الدفعة لكل مجموعة ذاكرة كثيفة.

3. راجع `.agents/skills/<name>/SKILL.md` المقترح وإدخال السجلّ. نفّذ commit عندما ترضى.
4. بعد مزيد من العمل، شغّل **skill-audit**:

   > راجع مهارات المستودع بحثًا عن التعفّن.

5. للتصحيح الميكانيكي فقط:

   > skill-audit --fix

6. لتحديث المحتوى، نفّذ المتابعات المطبوعة:

   > distill-skill deploy-wrangler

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

### قواعد صارمة (كلا المهارتين)

1. **الذاكرة خام؛ المهارات منسّقة.** لا تُفرغ الذاكرة حرفيًا أبدًا.
2. **تحقّق مقابل الملفات الحيّة.** الادّعاءات غير المُتحقَّقة تصبح تحفّظات لا تأكيدات.
3. **المراجعة تكتشف؛ distill يعيد التحقق.** المراجعة لا تعيد كتابة أجسام المهارات بصمت.
4. **رفض صارم لوضع خاطئ.** فضّل الشيفرة/الإعداد/الاختبارات على اختراع مهارة.
5. **بوابة مراجعة بشرية.** لا تنفّذ commit صامتًا للمهارات المستخرجة.

## مرجع المهارات

### distill-skill

**متى تُستخدم:** صَلِّب الذاكرة في مهارات تُحمَّل تلقائيًا؛ مرور learn-on-the-job؛ حوّل الأنماط المتكرّرة إلى `SKILL.md`.

| الوضع | الإدخال | السلوك |
|-------|---------|--------|
| فردي | موضوع أو اسم مهارة | استخراج مهارة واحدة |
| دفعة | موضوع فارغ | كل مجموعة كثيفة (الحد: خطّط أولًا إذا >5 مهارات) |

**الأنبوب:** حدّد الذاكرة → جمّع → أزل التكرار/سمِّ (NEW/UPDATE/SKIP/PRUNE) → اسحب وعلِّم → تحقّق حيًّا → اكتب → السجلّ → بوابة keep-iff-improves → تقرير.

**التسميات:**

| التسمية | الإجراء |
|---------|---------|
| NEW | إنشاء `SKILL.md` |
| UPDATE | إعادة كتابة مضغوطة (بدون إلحاق / بدون «Recent updates») |
| SKIP | اترك كما هي |
| PRUNE | اقترح الحذف (بدون `rm` صامت) |

**يكتب:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

إذا كان المستودع يستخدم `.claude/skills/` بالفعل، تُستخدم تلك الشجرة ومسار السجلّ المطابق. **شجرة واحدة لكل مستودع — بلا كتابة مزدوجة.**

التفاصيل: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) و`references/` الخاصة بها.

### skill-audit

**متى تُستخدم:** مراجعة / تحديث / تقليم المهارات؛ فحص التعفّن؛ تصنيف KEEP/REFRESH/MERGE/PRUNE.

| الراية | المعنى |
|--------|--------|
| `--report-only` | لا يكتب أبدًا (الافتراضي لتشغيلات متعددة المهارات) |
| `--fix` | تصحيح ميكانيكي + تضييق الوصف + PRUNE المؤكَّدة فقط |
| `--changed-since <ref>` | فقط المهارات التي تغيّرت مصادرها منذ `<ref>` |

**التسميات الأساسية:**

| التسمية | المعنى | إعادة كتابة المحتوى |
|---------|--------|---------------------|
| KEEP | المصادر نظيفة، المحفّز واضح | — |
| REFRESH | انحراف أو ادّعاءات قديمة | شغّل `distill-skill <name>` |
| MERGE | تداخل على المصادر نفسها | المستخدم يختار المالك |
| PRUNE | الموضوع اختفى | أكّد الحذف + إسقاط من السجلّ |

**رايات جانبية** (لا تستبدل التسمية الأساسية أبدًا): `prime?`، `untested-gate?`، رايات استخدام اختيارية `never-loaded` / `hot-but-flagged`.

التفاصيل: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## سجلّ المصدر

ملف جانبي (أبدًا تحت `skills/`، حتى لا يُحمَّل تلقائيًا):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| الحقل | الغرض |
|-------|-------|
| `source_of_truth` | الملفات الحيّة التي تخطّطها المهارة — إشارة انحراف رخيصة |
| `last_verified_git` | SHA قصيرة عند آخر تأكيد للادّعاءات |
| `source_memory_ids` | المصدر عائدًا إلى الذاكرة |
| `behavior_tested` | نتيجة RED/GREEN اختيارية لمهارات الانضباط |

المخطط الكامل: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
مثال: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## شكل المهارة المستخرجة الجيدة

- **Description** = محفّز تحميل تلقائي دقيق (مهام، ملفات، أفعال) — لا تفريغ لمسار العمل
- **الجسم** = خريطة + خطوات + فخاخ؛ فضّل الروابط إلى ملفات حيّة على المحتوى المنسوخ
- **ميزانية الأسطر** = الهدف 40–90 سطرًا؛ تحذير بعد 120؛ قسّم بعد ~160
- **خريطة مقابل انضباط** = خرائط الحقائق تحتاج تحققًا حيًّا؛ قواعد البوابة قد تستخدم RED/GREEN اختياريًا

القالب: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
عينة: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## هيكل الحزمة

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

## توافق المضيفين

| أمثلة المضيفين | مسار مهارات المشروع النموذجي |
|----------------|------------------------------|
| Amp، Cursor، Codex، Gemini CLI، Kimi، Cline، … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| مهارات المستخدم العامة | `~/.agents/skills/`، `~/.claude/skills/`، … |

`npx skills add` يثبّت في الوكلاء الذين تختارهم. يكتب Distill مهارات **محلية للمشروع** حتى يمكن عمل commit لها ومشاركتها مع الفريق.

## الأمان والخصوصية

- **غير مدمّر افتراضيًا** — skill-audit تقرير فقط ما لم تمرّر `--fix`
- **لا يعدّل أبدًا مهارات المستخدم العامة** — يبلّغ عن التداخل فقط
- **لا يحذف أبدًا أدلة المهارات دون تأكيد**
- **بلا commit صامت** — بوابة مراجعة بشرية على مخرجات distill
- **الذاكرة تبقى لك** — هذه الحزمة تقدّم تعليمات فقط؛ لا تتصل بخادم خارجي
- **RED/GREEN السلوكي** اختياري عندما يفتقر المضيف إلى وكلاء فرعيين (راية `untested-gate?`)

لا تضع أسرارًا في المهارات المستخرجة. فضّل مؤشرات إلى *أسماء* متغيرات البيئة، لا القيم.

## الأسئلة الشائعة

**هل أحتاج mem0؟**  
لا. أي سطح ذاكرة يعمل، بما في ذلك الملاحظات الملصقة. بدون مصدر ذاكرة، يتوقّف distill برسالة واضحة.

**هل سيستبدل مهاراتي الحالية؟**  
فقط المهارات التي تختارها لـ UPDATE أثناء distill. المراجعة لا تعيد كتابة الأجسام أبدًا؛ REFRESH يعيد دائمًا إلى distill.

**أين يجب أن تعيش المهارات؟**  
فضّل `.agents/skills/` للمستودعات متعددة الوكلاء. ابقَ متسقًا مع الشجرة التي يستخدمها فريقك بالفعل.

**لماذا المهارة القديمة أسوأ من عدم وجود مهارة؟**  
التحميل التلقائي يحقن خريطة خاطئة في سياق الوكيل عند المهام المطابقة. skill-audit موجود لاصطياد ذلك.

**هل يمكنني استخدام مهارة واحدة فقط من الاثنتين؟**  
نعم، لكن الحلقة أضعف. Distill بلا مراجعة يكدّس التعفّن؛ المراجعة بلا distill لا تملك محتوى عالي الجودة للصيانة.

**هل هذا مرتبط بـ Anthropic / Vercel / OpenAI؟**  
لا. يتبع تنسيق [Agent Skills](https://agentskills.io) المفتوح ويُثبَّت عبر CLI المجتمع `npx skills`.

## التطوير

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

ملاحظات المساهمين: [AGENTS.md](../../AGENTS.md). سجلّ التغييرات: [CHANGELOG.md](../../CHANGELOG.md).

### إرشادات التحرير

1. أبقِ كل `skills/*/SKILL.md` نحيفًا؛ ضع العمق في `references/`.
2. الأوصاف **محفّزات فقط** — لا تفريغ لمسار العمل في frontmatter.
3. ابقَ قابلاً للنقل: بلا معرّفات أدوات المضيف، بلا مسارات منزل مطلقة.
4. يجب أن يساوي `name` في frontmatter اسم المجلد الأب.
5. ارفع `metadata.version` و`CHANGELOG.md` عند تغييرات مرئية للمستخدم.
6. العروض التجريبية تحت `examples/`، أبدًا تحت `skills/` (وإلا تُثبَّت).

### تحديث الترجمات

الإنجليزية (`README.md`) هي مصدر الحقيقة. الترجمات في `docs/i18n/README.<lang>.md`. عند تغيير وثائق المستخدم، حدّث الإنجليزية أولًا، ثم أعد تنشيط الترجمات.

## الترخيص

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## ذات صلة

- [مواصفة Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — اكتشاف المهارات وتثبيتها
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [هذه الحزمة على GitHub](https://github.com/alexio777/learn-on-the-job)
