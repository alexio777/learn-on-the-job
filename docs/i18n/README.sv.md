# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Språk:**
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
**Svenska** ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[alla översättningar](README.md)

---

Agent-skills som förvandlar **projektminne** till kuraterade, automatiskt inlästa skills — och hindrar dem från att ruttna.

De flesta minnessystem **ackumulerar** bara. De kommer ihåg allt: återvändsgränder, tillfälliga hack, föråldrade slutsatser. Det här paketet stänger loopen med två kompletterande skills:

| Skill | Roll |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Minne → verifierad `SKILL.md` + provenance-ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / överlapp / uppblåsthet → **KEEP · REFRESH · MERGE · PRUNE** |

Fungerar med vilken [Agent Skills](https://agentskills.io)-kompatibel värd som helst: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot och liknande. Installera en gång via [`npx skills`](https://github.com/vercel-labs/skills); upptäck på [skills.sh](https://skills.sh).

## Varför det finns

Kodningsagenter blir starkare när de kan återanvända det de lärt sig **i ert repo**. Sessionsminne (mem0, claude-mem, anteckningar) är bra för ackumulering — men rått minne är en dålig auto-load-trigger:

- det blandar hållbara fakta med engångsfelsökning
- det blir inaktuellt när koden flyttar sig
- det lär inte agenten *när* den ska ladda kunskapen

**Agent Skills** löser upptäckt och progressiv inläsning. **Learn on the Job** är den saknade bron: kristallisera verifierade mönster till skills och auditera dem så att inaktuella kartor inte förgiftar nästa uppgift.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Vem det är till för

- Team som kör kodningsagenter **dagligen** på långlivade repos
- Alla vars agent redan sparar projektminne men aldrig gör det till återanvändbara skills
- Underhållare som vill ha skills som **pekar på live-filer**, inte wiki-kopior som driver
- De som levererar skills till multi-agent-upplägg (`.agents/skills` / `.claude/skills`)

## Funktioner

- **Två-skills-loop** — lär dig (`distill-skill`) och glöm det som är fel (`skill-audit`)
- **Verifiering mot live-filer** — varje bärande påstående kontrolleras mot det aktuella trädet
- **Provenance-ledger** — billig driftsignal (`source_of_truth` + `last_verified_git`)
- **Backend-oberoende minne** — mem0, claude-mem eller enkla anteckningar; stannar säkert om inget finns
- **Portabel** — inga värdbundna verktygs-id:n; fungerar över Agent Skills-klienter
- **Säker som standard** — audit är bara rapport om du inte skickar `--fix`; inga tysta raderingar
- **Hård placeringsvägran** — föredrar kod/config/tester framför att hitta på en skill
- **Progressiv avslöjning** — smala `SKILL.md`-kroppar; detaljer i `references/`

## Installation

### Rekommenderat

```bash
npx skills add alexio777/learn-on-the-job
```

### Endast specifika skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Installera globalt (alla projekt)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Rikta in specifika agenter

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Lista paketets innehåll (utan installation)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Engångsanvändning utan installation

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Från en lokal checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Uppdatera senare

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Förutsättningar

| Krav | Varför |
|------|--------|
| **Git-repository** | Ledger lagrar korta SHA:er; drift använder `git log` |
| **Projektminne** | Något för distill att läsa (se nedan) |
| **Agent Skills-värd** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Minnesbackends (första tillgängliga vinner)

1. **mem0** (eller liknande projektminnes-MCP/API) — filtrera till det här repot
2. **claude-mem** / lokal observationslagring
3. **Filsystemanteckningar** — `MEMORY.md`, `docs/memory/`, sessionstranskript du pekar på

Om inget ger projekt-scoped minnen **stannar** `distill-skill` rent och rapporterar vad det letade efter. Det hittar aldrig på minnen.

## Snabbstart

1. Arbeta i ett repo i några sessioner med minne på (eller klistra in sessionsanteckningar).
2. Be agenten köra **distill-skill**:

   > Destillera en skill för hur vi deployar den här appen.

   Eller batchläge (inget ämne):

   > Kör distill-skill i batchläge för varje tät minneskluster.

3. Granska den föreslagna `.agents/skills/<name>/SKILL.md` och ledger-posten. Committa när du är nöjd.
4. Efter mer arbete, kör **skill-audit**:

   > Auditera våra repo-skills för röta.

5. Endast mekanisk lint:

   > skill-audit --fix

6. För innehållsuppdatering, kör de utskrivna uppföljningarna:

   > distill-skill deploy-wrangler

## Hur loopen fungerar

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

### Hårda regler (båda skills)

1. **Minne är rått; skills är kuraterade.** Dumpa aldrig minne ordagrant.
2. **Verifiera mot live-filer.** Overifierade påståenden blir reservationer, inte assertioner.
3. **Audit upptäcker; distill omverifierar.** Audit skriver inte om skill-kroppar i tysthet.
4. **Hård placeringsvägran.** Föredra kod/config/tester framför att hitta på en skill.
5. **Mänsklig granskningsgrind.** Silent-committa inte destillerade skills.

## Skillreferens

### distill-skill

**När:** kristallisera minne till auto-laddande skills; learn-on-the-job-pass; gör upprepade mönster till `SKILL.md`.

| Läge | Indata | Beteende |
|------|--------|----------|
| Enskild | ämne eller skill-namn | destillerar en skill |
| Batch | tomt ämne | varje tät kluster (tak: planera först om >5 skills) |

**Pipeline:** hitta minne → klustra → dedup/etikett (NEW/UPDATE/SKIP/PRUNE) → hämta & tagga → verifiera live → skriv → ledger → keep-iff-improves-grind → rapport.

**Etiketter:**

| Etikett | Åtgärd |
|---------|--------|
| NEW | Skapa `SKILL.md` |
| UPDATE | Kompakt omskrivning (aldrig append / aldrig «Recent updates») |
| SKIP | Lämna orörd |
| PRUNE | Föreslå radering (ingen tyst `rm`) |

**Skriver:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Om repot redan använder `.claude/skills/` används det trädet + matchande ledger-sökväg i stället. **Ett träd per repo — ingen dual-write.**

Detaljer: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) och dess `references/`.

