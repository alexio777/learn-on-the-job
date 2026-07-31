# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Lingwi:**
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
**Malti** ·
[it-traduzzjonijiet kollha](README.md)

---

Ħiliet tal-aġenti li jibdlu **l-memorja tal-proġett** f’ħiliet kurati li jitgħabbew awtomatikament — u jżommuhom milli jħassru.

Il-biċċa l-kbira tas-sistemi tal-memorja biss **jakkumulaw**. Jiftakru kollox: impassi, hacks temporanji, konklużjonijiet skaduti. Dan il-pakkett jagħlaq iċ-ċiklu b’żewġ ħiliet komplementari:

| Ħila | Rwol |
|------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memorja → `SKILL.md` verifikat + ktieb tal-provenjenza |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / overlap / bloat → **KEEP · REFRESH · MERGE · PRUNE** |

Jaħdem ma’ kwalunkwe host kompatibbli ma’ [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot u sħabhom. Installa darba b’[`npx skills`](https://github.com/vercel-labs/skills); skopri fuq [skills.sh](https://skills.sh).

## Għaliex jeżisti dan

L-aġenti tal-kodifikazzjoni jsiru aktar intelliġenti meta jistgħu jerġgħu jużaw dak li tgħallmu **fir-repożitorju tiegħek**. Il-memorja tas-sessjoni (mem0, claude-mem, noti) hija tajba għall-akkumulazzjoni — imma l-memorja mhux ipproċessata hija trigger ħażin għat-tgħabija awtomatika:

- tħallat fatti dejjiema ma’ debugging ta’ darba
- tiskadi meta l-kodiċi jiċċaqlaq
- ma tgħallimx lill-aġent *meta* jgħabbi l-għarfien

**Agent Skills** isolvu l-iskoperta u t-tgħabija progressiva. **Learn on the Job** huwa l-pont nieqes: ikkristallizza mudelli verifikati f’ħiliet, imbagħad awditjahom biex mapep skaduti ma jissemmgħux il-kompitu li jmiss.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Għal min hu

- Timijiet li jħaddmu aġenti tal-kodifikazzjoni **kuljum** fuq repożitorji ta’ ħajja twila
- Kull min digà għandu memorja tal-proġett iżda qatt ma jibdilha f’ħiliet li jistgħu jerġgħu jintużaw
- Manutenturi li jridu ħiliet li **jindikaw fajls ħajjin**, mhux kopji stil-wiki li jdriftjaw
- Nies li jibgħatu ħiliet f’setups multi-aġent (`.agents/skills` / `.claude/skills`)

## Karatteristiċi

- **Ċiklu ta’ żewġ ħiliet** — tgħallem (`distill-skill`) u insew dak li hu ħażin (`skill-audit`)
- **Verifika kontra fajls ħajjin** — kull talba importanti tiġi kkontrollata kontra s-siġra kurrenti
- **Ktieb tal-provenjenza** — sinjal ta’ drift irħis (`source_of_truth` + `last_verified_git`)
- **Memorja indipendenti mill-backend** — mem0, claude-mem, jew noti sempliċi; jieqaf b’mod sikur jekk m’hemm xejn
- **Portabbli** — bla IDs ta’ għodod speċifiċi għall-host; jaħdem fuq klijenti Agent Skills
- **Sikur b’mod awtomatiku** — l-awditjar huwa biss rapport sakemm ma tgħaddix `--fix`; bla tħassir sieket
- **Falliment iebes ta’ post** — jippreferi kodiċi/konfigurazzjoni/testijiet milli jivvinta ħila
- **Żvelar progressiv** — korpi rqiqa ta’ `SKILL.md`; dettalji f’`references/`

## Installazzjoni

### Rakkomandat

```bash
npx skills add alexio777/learn-on-the-job
```

### Ħiliet speċifiċi biss

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Installazzjoni globali (il-proġetti kollha)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Iffoka aġenti speċifiċi

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Lista tal-kontenut tal-pakkett (bla installazzjoni)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Użu ta’ darba mingħajr installazzjoni

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Minn klon lokali

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Aġġornament aktar tard

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Prerekwiżiti

| Rekwiżit | Għaliex |
|----------|---------|
| **Repożitorju Git** | Il-ktieb jaħżen SHAs qosra; id-drift juża `git log` |
| **Memorja tal-proġett** | Xi ħaġa li distill jaqra (ara hawn taħt) |
| **Host Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backends tal-memorja (l-ewwel disponibbli jirbaħ)

1. **mem0** (jew MCP/API tal-memorja tal-proġett simili) — iffiltra għal dan ir-repożitorju
2. **claude-mem** / ħażna lokali ta’ osservazzjonijiet
3. **Noti tas-sistema tal-fajls** — `MEMORY.md`, `docs/memory/`, traskrizzjonijiet tas-sessjoni li tindika

Jekk xejn ma jagħti memorji fl-iskop tal-proġett, `distill-skill` **jieqaf nadif** u jirrapporta dak li ffittex. Qatt ma jivvinta memorji.

## Bidu rapidu

1. Aħdem f’repożitorju għal ftit sessjonijiet bil-memorja mixgħula (jew paste noti tas-sessjoni).
2. Staqsi lill-aġent biex imexxi **distill-skill**:

   > Distilla ħila dwar kif ninstallaw din l-app.

   Jew modalità batch (bla suġġett):

   > Mexxi distill-skill f’modalità batch għal kull cluster dens tal-memorja.

3. Irrevedi l-`.agents/skills/<name>/SKILL.md` propost u d-dħul tal-ktieb. Agħmel commit meta tkun kuntent.
4. Wara aktar xogħol, imexxi **skill-audit**:

   > Awditja l-ħiliet tar-repo tagħna għat-taħsir.

5. Għal lint mekkaniku biss:

   > skill-audit --fix

6. Għal aġġornament tal-kontenut, imexxi l-passi ta’ wara stampati:

   > distill-skill deploy-wrangler

## Kif jaħdem iċ-ċiklu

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

### Regoli iebsa (iż-żewġ ħiliet)

1. **Il-memorja hija mhux ipproċessata; il-ħiliet huma kurati.** Qatt tarmi l-memorja letteralment.
2. **Ivverifika kontra fajls ħajjin.** Talbiet mhux verifikati jsiru riżervi, mhux assertjonijiet.
3. **L-awditjar jiskopri; distill jerġa’ jivverifika.** L-awditjar ma jiktebx mill-ġdid korpi tal-ħiliet fis-skiet.
4. **Falliment iebes ta’ post.** Ippreferi kodiċi/konfigurazzjoni/testijiet milli tivvinta ħila.
5. **Bieb ta’ reviżjoni umana.** Toqgħodx tagħmel commit sieket ta’ ħiliet distillati.

## Referenza tal-ħiliet

### distill-skill

**Meta tuża:** ikkristallizza l-memorja f’ħiliet li jitgħabbew awtomatikament; pass learn-on-the-job; ibdel mudelli ripetuti f’`SKILL.md`.

| Modalità | Input | Imġieba |
|----------|-------|---------|
| Singola | Suġġett jew isem tal-ħila | Tiddistilla ħila waħda |
| Batch | Suġġett vojt | Kull cluster dens (limitu: pjan l-ewwel jekk >5 ħiliet) |

**Pipeline:** sib il-memorja → ikklasterizza → dedup/label (NEW/UPDATE/SKIP/PRUNE) → iġbed u tikkettja → ivverifika ħaj → ikteb → ktieb → bieb keep-iff-improves → rapport.

**Tikketti:**

| Tikketta | Azzjoni |
|----------|---------|
| NEW | Oħloq `SKILL.md` |
| UPDATE | Riktura kompatta (qatt ma żżid / qatt „Recent updates“) |
| SKIP | Ħalli mhux mimsusa |
| PRUNE | Ipproponi tħassir (bla `rm` sieket) |

**Jikteb:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Jekk ir-repo diġà juża `.claude/skills/`, tintuża dik is-siġra + il-passaġġ tal-ktieb li jaqbel. **Siġra waħda għal kull repożitorju — bla kitba doppja.**

Dettalji: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) u r-`references/` tagħha.

### skill-audit

**Meta tuża:** awditja / aġġorna / żaqq ħiliet; iċċekkja t-taħsir; ikklassifika KEEP/REFRESH/MERGE/PRUNE.

| Flag | Tifsira |
|------|---------|
| `--report-only` | Qatt ma jikteb (default għal runs multi-ħila) |
| `--fix` | Lint mekkaniku + issikkar tad-deskrizzjoni + PRUNEs ikkonfermati biss |
| `--changed-since <ref>` | Biss ħiliet li s-sorsi tagħhom inbidlu minn `<ref>` |

**Tikketti primarji:**

| Tikketta | Tifsira | Riktura tal-kontenut |
|----------|---------|----------------------|
| KEEP | Sorsi nodfa, trigger ċar | — |
| REFRESH | Drift jew talbiet skaduti | Mexxi `distill-skill <name>` |
| MERGE | Overlap fuq l-istess sorsi | L-utent jagħżel sid |
| PRUNE | Is-suġġett mar | Ikkonferma t-tħassir + tneħħija mill-ktieb |

**Flags sekondarji** (qatt ma jissostitwixxu t-tikketta primarja): `prime?`, `untested-gate?`, flags ta’ użu opzjonali `never-loaded` / `hot-but-flagged`.

Dettalji: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Ktieb tal-provenjenza (provenance ledger)

Fajl ta’ ġenb (qatt taħt `skills/`, biex ma jitgħabbiex awtomatikament):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Qasam | Għan |
|-------|------|
| `source_of_truth` | Fajls ħajjin li l-ħila timmappja — sinjal ta’ drift irħis |
| `last_verified_git` | SHA qasir meta t-talbiet ġew konfermati l-aħħar |
| `source_memory_ids` | Provenjenza lura lejn il-memorja |
| `behavior_tested` | Riżultat RED/GREEN opzjonali għal ħiliet ta’ dixxiplina |

Skema sħiħa: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Eżempju: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Kif tidher ħila distillata tajba

- **Description** = trigger preċiż ta’ tgħabija awtomatika (kompiti, fajls, verbi) — mhux dump ta’ workflow
- **Korp** = mappa + passi + nases; ippreferi links għal fajls ħajjin minn kontenut ikkupjat
- **Baġit tal-linji** = mira 40–90 linja; twissija wara 120; aqsam madwar ~160
- **Mappa vs dixxiplina** = mapep ta’ fatti jeħtieġu verifika ħajja; regoli tal-bieb jistgħu jużaw RED/GREEN opzjonali

Mudell: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Kampjun: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Tqassim tal-pakkett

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

## Kompatibbiltà tal-host

| Eżempji ta’ host | Mogħdija tipika tal-ħiliet tal-proġett |
|------------------|----------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Ħiliet globali tal-utent | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` jinstalla fl-aġenti li tagħżel. Distill **jikteb** ħiliet lokali tal-proġett biex ikunu jistgħu jiġu commitjati u maqsuma mat-tim.

## Sikurezza u privatezza

- **Mhux destruttiv b’mod awtomatiku** — skill-audit huwa biss rapport sakemm ma tgħaddix `--fix`
- **Qatt ma jeditja ħiliet globali tal-utent** — jirrapporta biss overlap
- **Qatt ma jħassar direttorji tal-ħiliet mingħajr konferma**
- **Bla commits siekta** — bieb ta’ reviżjoni umana fuq l-output ta’ distill
- **Il-memorja tibqa’ tiegħek** — dan il-pakkett jibgħat biss istruzzjonijiet; ma jċempelx id-dar
- **RED/GREEN ta’ mġiba** huwa opzjonali meta l-host m’għandux subaġenti (immarkat `untested-gate?`)

Tpoġġix sigrieti f’ħiliet distillati. Ippreferi pointers lejn *ismijiet* ta’ varjabbli ambjentali, mhux valuri.

## Mistoqsijiet frekwenti

**Għandi bżonn mem0?**  
Le. Kwalunkwe wiċċ tal-memorja jaħdem, inkluż noti li tippasteja. Bla sors ta’ memorja, distill jieqaf b’messaġġ ċar.

**Dan se jikteb mill-ġdid il-ħiliet eżistenti tiegħi?**  
Biss ħiliet li tagħżel għal UPDATE waqt distill. L-awditjar qatt ma jikteb mill-ġdid korpi; REFRESH dejjem jirritorna lejn distill.

**Fejn għandhom jgħixu l-ħiliet?**  
Ippreferi `.agents/skills/` għal repożitorji multi-aġent. Ibqa’ konsistenti mas-siġra li t-tim tiegħek diġà juża.

**Għaliex ħila skaduta hija agħar minn ebda ħila?**  
It-tgħabija awtomatika tinjetta mappa ħażina fil-kuntest tal-aġent fuq kompiti li jaqblu. skill-audit jeżisti biex jaqbad dan.

**Nista’ nuża waħda biss miż-żewġ ħiliet?**  
Iva, imma ċ-ċiklu huwa aktar dgħajjef. Distill bla awditjar jakkumula t-taħsir; awditjar bla distill m’għandux kontenut ta’ kwalità għolja x’jżomm.

**Dan huwa affiljat ma’ Anthropic / Vercel / OpenAI?**  
Le. Jsegwi l-format miftuħ [Agent Skills](https://agentskills.io) u jinstalla permezz tal-CLI tal-komunità `npx skills`.

## Żvilupp

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Noti tal-kontributuri: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Linji gwida tal-editjar

1. Żomm kull `skills/*/SKILL.md` irqaq; poġġi l-fond f’`references/`.
2. Id-deskrizzjonijiet huma **triggers biss** — bla dumps ta’ workflow fil-frontmatter.
3. Ibqa’ portabbli: bla IDs ta’ għodod tal-host, bla paths tad-dar assoluti.
4. `name` fil-frontmatter irid ikun ugwali għall-isem tad-direttorju ġenitur.
5. Żid `metadata.version` u `CHANGELOG.md` fuq bidliet viżibbli għall-utent.
6. Id-demos jgħixu taħt `examples/`, qatt taħt `skills/` (jew jiġu installati).

### Aġġornament tat-traduzzjonijiet

L-Ingliż (`README.md`) huwa s-sors tal-verità. It-traduzzjonijiet jgħixu f’`docs/i18n/README.<lang>.md`. Meta tibdel dokumentazzjoni viżibbli għall-utent, aġġorna l-Ingliż l-ewwel, imbagħad aġġorna t-traduzzjonijiet.

## Liċenzja

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relatat

- [Speċifikazzjoni Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — skopri u installa ħiliet
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Dan il-pakkett fuq GitHub](https://github.com/alexio777/learn-on-the-job)
