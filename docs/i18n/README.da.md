# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Sprog:**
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
**Dansk** ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[alle oversættelser](README.md)

---

Agent-skills der forvandler **projektets hukommelse** til kuraterede, automatisk indlæste skills — og forhindrer, at de rådner.

De fleste hukommelsessystemer **akkumulerer** bare. De husker alt: blindgyder, midlertidige hacks, forældede konklusioner. Denne pakke lukker sløjfen med to komplementære skills:

| Skill | Rolle |
|-------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Hukommelse → verificeret `SKILL.md` + provenance-ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / overlap / oppustning → **KEEP · REFRESH · MERGE · PRUNE** |

Virker med enhver [Agent Skills](https://agentskills.io)-kompatibel vært: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot og lignende. Installér én gang via [`npx skills`](https://github.com/vercel-labs/skills); find på [skills.sh](https://skills.sh).

## Hvorfor det findes

Kodningsagenter bliver dygtigere, når de kan genbruge det, de har lært **i jeres repo**. Sessionshukommelse (mem0, claude-mem, noter) er god til akkumulering — men rå hukommelse er en dårlig auto-load-trigger:

- den blander varige fakta med engangs-fejlfinding
- den bliver forældet, når koden flytter sig
- den lærer ikke agenten *hvornår* den skal indlæse viden

**Agent Skills** løser opdagelse og progressiv indlæsning. **Learn on the Job** er den manglende bro: krystallisér verificerede mønstre til skills, og auditér dem derefter, så forældede kort ikke forgifter den næste opgave.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Hvem det er til

- Teams der kører kodningsagenter **dagligt** på langlevede repos
- Alle hvis agent allerede holder projekthukommelse, men aldrig laver det om til genbrugelige skills
- Vedligeholdere der vil have skills, som **peger på live-filer**, ikke wiki-kopier der driver
- Folk der leverer skills til multi-agent-opsætninger (`.agents/skills` / `.claude/skills`)

## Funktioner

- **To-skills-sløjfe** — lær (`distill-skill`) og glem det forkerte (`skill-audit`)
- **Verifikation mod live-filer** — hvert bærende claim tjekkes mod det aktuelle træ
- **Provenance-ledger** — billigt driftsignal (`source_of_truth` + `last_verified_git`)
- **Backend-uafhængig hukommelse** — mem0, claude-mem eller simple noter; stopper sikkert hvis intet findes
- **Portabel** — ingen værtsbundne tool-id'er; virker på tværs af Agent Skills-klienter
- **Sikker som standard** — audit er kun rapport, medmindre du giver `--fix`; ingen stille sletninger
- **Hård placeringssvigt** — foretrækker kode/config/tests frem for at opfinde en skill
- **Progressiv afsløring** — slanke `SKILL.md`-kroppe; detaljer i `references/`

## Installation

### Anbefalet

```bash
npx skills add alexio777/learn-on-the-job
```

### Kun specifikke skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Installér globalt (alle projekter)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Målret specifikke agenter

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### List pakkeindhold (uden installation)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Engangsbrug uden installation

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Fra et lokalt checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Opdater senere

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Forudsætninger

| Krav | Hvorfor |
|------|---------|
| **Git-repository** | Ledger gemmer korte SHA'er; drift bruger `git log` |
| **Projekthukommelse** | Noget distill kan læse (se nedenfor) |
| **Agent Skills-vært** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Hukommelsesbackends (første tilgængelige vinder)

1. **mem0** (eller lignende projekt-hukommelses-MCP/API) — filtrér til dette repo
2. **claude-mem** / lokal observationslager
3. **Filsystem-noter** — `MEMORY.md`, `docs/memory/`, sessionstranskripter du peger på

Hvis intet giver projekt-scoped hukommelser, **stopper** `distill-skill` rent og rapporterer, hvad det ledte efter. Det opfinder aldrig hukommelser.

## Hurtig start

1. Arbejd i et repo i et par sessioner med hukommelse tændt (eller indsæt sessionsnoter).
2. Bed agenten køre **distill-skill**:

   > Destillér en skill for, hvordan vi deployer denne app.

   Eller batch-tilstand (intet emne):

   > Kør distill-skill i batch-tilstand for hver tæt hukommelses-cluster.

3. Gennemgå den foreslåede `.agents/skills/<name>/SKILL.md` og ledger-posten. Commit når du er tilfreds.
4. Efter mere arbejde, kør **skill-audit**:

   > Auditér vores repo-skills for råd.

5. Kun mekanisk lint:

   > skill-audit --fix

6. Til indholds-refresh, kør de udskrevne follow-ups:

   > distill-skill deploy-wrangler

## Hvordan sløjfen virker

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

### Hårde regler (begge skills)

1. **Hukommelse er rå; skills er kuraterede.** Dump aldrig hukommelse ordret.
2. **Verificér mod live-filer.** Uverificerede claims bliver forbehold, ikke påstande.
3. **Audit opdager; distill gen-verificerer.** Audit omskriver ikke stille skill-kroppe.
4. **Hård placeringssvigt.** Foretræk kode/config/tests frem for at opfinde en skill.
5. **Menneskelig review-port.** Silent-commit ikke destillerede skills.

## Skill-reference

### distill-skill

**Hvornår:** krystallisér hukommelse til auto-loadende skills; learn-on-the-job-gennemløb; gør gentagne mønstre til `SKILL.md`.

| Tilstand | Input | Adfærd |
|----------|-------|--------|
| Enkelt | emne eller skill-navn | destillerer én skill |
| Batch | tomt emne | hver tæt cluster (cap: plan først hvis >5 skills) |

**Pipeline:** find hukommelse → cluster → dedup/label (NEW/UPDATE/SKIP/PRUNE) → hent & tag → verifikér live → skriv → ledger → keep-iff-improves-port → rapport.

**Labels:**

| Label | Handling |
|-------|----------|
| NEW | Opret `SKILL.md` |
| UPDATE | Kompakt omskrivning (aldrig append / aldrig «Recent updates») |
| SKIP | Lad være urørt |
| PRUNE | Foreslå sletning (ingen stille `rm`) |

**Skriver:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Hvis repoet allerede bruger `.claude/skills/`, bruges det træ + matchende ledger-sti i stedet. **Ét træ pr. repo — ingen dual-write.**

Detaljer: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) og dens `references/`.