### skill-audit

**När:** auditera / uppdatera / beskära skills; kolla röta; klassificera KEEP/REFRESH/MERGE/PRUNE.

| Flagga | Betydelse |
|--------|-----------|
| `--report-only` | Skriver aldrig (standard för multi-skill-körningar) |
| `--fix` | Mekanisk lint + description-stramning + endast bekräftade PRUNE |
| `--changed-since <ref>` | Endast skills vars källor ändrats sedan `<ref>` |

**Primära etiketter:**

| Etikett | Betydelse | Innehållsomskrivning |
|---------|-----------|----------------------|
| KEEP | Källor rena, trigger skarp | — |
| REFRESH | Drift eller inaktuella påståenden | Kör `distill-skill <name>` |
| MERGE | Överlapp på samma källor | Användaren väljer ägare |
| PRUNE | Ämnet är borta | Bekräfta radering + ledger-drop |

**Sidflaggor** (ersätter aldrig den primära etiketten): `prime?`, `untested-gate?`, valfria användningsflaggor `never-loaded` / `hot-but-flagged`.

Detaljer: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Provenance-ledger

Sidofil (aldrig under `skills/`, så den auto-laddas aldrig):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Fält | Syfte |
|------|-------|
| `source_of_truth` | Live-filer som skillen mappar — billig driftsignal |
| `last_verified_git` | Kort SHA när påståenden senast bekräftades |
| `source_memory_ids` | Provenance tillbaka till minne |
| `behavior_tested` | Valfritt RED/GREEN-utfall för disciplin-skills |

Fullt schema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Exempel: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Så ser en bra destillerad skill ut

- **Description** = precis auto-load-trigger (uppgifter, filer, verb) — inte en workflow-dump
- **Kropp** = karta + steg + fallgropar; föredra länkar till live-filer framför kopierat innehåll
- **Radbudget** = mål 40–90 rader; varning efter 120; dela efter ~160
- **Karta vs disciplin** = faktakartor behöver live-verifiering; grindregler kan använda valfri RED/GREEN

Mall: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Exempel: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Paketlayout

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

## Värdkompatibilitet

| Värdexempel | Typisk projekt-skill-sökväg |
|-------------|-----------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globala användarskills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installerar i de agenter du väljer. Distill **skriver** projektlokala skills så att de kan committas och delas med teamet.

## Säkerhet och integritet

- **Icke-destruktiv som standard** — skill-audit är bara rapport om inte `--fix`
- **Redigerar aldrig användar-globala skills** — rapporterar bara överlapp
- **Raderar aldrig skill-kataloger utan bekräftelse**
- **Inga tysta commits** — mänsklig granskningsgrind på distill-utdata
- **Minnet förblir ert** — paketet levererar bara instruktioner; det ringer inte hem
- **Beteendemässig RED/GREEN** är valfri när värden saknar subagenter (flagga `untested-gate?`)

Lägg inte hemligheter i destillerade skills. Föredra pekare till env-var-*namn*, inte värden.

## Vanliga frågor

**Behöver jag mem0?**  
Nej. Vilken minnesyta som helst fungerar, inklusive anteckningar du klistrar in. Utan minneskälla stannar distill med ett tydligt meddelande.

**Kommer detta att skriva över mina befintliga skills?**  
Bara skills du väljer för UPDATE under distill. Audit skriver aldrig om kroppar; REFRESH går alltid tillbaka via distill.

**Var bör skills ligga?**  
Föredra `.agents/skills/` för multi-agent-repos. Håll er till det träd teamet redan använder.

**Varför är en inaktuell skill värre än ingen?**  
Auto-load injicerar en fel karta i agentens kontext på matchande uppgifter. skill-audit finns för att fånga det.

**Kan jag använda bara en av de två skills?**  
Ja, men loopen blir svagare. Distill utan audit ackumulerar röta; audit utan distill har inget högkvalitativt att underhålla.

**Är detta knutet till Anthropic / Vercel / OpenAI?**  
Nej. Det följer det öppna [Agent Skills](https://agentskills.io)-formatet och installeras via community-CLI:t `npx skills`.

## Utveckling

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Bidragsanteckningar: [AGENTS.md](../../AGENTS.md). Ändringslogg: [CHANGELOG.md](../../CHANGELOG.md).

### Redigeringsriktlinjer

1. Håll varje `skills/*/SKILL.md` smal; lägg djup i `references/`.
2. Descriptions är **bara triggers** — inga workflow-dumpar i frontmatter.
3. Håll er portabla: inga värdspecifika verktygs-id:n, inga absoluta home-sökvägar.
4. `name` i frontmatter måste vara lika med det överordnade katalognamnet.
5. Bumpa `metadata.version` och `CHANGELOG.md` vid användarvända ändringar.
6. Demoinnehåll ligger under `examples/`, aldrig under `skills/` (annars installeras det).

### Uppdatering av översättningar

Engelska (`README.md`) är sanningens källa. Översättningar ligger i `docs/i18n/README.<lang>.md`. När du ändrar användarvänd dokumentation, uppdatera engelska först och fräscha sedan upp översättningarna.

## Licens

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Relaterat

- [Agent Skills-specifikation](https://agentskills.io)
- [skills.sh](https://skills.sh) — upptäck och installera skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Det här paketet på GitHub](https://github.com/alexio777/learn-on-the-job)
