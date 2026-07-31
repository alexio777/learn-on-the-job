# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Kielet:**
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
**Suomi** ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[kaikki käännökset](README.md)

---

Agenttitaidot, jotka muuttavat **projektin muistin** kuratoiduiksi, automaattisesti latautuviksi taidoiksi — ja estävät niitä mätänemästä.

Useimmat muistijärjestelmät vain **keräävät**. Ne muistavat kaiken: umpikujat, tilapäiset kikat, vanhentuneet johtopäätökset. Tämä paketti sulkee silmukan kahdella toisiaan täydentävällä taidolla:

| Taito | Rooli |
|-------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Muisti → varmennettu `SKILL.md` + provenance-ledger |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / päällekkäisyys / turvotus → **KEEP · REFRESH · MERGE · PRUNE** |

Toimii minkä tahansa [Agent Skills](https://agentskills.io) -yhteensopivan isännän kanssa: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot ja vastaavat. Asenna kerran [`npx skills`](https://github.com/vercel-labs/skills) -työkalulla; löydä [skills.sh](https://skills.sh):stä.

## Miksi tämä on olemassa

Koodausagentit vahvistuvat, kun ne voivat käyttää uudelleen oppimaansa **teidän repositoriossanne**. Istuntomuisti (mem0, claude-mem, muistiinpanot) on hyvä keräämiseen — mutta raaka muisti on huono automaattisen latauksen laukaisin:

- se sekoittaa kestävät faktat kertaluonteiseen virheenkorjaukseen
- se vanhenee, kun koodi siirtyy
- se ei opeta agentille, *milloin* tieto ladataan

**Agent Skills** ratkaisevat löytämisen ja progressiivisen latauksen. **Learn on the Job** on puuttuva silta: kiteytä varmennetut kaavat taidoiksi ja auditoi ne, jotta vanhentuneet kartat eivät myrkytä seuraavaa tehtävää.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Kenelle se on

- Tiimeille, jotka ajavat koodausagentteja **päivittäin** pitkäikäisissä repositorioissa
- Kenelle tahansa, jonka agentilla on jo projektin muisti mutta joka ei koskaan tee siitä uudelleenkäytettäviä taitoja
- Ylläpitäjille, jotka haluavat taitoja, jotka **osoittavat live-tiedostoihin**, ei wiki-kopioihin, jotka ajautuvat
- Niille, jotka toimittavat taitoja moniagenttiasennuksiin (`.agents/skills` / `.claude/skills`)

## Ominaisuudet

- **Kahden taidon silmukka** — opi (`distill-skill`) ja unohda väärä (`skill-audit`)
- **Varmennus live-tiedostoja vasten** — jokainen kantava väite tarkistetaan nykyistä puuta vasten
- **Provenance-ledger** — halpa drift-signaali (`source_of_truth` + `last_verified_git`)
- **Backend-riippumaton muisti** — mem0, claude-mem tai pelkät muistiinpanot; pysähtyy turvallisesti, jos mitään ei ole
- **Siirrettävä** — ei isäntäkohtaisia työkalutunnisteita; toimii Agent Skills -asiakkaissa
- **Turvallinen oletuksena** — audit on vain raportti, ellei anna `--fix`; ei hiljaisia poistoja
- **Kova sijoituskieltäytyminen** — suosii koodia/asetuksia/testejä taidon keksimisen sijaan
- **Progressiivinen paljastaminen** — laihat `SKILL.md`-rungot; yksityiskohdat `references/`-hakemistossa

## Asennus

### Suositeltu

```bash
npx skills add alexio777/learn-on-the-job
```

### Vain tietyt taidot

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globaali asennus (kaikki projektit)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Kohdista tiettyihin agentteihin

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Listaa paketin sisältö (ilman asennusta)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Kertakäyttö ilman asennusta

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Paikallisesta checkoutista

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Päivitys myöhemmin

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Edellytykset

| Vaatimus | Miksi |
|----------|-------|
| **Git-repositorio** | Ledger tallentaa lyhyet SHA:t; drift käyttää `git log`ia |
| **Projektin muisti** | Jotain, mitä distill lukee (ks. alla) |
| **Agent Skills -isäntä** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Muistibackendit (ensimmäinen saatavilla oleva voittaa)

1. **mem0** (tai vastaava projektin muisti-MCP/API) — suodata tähän repositorioon
2. **claude-mem** / paikallinen havaintovarasto
3. **Tiedostojärjestelmän muistiinpanot** — `MEMORY.md`, `docs/memory/`, istuntolitteraatit joihin osoitat

Jos mikään ei tuota projektin laajuisia muistoja, `distill-skill` **pysähtyy siististi** ja kertoo, mitä se etsi. Se ei koskaan keksi muistoja.

## Pika-aloitus

1. Työskentele repositoriossa muutama istunto muisti päällä (tai liitä istuntomuistiinpanoja).
2. Pyydä agenttia ajamaan **distill-skill**:

   > Tislaus taidoksi siitä, miten deployaamme tämän sovelluksen.

   Tai erätila (ei aihetta):

   > Aja distill-skill batch-tilassa jokaiselle tiheälle muistiklusterille.

3. Tarkista ehdotettu `.agents/skills/<name>/SKILL.md` ja ledger-merkintä. Commitoi kun olet tyytyväinen.
4. Lisätyön jälkeen aja **skill-audit**:

   > Auditoi repositorion taidot mätänemisen varalta.

5. Vain mekaaninen lint:

   > skill-audit --fix

6. Sisällön päivitykseen aja tulostetut jatkot:

   > distill-skill deploy-wrangler

## Miten silmukka toimii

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

### Kovat säännöt (molemmat taidot)

1. **Muisti on raakaa; taidot ovat kuratoituja.** Älä koskaan dumppaa muistia sanasta sanaan.
2. **Varmenna live-tiedostoja vasten.** Varmistamattomat väitteet muuttuvat varauksiksi, eivät väitteiksi.
3. **Audit havaitsee; distill varmennetaan uudelleen.** Audit ei hiljaa kirjoita taitojen runkoja uudelleen.
4. **Kova sijoituskieltäytyminen.** Suosi koodia/asetuksia/testejä taidon keksimisen sijaan.
5. **Ihmisen tarkistusportti.** Älä silent-commitoi tislattuja taitoja.

## Taitoviite

### distill-skill

**Milloin:** kiteytä muisti automaattisesti latautuviksi taidoiksi; learn-on-the-job-kierros; tee toistuvista kaavoista `SKILL.md`.

| Tila | Syöte | Käyttäytyminen |
|------|-------|----------------|
| Yksi | aihe tai taidon nimi | tislataan yksi taito |
| Erä | tyhjä aihe | jokainen tiheä klusteri (katto: suunnittele ensin jos >5 taitoa) |

**Putki:** etsi muisti → klusteroi → dedup/merkitse (NEW/UPDATE/SKIP/PRUNE) → hae & merkitse → varmenna livenä → kirjoita → ledger → keep-iff-improves-portti → raportti.

**Merkinnät:**

| Merkintä | Toiminto |
|----------|----------|
| NEW | Luo `SKILL.md` |
| UPDATE | Tiivis uudelleenkirjoitus (ei koskaan append / ei koskaan «Recent updates») |
| SKIP | Jätä koskemattomaksi |
| PRUNE | Ehdota poistoa (ei hiljaista `rm`) |

**Kirjoittaa:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Jos repositorio käyttää jo `.claude/skills/`-polkua, käytetään sitä puuta + vastaavaa ledger-polkua. **Yksi puu per repositorio — ei dual-write.**

Tiedot: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) ja sen `references/`.

