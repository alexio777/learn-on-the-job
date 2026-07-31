# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Keeled:**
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
**Eesti** ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[kõik tõlked](README.md)

---

Agendi oskused, mis muudavad **projektimälu** kureeritud, automaatselt laetavateks oskusteks — ja takistavad nende mädanemist.

Enamik mälusüsteeme ainult **kogub**. Nad mäletavad kõike: ummikteid, ajutisi häkke, aegunud järeldusi. See pakett sulgeb tsükli kahe teineteist täiendava oskusega:

| Oskus | Roll |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Mälu → kontrollitud `SKILL.md` + päritoluraamat |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Triiv / kattuvus / paisumine → **KEEP · REFRESH · MERGE · PRUNE** |

Töötab mis tahes [Agent Skills](https://agentskills.io)–ühilduva hostiga: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot ja sarnased. Paigalda ühe korra käsuga [`npx skills`](https://github.com/vercel-labs/skills); avasta [skills.sh](https://skills.sh)-st.

## Miks see olemas on

Kodeerimisagendid on targemad, kui nad saavad taaskasutada seda, mida nad **sinu repositooriumis** õppisid. Seansimälu (mem0, claude-mem, märkmed) on hea kogumiseks — aga toores mälu on kehv automaatse laadimise päästik:

- see segab püsivaid fakte ühekordse silumisega
- see vananeb, kui kood liigub
- see ei õpeta agendile, *millal* teadmisi laadida

**Agent Skills** lahendavad avastamise ja järk-järgulise laadimise. **Learn on the Job** on puuduv sild: kristalliseeri kontrollitud mustrid oskusteks, seejärel auditeeri neid, et vananenud kaardid ei mürgitaks järgmist ülesannet.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Kellele see on

- Meeskonnad, kes käitavad kodeerimisagente **igapäevaselt** pikaealistel repositooriumidel
- Kõik, kellel on juba projektimälu, aga kes ei muuda seda kunagi taaskasutatavateks oskusteks
- Haldajad, kes soovivad oskusi, mis **osutavad elavatele failidele**, mitte wiki-stiilis kopeerimist, mis triivib
- Inimesed, kes tarnevad oskusi mitme agendi seadistustesse (`.agents/skills` / `.claude/skills`)

## Omadused

- **Kahe oskuse tsükkel** — õpi (`distill-skill`) ja unusta vale (`skill-audit`)
- **Elavate failide kontroll** — iga kandev väide kontrollitakse praeguse puu vastu
- **Päritoluraamat** — odav triivi signaal (`source_of_truth` + `last_verified_git`)
- **Taustast sõltumatu mälu** — mem0, claude-mem või tavalised märkmed; sulgub ohutult, kui midagi pole
- **Portatiivne** — ilma hostispetsiifiliste tööriista-ID-deta; töötab Agent Skills klientide peal
- **Vaikimisi ohutu** — audit on ainult aruanne, kui ei anna `--fix`; ilma vaiksete kustutusteta
- **Paigutuse range ebaõnnestumine** — eelistab koodi/konfiguratsiooni/teste oskuse leiutamise asemel
- **Järk-järguline avalikustamine** — saledad `SKILL.md` kehad; detailid `references/`-is

## Paigaldamine

### Soovitatav

```bash
npx skills add alexio777/learn-on-the-job
```

### Ainult kindlad oskused

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globaalne paigaldus (kõik projektid)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Sihi kindlaid agente

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Paketi sisu loend (ilma paigalduseta)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Ühekordne kasutus ilma paigaldamata

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Kohalikust kloonist

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Hilisem uuendamine

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Eeltingimused

| Nõue | Miks |
|------|------|
| **Git-repositoorium** | Raamat salvestab lühikesi SHA-sid; triiv kasutab `git log`-i |
| **Projektimälu** | Midagi, mida distill loeb (vt allpool) |
| **Agent Skills host** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Mälu taustad (esimene saadaolev võidab)

1. **mem0** (või sarnane projektimälu MCP/API) — filtreeri sellele repositooriumile
2. **claude-mem** / kohalik vaatluste salvestus
3. **Failisüsteemi märkmed** — `MEMORY.md`, `docs/memory/`, seansikirjed, millele osutad

Kui midagi ei anna projektiulatusega mälestusi, `distill-skill` **peatub puhtalt** ja teatab, mida otsis. See ei leiuta kunagi mälestusi.

## Kiirstart

1. Tööta mõned seansid repositooriumis mäluga sisse lülitatult (või kleebi seansimärkmed).
2. Palu agendil käivitada **distill-skill**:

   > Destilleeri oskus selle kohta, kuidas me seda rakendust juurutame.

   Või partiirežiim (ilma teemata):

   > Käivita distill-skill partiirežiimis iga tiheda mäluklastri jaoks.

3. Vaata üle pakutud `.agents/skills/<name>/SKILL.md` ja raamatu kanne. Tee commit, kui oled rahul.
4. Pärast edasist tööd käivita **skill-audit**:

   > Auditeeri meie repo oskusi mädanemise suhtes.

5. Ainult mehaanilise lindi jaoks:

   > skill-audit --fix

6. Sisu värskendamiseks käivita trükitud järeltoimingud:

   > distill-skill deploy-wrangler

## Kuidas tsükkel töötab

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

### Rangad reeglid (mõlemad oskused)

1. **Mälu on toores; oskused on kureeritud.** Ära kunagi viska mälu sõna-sõnalt maha.
2. **Kontrolli elavate failide vastu.** Kontrollimata väited muutuvad ettevaatusteks, mitte kinnitusteks.
3. **Audit tuvastab; distill kontrollib uuesti.** Audit ei kirjuta oskuste kehasid vaikselt ümber.
4. **Paigutuse range ebaõnnestumine.** Eelista koodi/konfiguratsiooni/teste oskuse leiutamise asemel.
5. **Inimese ülevaatuse värav.** Ära tee destilleeritud oskustest vaikset commitit.

## Oskuste viide

### distill-skill

**Millal kasutada:** kristalliseeri mälu automaatselt laetavateks oskusteks; learn-on-the-job läbiminek; muuda korduvad mustrid `SKILL.md`-ks.

| Režiim | Sisend | Käitumine |
|--------|--------|-----------|
| Üksik | Teema või oskuse nimi | Destilleerib ühe oskuse |
| Partii | Tühi teema | Iga tihe klaster (lagi: planeeri esmalt, kui >5 oskust) |

**Torustik:** leia mälu → grupeeri → deduplikeeri/märgista (NEW/UPDATE/SKIP/PRUNE) → tõmba ja sildista → kontrolli elavalt → kirjuta → raamat → keep-iff-improves värav → aruanne.

**Sildid:**

| Silt | Tegevus |
|------|---------|
| NEW | Loo `SKILL.md` |
| UPDATE | Kompaktne ümberkirjutus (mitte kunagi lisa / mitte kunagi „Recent updates“) |
| SKIP | Jäta puutumata |
| PRUNE | Paku kustutamist (ilma vaikse `rm`-ita) |

**Kirjutab:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Kui repo juba kasutab `.claude/skills/`, kasutatakse seda puud + vastavat raamatu teed. **Üks puu repositooriumi kohta — topeltkirjutust pole.**

Üksikasjad: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) ja selle `references/`.

