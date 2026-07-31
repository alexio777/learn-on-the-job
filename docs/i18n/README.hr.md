# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Jezici:**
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
**Hrvatski** ·
[Ελληνικά](README.el.md) ·
[Dansk](README.da.md) ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[svi prijevodi](README.md)

---

Vještine za agente koje pretvaraju **memoriju projekta u kurirane, automatski učitane vještine** — i sprječavaju da te vještine istrunu.

Većina sustava memorije samo **gomila**. Pamte sve: slijepe ulice, privremene hakove, zastarjele zaključke. Ovaj paket zatvara petlju s dvije komplementarne vještine:

| Vještina | Uloga |
|----------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memorija → verificirani `SKILL.md` + knjiga porijekla (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Odstupanje / preklapanje / naduvanje → **KEEP · REFRESH · MERGE · PRUNE** |

Radi s bilo kojim [Agent Skills](https://agentskills.io)–kompatibilnim domaćinom: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot i sličnima. Instalacija jednom putem [`npx skills`](https://github.com/vercel-labs/skills); otkrivanje na [skills.sh](https://skills.sh).

## Zašto ovo postoji

Kodni agenti postaju pametniji kad mogu ponovno iskoristiti ono što su naučili **u tvom repozitoriju**. Memorija sesije (mem0, claude-mem, bilješke) dobra je za gomilanje — ali sirova memorija je loš okidač automatskog učitavanja:

- miješa trajne činjenice s jednokratnim otklanjanjem grešaka
- zastarijeva kad se kod pomakne
- ne uči agenta *kada* učitati znanje

**Agent Skills** rješavaju otkrivanje i progresivno učitavanje. **Learn on the Job** je nedostajući most: kristalizira verificirane obrasce u vještine, zatim ih revidira da zastarjele karte ne otruju sljedeći zadatak.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Za koga je

- Timove koji **svakodnevno** pokreću kodne agente na dugovječnim repozitorijima
- Svakoga čiji agent već čuva projektnu memoriju, ali je nikad ne pretvara u višekratno upotrebljive vještine
- Održavatelje koji žele vještine koje **pokazuju na žive datoteke**, a ne wiki-kopije koje se razilaze
- Ljude koji isporučuju vještine u višeagentske postave (`.agents/skills` / `.claude/skills`)

## Značajke

- **Petlja dviju vještina** — učenje (`distill-skill`) i zaboravljanje krivog (`skill-audit`)
- **Provjera na živim datotekama** — svaka nosiva tvrdnja se provjerava naspram trenutnog stabla
- **Knjiga porijekla** — jeftin signal odstupanja (`source_of_truth` + `last_verified_git`)
- **Memorija neovisna o pozadini** — mem0, claude-mem ili obične bilješke; čisto staje ako nema izvora
- **Prijenosivo** — bez ID-eva alata vezanih uz jednog domaćina; radi preko Agent Skills klijenata
- **Sigurno po zadanom** — revizija je samo izvještaj dok ne proslijediš `--fix`; bez tihih brisanja
- **Tvrdo odbijanje krivog smještaja** — radije kod/konfiguracija/testovi nego izmišljanje vještine
- **Progresivno otkrivanje** — vitka tijela `SKILL.md`; detalji u `references/`

## Instalacija

### Preporučeno

```bash
npx skills add alexio777/learn-on-the-job
```

### Samo određene vještine

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globalna instalacija (svi projekti)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Ciljanje određenih agenata

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Popis sadržaja paketa (bez instalacije)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Jednokratna upotreba bez instalacije

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Iz lokalnog klona

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Kasnije ažuriranje

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Preduvjeti

| Zahtjev | Zašto |
|---------|-------|
| **Git repozitorij** | Knjiga sprema kratke SHA; odstupanje koristi `git log` |
| **Projektna memorija** | Nešto što distill čita (vidi dolje) |
| **Domaćin Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Pozadine memorije (prva dostupna pobjeđuje)

1. **mem0** (ili sličan MCP/API projektne memorije) — filtriraj na ovaj repozitorij
2. **claude-mem** / lokalna pohrana opažanja
3. **Datotečne bilješke** — `MEMORY.md`, `docs/memory/`, prijepisi sesija na koje pokažeš

Ako ništa ne da memorije u opsegu projekta, `distill-skill` **čisto staje** i javlja što je tražio. Nikad ne izmišlja memorije.

## Brzi početak

1. Radi nekoliko sesija u repozitoriju s uključenom memorijom (ili zalijepi bilješke sesije).
2. Zamoli agenta da pokrene **distill-skill**:

   > Destiliraj vještinu o tome kako deployamo ovu aplikaciju.

   Ili paketni način (bez teme):

   > Pokreni distill-skill u paketnom načinu za svaki gusti klaster memorije.

3. Pregledaj predloženi `.agents/skills/<name>/SKILL.md` i unos u knjizi. Commitaj kad si zadovoljan.
4. Nakon više rada pokreni **skill-audit**:

   > Revidiraj vještine repozitorija zbog truljenja.

5. Samo za mehanički lint:

   > skill-audit --fix

6. Za osvježavanje sadržaja pokreni ispisane nastavke:

   > distill-skill deploy-wrangler

## Kako radi petlja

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

### Tvrda pravila (obje vještine)

1. **Memorija je sirova; vještine su kurirane.** Nikad ne istresi memoriju doslovno.
2. **Provjeri naspram živih datoteka.** Neverificirane tvrdnje postaju ograde, ne asercije.
3. **Revizija otkriva; distill ponovno verificira.** Revizija ne prepisuje tiho tijela vještina.
4. **Tvrdo odbijanje smještaja.** Radije kod/konfiguracija/testovi nego izmišljena vještina.
5. **Ljudska vrata pregleda.** Ne commitaj tiho destilirane vještine.

## Referenca vještina

### distill-skill

**Kad koristiti:** kristaliziraj memoriju u automatski učitane vještine; prolaz learn-on-the-job; pretvori ponavljajuće obrasce u `SKILL.md`.

| Način | Ulaz | Ponašanje |
|-------|------|-----------|
| Jedan | Tema ili ime vještine | Destilira jednu vještinu |
| Paket | Prazna tema | Svaki gusti klaster (ako >5 vještina, prvo plan) |

**Cjevovod:** pronađi memoriju → klasteriraj → ukloni duplikate/označi (NEW/UPDATE/SKIP/PRUNE) → izvuci i označi → provjeri uživo → zapiši → knjiga → vrata keep-iff-improves → izvještaj.

**Oznake:**

| Oznaka | Radnja |
|--------|--------|
| NEW | Stvori `SKILL.md` |
| UPDATE | Kompaktno prepisivanje (nikad append / nikad „Recent updates”) |
| SKIP | Ostavi netaknuto |
| PRUNE | Predloži brisanje (bez tihog `rm`) |

**Piše:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Ako repozitorij već koristi `.claude/skills/`, koristi se to stablo + odgovarajuća putanja knjige. **Jedno stablo po repozitoriju — bez dvostrukog pisanja.**

Detalji: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) i njegov `references/`.

### skill-audit

**Kad koristiti:** revidiraj / osvježi / oreži vještine; provjeri truljenje; klasificiraj KEEP/REFRESH/MERGE/PRUNE.

| Zastavica | Značenje |
|-----------|----------|
| `--report-only` | Nikad ne piše (zadano za viševještinske pokrete) |
| `--fix` | Samo mehanički lint + stezanje opisa + potvrđeni PRUNE-ovi |
| `--changed-since <ref>` | Samo vještine čiji su se izvori promijenili od `<ref>` |

**Primarne oznake:**

| Oznaka | Značenje | Prepis sadržaja |
|--------|----------|-----------------|
| KEEP | Izvori čisti, okidač jasan | — |
| REFRESH | Odstupanje ili zastarjele tvrdnje | Pokreni `distill-skill <name>` |
| MERGE | Preklapanje na istim izvorima | Korisnik bira vlasnika |
| PRUNE | Predmet je nestao | Potvrdi brisanje + izbaci iz knjige |

**Bočne zastavice** (nikad ne zamjenjuju primarnu oznaku): `prime?`, `untested-gate?`, opcionalne zastavice upotrebe `never-loaded` / `hot-but-flagged`.

Detalji: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Knjiga porijekla (provenance ledger)

Bočna datoteka (nikad pod `skills/`, da se ne učita automatski):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Polje | Svrha |
|-------|-------|
| `source_of_truth` | Žive datoteke koje vještina mapira — jeftin signal odstupanja |
| `last_verified_git` | Kratki SHA kad su tvrdnje zadnji put potvrđene |
| `source_memory_ids` | Porijeklo natrag u memoriju |
| `behavior_tested` | Opcionalni RED/GREEN ishod za disciplinske vještine |

Puna shema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Primjer: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Kako izgleda dobra destilirana vještina

- **Description** = precizan okidač automatskog učitavanja (zadaci, datoteke, glagoli) — ne ispis tijeka rada
- **Tijelo** = karta + koraci + zamke; radije poveznice na žive datoteke nego kopirani sadržaj
- **Proračun redaka** = cilj 40–90; upozorenje iznad 120; podijeli oko ~160
- **Karta naspram discipline** = karte činjenica trebaju živu provjeru; pravila vrata mogu koristiti opcionalni RED/GREEN

Predložak: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Uzorak: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Raspored paketa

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

## Kompatibilnost domaćina

| Primjeri domaćina | Tipična putanja projektnih vještina |
|-------------------|-------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globalne korisničke vještine | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instalira u agente koje odabereš. Distill **piše** lokalne projektne vještine da se mogu commitati i dijeliti s timom.

## Sigurnost i privatnost

- **Nerazorno po zadanom** — skill-audit je samo izvještaj dok nema `--fix`
- **Nikad ne uređuje globalne korisničke vještine** — samo prijavljuje preklapanje
- **Nikad ne briše direktorije vještina bez potvrde**
- **Bez tihih commitova** — ljudska vrata pregleda na izlazu distill-a
- **Memorija ostaje tvoja** — paket isporučuje samo upute; ne zove kući
- **Ponašajni RED/GREEN** je opcionalan kad domaćin nema podagenata (označeno `untested-gate?`)

Ne stavi tajne u destilirane vještine. Radije pokazivači na *imena* env varijabli, ne vrijednosti.

## Česta pitanja

**Trebam li mem0?**  
Ne. Bilo koja površina memorije radi, uključujući bilješke koje zalijepiš. Bez ikakvog izvora memorije distill staje s jasnom porukom.

**Hoće li prepisati moje postojeće vještine?**  
Samo one koje odabereš za UPDATE tijekom distill-a. Revizija nikad ne prepisuje tijela; REFRESH uvijek vodi natrag kroz distill.

**Gdje bi vještine trebale živjeti?**  
Preferiraj `.agents/skills/` za višeagentske repozitorije. Ostani konzistentan sa stablom koje tvoj tim već koristi.

**Zašto je zastarjela vještina gora od nikakve?**  
Automatsko učitavanje ubrizgava krivu kartu u kontekst agenta na odgovarajućim zadacima. skill-audit postoji da to uhvati.

**Mogu li koristiti samo jednu od dvije vještine?**  
Da, ali petlja je slabija. Distill bez revizije gomila truljenje; revizija bez distill-a nema kvalitetan sadržaj za održavanje.

**Je li ovo povezano s Anthropic / Vercel / OpenAI?**  
Ne. Prati otvoreni format [Agent Skills](https://agentskills.io) i instalira se preko zajedničkog CLI-ja `npx skills`.

## Razvoj

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Bilješke za suradnike: [AGENTS.md](../../AGENTS.md). Dnevnik promjena: [CHANGELOG.md](../../CHANGELOG.md).

### Smjernice za uređivanje

1. Drži svaki `skills/*/SKILL.md` vitkim; dubinu stavi u `references/`.
2. Opisi su **samo okidači** — bez ispisa tijeka rada u frontmatteru.
3. Ostani prijenosiv: bez ID-eva alata domaćina, bez apsolutnih home putanja.
4. `name` u frontmatteru mora biti jednak imenu nadređenog direktorija.
5. Podigni `metadata.version` i ažuriraj `CHANGELOG.md` pri promjenama vidljivim korisniku.
6. Demoi žive pod `examples/`, nikad pod `skills/` (inače se instaliraju).

### Ažuriranje prijevoda

Engleski (`README.md`) je izvor istine. Prijevodi žive u `docs/i18n/README.<lang>.md`. Kad mijenjaš dokumentaciju vidljivu korisniku, prvo ažuriraj engleski, zatim osvježi prijevode.

## Licenca

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Povezano

- [Specifikacija Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — otkrij i instaliraj vještine
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Ovaj paket na GitHubu](https://github.com/alexio777/learn-on-the-job)