### skill-audit

**Milloin:** auditoi / päivitä / karsi taitoja; tarkista mätäneminen; luokittele KEEP/REFRESH/MERGE/PRUNE.

| Lippu | Merkitys |
|-------|----------|
| `--report-only` | Ei koskaan kirjoita (oletus monen taidon ajoissa) |
| `--fix` | Mekaaninen lint + description-tiivistys + vain vahvistetut PRUNE |
| `--changed-since <ref>` | Vain taidot, joiden lähteet ovat muuttuneet `<ref>` jälkeen |

**Ensisijaiset merkinnät:**

| Merkintä | Merkitys | Sisällön uudelleenkirjoitus |
|----------|----------|-----------------------------|
| KEEP | Lähteet puhtaat, laukaisin terävä | — |
| REFRESH | Drift tai vanhentuneet väitteet | Aja `distill-skill <name>` |
| MERGE | Päällekkäisyys samoilla lähteillä | Käyttäjä valitsee omistajan |
| PRUNE | Kohde on kadonnut | Vahvista poisto + ledger-poisto |

**Sivuliput** (eivät koskaan korvaa ensisijaista merkintää): `prime?`, `untested-gate?`, valinnaiset käyttöliput `never-loaded` / `hot-but-flagged`.

Tiedot: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Provenance-ledger

Sivutiedosto (ei koskaan `skills/`-alla, jotta se ei automaattisesti lataudu):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Kenttä | Tarkoitus |
|--------|-----------|
| `source_of_truth` | Live-tiedostot, joita taito kartoittaa — halpa drift-signaali |
| `last_verified_git` | Lyhyt SHA, kun väitteet viimeksi vahvistettiin |
| `source_memory_ids` | Provenance takaisin muistiin |
| `behavior_tested` | Valinnainen RED/GREEN-tulos kuri-taidoille |