### skill-audit

**Millal kasutada:** auditeeri / värskenda / kärbi oskusi; kontrolli mädanemist; klassifitseeri KEEP/REFRESH/MERGE/PRUNE.

| Lipp | Tähendus |
|------|----------|
| `--report-only` | Ära kunagi kirjuta (vaikimisi mitme oskuse käitustel) |
| `--fix` | Ainult mehaaniline lint + kirjelduse tihendamine + kinnitatud PRUNE-d |
| `--changed-since <ref>` | Ainult oskused, mille allikad on muutunud alates `<ref>`-st |

**Peamised sildid:**

| Silt | Tähendus | Sisu ümberkirjutus |
|------|----------|---------------------|
| KEEP | Allikad puhtad, päästik selge | — |
| REFRESH | Triiv või vananenud väited | Käivita `distill-skill <name>` |
| MERGE | Kattuvus samadel allikatel | Kasutaja valib omaniku |
| PRUNE | Teema kadunud | Kinnita kustutamine + raamatu eemaldus |

**Kõrvalmärgid** (ei asenda kunagi peamist silti): `prime?`, `untested-gate?`, valikulised kasutusmärgid `never-loaded` / `hot-but-flagged`.

Üksikasjad: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Päritoluraamat (provenance ledger)

Kõrvalfail (mitte kunagi `skills/` all, et see ei laeks automaatselt):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Väli | Eesmärk |
|------|---------|
| `source_of_truth` | Elavad failid, mida oskus kaardistab — odav triivi signaal |
| `last_verified_git` | Lühike SHA, mil väited viimati kinnitati |
| `source_memory_ids` | Päritolu tagasi mällu |
| `behavior_tested` | Valikuline RED/GREEN tulemus distsipliinioskustele |

