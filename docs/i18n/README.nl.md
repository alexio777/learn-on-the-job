# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Talen:**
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
**Nederlands** ·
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
[alle vertalingen](README.md)

---

Agent-skills die **projectgeheugen omzetten in gecureerde, automatisch ladende skills** — en voorkomen dat die skills verrotten.

De meeste geheugensystemen **stapelen alleen**. Ze onthouden alles: doodlopende paden, tijdelijke hacks, verouderde conclusies. Dit pakket sluit de lus met twee complementaire skills:

| Skill | Rol |
|-------|-----|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Geheugen → geverifieerd `SKILL.md` + herkomstboek (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / overlapping / opgeblazenheid → **KEEP · REFRESH · MERGE · PRUNE** |

Werkt met elke [Agent Skills](https://agentskills.io)-compatibele host: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot en soortgelijke. Eenmalig installeren via [`npx skills`](https://github.com/vercel-labs/skills); ontdekken op [skills.sh](https://skills.sh).

## Waarom dit bestaat

Codeeragents worden slimmer wanneer ze kunnen hergebruiken wat ze **in jouw repo** hebben geleerd. Sessiegeheugen (mem0, claude-mem, notities) is uitstekend voor accumulatie — maar ruw geheugen is een slechte trigger voor automatisch laden:

- het mengt duurzame feiten met eenmalige debugging
- het veroudert wanneer de code verandert
- het leert de agent niet *wanneer* kennis geladen moet worden

**Agent Skills** lossen ontdekking en progressief laden op. **Learn on the Job** is de ontbrekende brug: kristalliseer geverifieerde patronen tot skills, en audit ze daarna zodat verouderde kaarten de volgende taak niet vergiftigen.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Voor wie het is

- Teams die **dagelijks** codeeragents draaien op langlevende repo’s
- Iedereen wiens agent al projectgeheugen bijhoudt maar dat nooit omzet in herbruikbare skills
- Maintainers die skills willen die **naar live bestanden wijzen**, geen wiki-achtige copy-paste die wegdrijft
- Mensen die skills leveren aan multi-agent setups (`.agents/skills` / `.claude/skills`)

## Functies

- **Twee-skills-lus** — leren (`distill-skill`) en vergeten wat fout is (`skill-audit`)
- **Verificatie tegen live bestanden** — elke dragende claim wordt gecontroleerd tegen de huidige tree
- **Herkomstboek (provenance ledger)** — goedkoop driftsignaal (`source_of_truth` + `last_verified_git`)
- **Backend-agnostisch geheugen** — mem0, claude-mem of gewone notities; stopt veilig als er niets is
- **Draagbaar** — geen host-specifieke tool-ID’s; werkt over Agent Skills-clients
- **Standaard veilig** — audit is alleen rapportage tenzij je `--fix` doorgeeft; geen stille deletes
- **Hard fail bij plaatsing** — prefereert code/config/tests boven het fabriceren van een skill
- **Progressieve disclosure** — slanke `SKILL.md`-bodies; detail in `references/`

## Installatie

### Aanbevolen

```bash
npx skills add alexio777/learn-on-the-job
```

### Alleen specifieke skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globale installatie (alle projecten)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Specifieke agents targeten

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Inhoud van het pakket tonen (zonder installatie)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Eenmalig gebruik zonder installatie

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Vanaf een lokale checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Later bijwerken

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Vereisten

| Vereiste | Waarom |
|----------|--------|
| **Git-repository** | Ledger bewaart korte SHA’s; drift gebruikt `git log` |
| **Projectgeheugen** | Iets wat distill kan lezen (zie hieronder) |
| **Agent Skills-host** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Geheugenbackends (eerste beschikbare wint)

1. **mem0** (of vergelijkbare project-memory MCP/API) — filter op deze repo
2. **claude-mem** / lokale observation store
3. **Bestandsnotities** — `MEMORY.md`, `docs/memory/`, sessietranscripts waarnaar je wijst

Als niets project-scoped geheugen oplevert, stopt `distill-skill` **netjes** en rapporteert wat het heeft gezocht. Het verzint nooit geheugen.

## Snelstart

1. Werk een paar sessies in een repo met geheugen aan (of plak sessienotities).
2. Vraag de agent om **distill-skill** te draaien:

   > Distilleer een skill over hoe we deze app deployen.

   Of batchmodus (geen onderwerp):

   > Run distill-skill in batchmodus voor elk dicht geheugencluster.

3. Beoordeel het voorgestelde `.agents/skills/<name>/SKILL.md` en de ledger-entry. Commit als je tevreden bent.
4. Na meer werk, draai **skill-audit**:

   > Audit onze repo-skills op rotting.

5. Alleen voor mechanische lint:

   > skill-audit --fix

6. Voor inhoudelijke verversing, voer de afgedrukte vervolgstappen uit:

   > distill-skill deploy-wrangler

## Hoe de lus werkt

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

### Harde regels (beide skills)

1. **Geheugen is ruw; skills zijn gecureerd.** Dump geheugen nooit letterlijk.
2. **Verifieer tegen live bestanden.** Ongeverifieerde claims worden voorbehouden, geen stellingen.
3. **Audit detecteert; distill herverifieert.** Audit herschrijft skill-bodies niet stilletjes.
4. **Hard fail bij plaatsing.** Prefereer code/config/tests boven het fabriceren van een skill.
5. **Menselijke review-poort.** Commit gedistilleerde skills niet stilzwijgend.

## Skillreferentie

### distill-skill

**Wanneer te gebruiken:** geheugen kristalliseren tot automatisch ladende skills; learn-on-the-job-pass; herhaalde patronen omzetten in `SKILL.md`.

| Modus | Invoer | Gedrag |
|-------|--------|--------|
| Single | Onderwerp of skillnaam | Distilleert één skill |
| Batch | Leeg onderwerp | Elk dicht cluster (cap: plan eerst als >5 skills) |

**Pipeline:** zoek geheugen → cluster → dedup/label (NEW/UPDATE/SKIP/PRUNE) → pull & tag → live verifiëren → schrijven → ledger → keep-iff-improves-poort → rapport.

**Labels:**

| Label | Actie |
|-------|-------|
| NEW | Maak `SKILL.md` |
| UPDATE | Compacte herschrijving (nooit append / nooit “Recent updates”) |
| SKIP | Laat ongemoeid |
| PRUNE | Stel delete voor (geen stille `rm`) |

**Schrijft:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Als de repo al `.claude/skills/` gebruikt, worden die tree en het bijbehorende ledger-pad gebruikt. **Eén tree per repo — geen dual-write.**

Details: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) en de bijbehorende `references/`.

### skill-audit

**Wanneer te gebruiken:** skills auditen / verversen / snoeien; rotting controleren; classificeren als KEEP/REFRESH/MERGE/PRUNE.

| Flag | Betekenis |
|------|-----------|
| `--report-only` | Schrijft nooit (standaard bij multi-skill runs) |
| `--fix` | Mechanische lint + description-aanscherping + alleen bevestigde PRUNEs |
| `--changed-since <ref>` | Alleen skills waarvan de bronnen sinds `<ref>` zijn veranderd |

**Primaire labels:**

| Label | Betekenis | Inhoudelijke herschrijving |
|-------|-----------|----------------------------|
| KEEP | Bronnen schoon, trigger scherp | — |
| REFRESH | Drift of verouderde claims | Run `distill-skill <name>` |
| MERGE | Overlapping op dezelfde bronnen | Gebruiker kiest eigenaar |
| PRUNE | Onderwerp is weg | Bevestig delete + ledger drop |

**Zijflags** (vervangen nooit het primaire label): `prime?`, `untested-gate?`, optionele gebruiksflags `never-loaded` / `hot-but-flagged`.

Details: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Herkomstboek (provenance ledger)

Sidecar (nooit onder `skills/`, zodat hij nooit automatisch laadt):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Veld | Doel |
|------|------|
| `source_of_truth` | Live bestanden die de skill mapt — goedkoop driftsignaal |
| `last_verified_git` | Korte SHA toen claims voor het laatst bevestigd werden |
| `source_memory_ids` | Herkomst terug naar geheugen |
| `behavior_tested` | Optionele RED/GREEN-uitkomst voor discipline-skills |

Volledig schema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Voorbeeld: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Hoe een goede gedistilleerde skill eruitziet

- **Description** = precieze auto-load-trigger (taken, bestanden, werkwoorden) — geen workflow-dump
- **Body** = kaart + stappen + valkuilen; liever links naar live bestanden dan gekopieerde inhoud
- **Regelbudget** = doel 40–90 regels; waarschuw na 120; splits na ~160
- **Kaart vs discipline** = feitenkaarten hebben live verificatie nodig; gate-regels mogen optioneel RED/GREEN gebruiken

Sjabloon: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Voorbeeld: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Pakketindeling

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

## Hostcompatibiliteit

| Voorbeelden van hosts | Typisch projectpad voor skills |
|-----------------------|--------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globale gebruikersskills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installeert in de agents die je selecteert. Distill **schrijft** project-lokale skills zodat ze gecommit en met het team gedeeld kunnen worden.

## Veiligheid en privacy

- **Standaard niet-destructief** — skill-audit is alleen rapportage tenzij `--fix`
- **Bewerkt nooit globale gebruikersskills** — rapporteert alleen overlapping
- **Verwijdert nooit skill-mappen zonder bevestiging**
- **Geen stille commits** — menselijke review-poort op distill-output
- **Geheugen blijft van jou** — dit pakket levert alleen instructies; het belt niet naar huis
- **Gedragsmatig RED/GREEN** is optioneel wanneer de host geen subagents heeft (gemarkeerd `untested-gate?`)

Zet geen geheimen in gedistilleerde skills. Prefereer verwijzingen naar *namen* van omgevingsvariabelen, niet naar waarden.

## Veelgestelde vragen

**Heb ik mem0 nodig?**  
Nee. Elke geheugenoppervlakte werkt, inclusief notities die je plakt. Zonder geheugenbron stopt distill met een duidelijke melding.

**Overschrijft dit mijn bestaande skills?**  
Alleen skills die je tijdens distill voor UPDATE selecteert. Audit herschrijft bodies nooit; REFRESH loopt altijd terug via distill.

**Waar horen skills te staan?**  
Prefereer `.agents/skills/` voor multi-agent repo’s. Blijf consistent met de tree die je team al gebruikt.

**Waarom is een verouderde skill erger dan geen skill?**  
Auto-load injecteert een verkeerde kaart in de context van de agent bij matchende taken. skill-audit bestaat om dat te vangen.

**Kan ik maar één van de twee skills gebruiken?**  
Ja, maar de lus is zwakker. Distill zonder audit stapelt rotting op; audit zonder distill heeft niets van hoge kwaliteit om te onderhouden.

**Is dit gelieerd aan Anthropic / Vercel / OpenAI?**  
Nee. Het volgt het open [Agent Skills](https://agentskills.io)-formaat en installeert via de community-CLI `npx skills`.

## Ontwikkeling

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Bijdragersnotities: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Richtlijnen voor bewerken

1. Houd elke `skills/*/SKILL.md` slank; leg diepte in `references/`.
2. Descriptions zijn **alleen triggers** — geen workflow-dumps in frontmatter.
3. Blijf draagbaar: geen host-specifieke tool-ID’s, geen absolute home-paden.
4. `name` in frontmatter moet gelijk zijn aan de naam van de bovenliggende map.
5. Verhoog `metadata.version` en `CHANGELOG.md` bij voor de gebruiker zichtbare wijzigingen.
6. Demo’s horen onder `examples/`, nooit onder `skills/` (anders worden ze geïnstalleerd).

### Vertalingen bijwerken

Engels (`README.md`) is de bron van waarheid. Vertalingen staan in `docs/i18n/README.<lang>.md`. Wijzig eerst de Engelse docs die de gebruiker ziet, en ververs daarna de vertalingen.

## Licentie

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Gerelateerd

- [Agent Skills-specificatie](https://agentskills.io)
- [skills.sh](https://skills.sh) — skills ontdekken en installeren
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Dit pakket op GitHub](https://github.com/alexio777/learn-on-the-job)