Täysi skeema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Esimerkki: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Miltä hyvä tislattu taito näyttää

- **Description** = tarkka automaattisen latauksen laukaisin (tehtävät, tiedostot, verbit) — ei työnkulun dumpia
- **Runko** = kartta + vaiheet + sudenkuopat; suosi linkkejä live-tiedostoihin kopioidun sisällön sijaan
- **Riviraja** = tavoite 40–90 riviä; varoitus yli 120:n; jaa noin 160:n jälkeen
- **Kartta vs kuri** = faktakartat tarvitsevat live-varmennuksen; porttisäännöt voivat käyttää valinnaista RED/GREENiä

Mallipohja: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Esimerkki: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Paketin rakenne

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

## Isäntäyhteensopivuus

| Isäntäesimerkkejä | Tyypillinen projektin taitopolku |
|-------------------|----------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globaalit käyttäjätaidot | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` asentaa valitsemiisi agentteihin. Distill **kirjoittaa** projektikohtaisia taitoja, jotta ne voidaan commitoida ja jakaa tiimin kanssa.

## Turvallisuus ja yksityisyys

- **Ei-tuhoava oletuksena** — skill-audit on vain raportti, ellei `--fix`
- **Ei koskaan muokkaa käyttäjän globaaleja taitoja** — raportoi vain päällekkäisyyden
- **Ei koskaan poista taitohakemistoja ilman vahvistusta**
- **Ei hiljaisia commiteja** — ihmisen tarkistusportti distill-tulosteelle
- **Muisti pysyy teidän** — tämä paketti toimittaa vain ohjeita; se ei soita kotiin
- **Käyttäytymisen RED/GREEN** on valinnainen, kun isännällä ei ole alagentteja (lippu `untested-gate?`)

Älä laita salaisuuksia tislattuihin taitoihin. Suosi osoittimia env-muuttujien *nimiin*, ei arvoihin.

## Usein kysytyt kysymykset

**Tarvitsenko mem0:n?**  
Ei. Mikä tahansa muistipinta toimii, mukaan lukien liittämäsi muistiinpanot. Ilman muistilähdettä distill pysähtyy selkeällä viestillä.

**Ylikirjoittaako tämä olemassa olevat taitoni?**  
Vain taidot, jotka valitset UPDATE-tilaan distillissä. Audit ei koskaan kirjoita runkoja uudelleen; REFRESH palaa aina distilliin.

**Missä taitojen pitäisi elää?**  
Suosi `.agents/skills/` moniagenttirepositorioissa. Pysy johdonmukaisena puussa, jota tiiminne jo käyttää.

**Miksi vanhentunut taito on pahempi kuin ei taitoa?**  
Automaattinen lataus injektoi väärän kartan agentin kontekstiin sopivissa tehtävissä. skill-audit on olemassa sitä varten.

**Voinko käyttää vain toista kahdesta taidosta?**  
Kyllä, mutta silmukka on heikompi. Distill ilman auditia kerää mätää; audit ilman distilliä ei ylläpidä laadukasta sisältöä.

**Onko tämä sidoksissa Anthropiciin / Verceliin / OpenAI:hin?**  
Ei. Se noudattaa avointa [Agent Skills](https://agentskills.io) -muotoa ja asennetaan yhteisön `npx skills` -CLI:llä.

## Kehitys

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Osallistujan muistiinpanot: [AGENTS.md](../../AGENTS.md). Muutosloki: [CHANGELOG.md](../../CHANGELOG.md).

### Muokkausohjeet

1. Pidä jokainen `skills/*/SKILL.md` laihana; laita syvyys `references/`-hakemistoon.
2. Descriptionit ovat **vain laukaisimia** — ei työnkulun dumppia frontmatteriin.
3. Pysy siirrettävänä: ei isäntäkohtaisia työkalutunnisteita, ei absoluuttisia home-polkuja.
4. Frontmatterin `name` on oltava sama kuin ylähakemiston nimi.
5. Nosta `metadata.version` ja päivitä `CHANGELOG.md` käyttäjälle näkyvissä muutoksissa.
6. Demot elävät `examples/`-alla, ei koskaan `skills/`-alla (muuten ne asennetaan).

### Käännösten päivittäminen

Englanti (`README.md`) on totuuden lähde. Käännökset elävät polussa `docs/i18n/README.<lang>.md`. Kun muutat käyttäjädokumentaatiota, päivitä ensin englanti, sitten käännökset.

## Lisenssi

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Liittyvää

- [Agent Skills -spesifikaatio](https://agentskills.io)
- [skills.sh](https://skills.sh) — löydä ja asenna taitoja
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Tämä paketti GitHubissa](https://github.com/alexio777/learn-on-the-job)