### skill-audit

**Hvornår:** auditér / opfrisk / beskær skills; tjek råd; klassificér KEEP/REFRESH/MERGE/PRUNE.

| Flag | Betydning |
|------|-----------|
| `--report-only` | Skriver aldrig (standard for multi-skill-kørsler) |
| `--fix` | Mekanisk lint + description-stramning + kun bekræftede PRUNE |
| `--changed-since <ref>` | Kun skills hvis kilder er ændret siden `<ref>` |

**Primære labels:**

| Label | Betydning | Indholds-omskrivning |
|-------|-----------|----------------------|
| KEEP | Kilder rene, trigger skarp | — |
| REFRESH | Drift eller forældede claims | Kør `distill-skill <name>` |
| MERGE | Overlap på samme kilder | Brugeren vælger ejer |
| PRUNE | Emnet er væk | Bekræft sletning + ledger-drop |

**Side-flags** (erstatter aldrig den primære label): `prime?`, `untested-gate?`, valgfrie brugsflags `never-loaded` / `hot-but-flagged`.

Detaljer: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Provenance-ledger

Sidefil (aldrig under `skills/`, så den aldrig auto-loader):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Felt | Formål |
|------|--------|
| `source_of_truth` | Live-filer skillen mapper — billigt driftsignal |
| `last_verified_git` | Kort SHA da claims sidst blev bekræftet |
| `source_memory_ids` | Provenance tilbage til hukommelse |
| `behavior_tested` | Valgfrit RED/GREEN-resultat for disciplin-skills |