Täielik skeem: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Näide: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Kuidas hea destilleeritud oskus välja näeb

- **Description** = täpne automaatse laadimise päästik (ülesanded, failid, tegusõnad) — mitte töövoo dump
- **Keha** = kaart + sammud + lõksud; eelista linke elavatele failidele kopeeritud sisu asemel
- **Rea eelarve** = siht 40–90 rida; hoiatus üle 120; jaga ~160 juures
- **Kaart vs distsipliin** = faktikaardid vajavad elavat kontrolli; väravareeglid võivad kasutada valikulist RED/GREEN

Mall: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Näidis: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Paketi paigutus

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

## Hosti ühilduvus

| Hosti näited | Tüüpiline projekti oskuste tee |
|--------------|--------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globaalsed kasutajaoskused | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` paigaldab valitud agentidesse. Distill **kirjutab** projekti kohalikud oskused, et neid saaks commitida ja meeskonnaga jagada.

## Ohutus ja privaatsus

- **Vaikimisi mittehävitav** — skill-audit on ainult aruanne, kui ei anna `--fix`
- **Ei muuda kunagi kasutaja globaalseid oskusi** — ainult teatab kattuvusest
- **Ei kustuta kunagi oskuste katalooge ilma kinnituseta**
- **Ilma vaiksete commitideta** — inimese ülevaatuse värav distilli väljundil
- **Mälu jääb sinu omaks** — see pakett tarnib ainult juhiseid; see ei helista koju
- **Käitumuslik RED/GREEN** on valikuline, kui hostil puuduvad almagendid (märgitud `untested-gate?`)

Ära pane saladusi destilleeritud oskustesse. Eelista osutusi keskkonnamuutujate *nimedele*, mitte väärtustele.

## KKK

**Kas mul on vaja mem0-d?**  
Ei. Iga mälupind töötab, sealhulgas märkmed, mille kleepid. Ilma mälulallikata peatub distill selge teatega.

**Kas see kirjutab mu olemasolevad oskused üle?**  
Ainult oskused, mille valite distillis UPDATE jaoks. Audit ei kirjuta kunagi kehasid ümber; REFRESH suunab alati tagasi distilli.

**Kuhu oskused peaksid minema?**  
Eelista `.agents/skills/` mitme agendi repositooriumide jaoks. Jää järjepidevaks puuga, mida su meeskond juba kasutab.

**Miks on vananenud oskus halvem kui oskuseta?**  
Automaatne laadimine süstib valesse kaarti agendi konteksti sobivatel ülesannetel. skill-audit on selle püüdmiseks.

**Kas saan kasutada ainult ühte kahest oskusest?**  
Jah, aga tsükkel on nõrgem. Distill ilma auditita kogub mädanemist; audit ilma distillita ei oma kvaliteetset sisu, mida hoida.

**Kas see on seotud Anthropic / Vercel / OpenAI-ga?**  
Ei. See järgib avatud [Agent Skills](https://agentskills.io) vormingut ja paigaldatakse kogukonna `npx skills` CLI kaudu.

## Arendus

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Kaastöötaja märkmed: [AGENTS.md](../../AGENTS.md). Muudatuste logi: [CHANGELOG.md](../../CHANGELOG.md).

### Muutmise juhised

1. Hoia iga `skills/*/SKILL.md` saledana; pane sügavus `references/`-i.
2. Kirjeldused on **ainult päästikud** — frontmatteris pole töövoo dumpe.
3. Jää portatiivseks: ilma hostispetsiifiliste tööriista-ID-deta, ilma absoluutsete koduteedeta.
4. `name` frontmatteris peab võrduma vanemkataloogi nimega.
5. Tõsta `metadata.version` ja `CHANGELOG.md` kasutajale nähtavate muudatuste korral.
6. Demod elavad `examples/` all, mitte kunagi `skills/` all (muidu need paigaldatakse).

### Tõlgete uuendamine

Inglise keel (`README.md`) on tõe allikas. Tõlked elavad `docs/i18n/README.<lang>.md`-s. Kui muudad kasutajale nähtavat dokumentatsiooni, uuenda esmalt inglise keelt, seejärel värskenda tõlkeid.

## Litsents

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Seotud

- [Agent Skills spetsifikatsioon](https://agentskills.io)
- [skills.sh](https://skills.sh) — avasta ja paigalda oskusi
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [See pakett GitHubis](https://github.com/alexio777/learn-on-the-job)