Fuldt skema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Eksempel: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Sådan ser en god destilleret skill ud

- **Description** = præcis auto-load-trigger (opgaver, filer, verber) — ikke et workflow-dump
- **Krop** = kort + trin + faldgruber; foretræk links til live-filer frem for kopieret indhold
- **Linjebudget** = mål 40–90 linjer; advarsel efter 120; split efter ~160
- **Kort vs disciplin** = faktakort kræver live-verifikation; gate-regler kan bruge valgfri RED/GREEN

Skabelon: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Eksempel: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Pakkelayout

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

## Værtskompatibilitet

| Værtseksempler | Typisk projekt-skill-sti |
|----------------|--------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globale brugerskills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installerer i de agenter, du vælger. Distill **skriver** projekt-lokale skills, så de kan committes og deles med teamet.

## Sikkerhed og privatliv

- **Ikke-destruktiv som standard** — skill-audit er kun rapport, medmindre `--fix`
- **Redigerer aldrig bruger-globale skills** — rapporterer kun overlap
- **Sletter aldrig skill-mapper uden bekræftelse**
- **Ingen stille commits** — menneskelig review-port på distill-output
- **Hukommelsen forbliver jeres** — denne pakke leverer kun instruktioner; den ringer ikke hjem
- **Adfærdsmæssig RED/GREEN** er valgfri, når værten mangler subagenter (flag `untested-gate?`)

Læg ikke hemmeligheder i destillerede skills. Foretræk henvisninger til env-var-*navne*, ikke værdier.

## Ofte stillede spørgsmål

**Har jeg brug for mem0?**  
Nej. Enhver hukommelsesflade virker, inkl. noter du indsætter. Uden hukommelseskilde stopper distill med en klar besked.

**Vil dette overskrive mine eksisterende skills?**  
Kun skills du vælger til UPDATE under distill. Audit omskriver aldrig kroppe; REFRESH går altid tilbage gennem distill.

**Hvor bør skills ligge?**  
Foretræk `.agents/skills/` til multi-agent-repos. Bliv konsistent med det træ, jeres team allerede bruger.

**Hvorfor er en forældet skill værre end ingen?**  
Auto-load indsprøjter et forkert kort i agentens kontekst på matchende opgaver. skill-audit findes for at fange det.

**Kan jeg bruge kun én af de to skills?**  
Ja, men sløjfen er svagere. Distill uden audit akkumulerer råd; audit uden distill har intet høj-kvalitetsindhold at vedligeholde.

**Er dette tilknyttet Anthropic / Vercel / OpenAI?**  
Nej. Det følger det åbne [Agent Skills](https://agentskills.io)-format og installeres via community-CLI'en `npx skills`.

## Udvikling

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Bidragsnoter: [AGENTS.md](../../AGENTS.md). Ændringslog: [CHANGELOG.md](../../CHANGELOG.md).

### Retningslinjer for redigering

1. Hold hver `skills/*/SKILL.md` slank; læg dybde i `references/`.
2. Descriptions er **kun triggers** — ingen workflow-dumps i frontmatter.
3. Bliv portabel: ingen værts-specifikke tool-id'er, ingen absolutte home-stier.
4. `name` i frontmatter skal være lig det overordnede mappenavn.
5. Bump `metadata.version` og `CHANGELOG.md` ved brugervendte ændringer.
6. Demoer ligger under `examples/`, aldrig under `skills/` (ellers bliver de installeret).

### Opdatering af oversættelser

Engelsk (`README.md`) er sandhedskilden. Oversættelser ligger i `docs/i18n/README.<lang>.md`. Når du ændrer brugervendt dokumentation, opdater engelsk først, og opfrisk derefter oversættelserne.

## Licens

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relateret

- [Agent Skills-specifikation](https://agentskills.io)
- [skills.sh](https://skills.sh) — opdag og installér skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Denne pakke på GitHub](https://github.com/alexio777/learn-on-the-job)
