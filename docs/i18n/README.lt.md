# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Kalbos:**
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
**Lietuvių** ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[visi vertimai](README.md)

---

Agentų įgūdžiai, kurie **projekto atmintį** paverčia kuruojamais, automatiškai įkeliamais įgūdžiais — ir neleidžia jiems pūti.

Dauguma atminties sistemų tik **kaupia**. Jos prisimena viską: aklavietes, laikinus hacks, pasenusias išvadas. Šis paketas uždaro ciklą dviem viena kitą papildančiomis įgūdžiais:

| Įgūdis | Vaidmuo |
|--------|---------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Atmintis → patikrintas `SKILL.md` + kilmės knyga |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Dreifas / sutapimas / išsipūtimas → **KEEP · REFRESH · MERGE · PRUNE** |

Veikia su bet kuriuo [Agent Skills](https://agentskills.io)–suderinamu hostu: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot ir panašiais. Įdiekite vieną kartą per [`npx skills`](https://github.com/vercel-labs/skills); atraskite [skills.sh](https://skills.sh).

## Kodėl tai egzistuoja

Kodavimo agentai tampa protingesni, kai gali pakartotinai naudoti tai, ko išmoko **jūsų saugykloje**. Sesijos atmintis (mem0, claude-mem, užrašai) tinka kaupimui — bet žalia atmintis yra prastas automatinio įkėlimo trigeris:

- ji maišo ilgalaikius faktus su vienkartiniu derinimo darbu
- ji sensta, kai kodas keičiasi
- ji nemoko agento, *kada* įkelti žinias

**Agent Skills** sprendžia atradimą ir laipsnišką įkėlimą. **Learn on the Job** yra trūkstamas tiltas: kristalizuokite patikrintus modelius į įgūdžius, tada juos audituokite, kad pasenę žemėlapiai nenuodytų kitos užduoties.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Kam tai skirta

- Komandos, kurios **kasdien** paleidžia kodavimo agentus ilgalaikėse saugyklose
- Visi, kurių agentas jau saugo projekto atmintį, bet niekada nepaverčia jos pakartotinai naudojamais įgūdžiais
- Prižiūrėtojai, norintys įgūdžių, kurie **nurodo į gyvus failus**, o ne viki stiliaus kopijas, kurios dreifuoja
- Žmonės, teikiantys įgūdžius kelių agentų sąrankoms (`.agents/skills` / `.claude/skills`)

## Funkcijos

- **Dviejų įgūdžių ciklas** — mokytis (`distill-skill`) ir pamiršti tai, kas neteisinga (`skill-audit`)
- **Patikra pagal gyvus failus** — kiekvienas esminis teiginys tikrinamas pagal dabartinį medį
- **Kilmės knyga** — pigus dreifo signalas (`source_of_truth` + `last_verified_git`)
- **Nuo backend nepriklausoma atmintis** — mem0, claude-mem arba paprasti užrašai; saugiai sustoja, jei nieko nėra
- **Pernešama** — be hostui specifinių įrankių ID; veikia per Agent Skills klientus
- **Saugus pagal numatymą** — auditas yra tik ataskaita, nebent perduodate `--fix`; be tylaus trynimo
- **Griežtas vietos atmetimas** — renkasi kodą/konfigūraciją/testus, o ne įgūdžio išradimą
- **Laipsniškas atskleidimas** — liekni `SKILL.md` kūnai; detalės `references/`

## Diegimas

### Rekomenduojama

```bash
npx skills add alexio777/learn-on-the-job
```

### Tik konkretūs įgūdžiai

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globalus diegimas (visi projektai)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Taikyti konkretiems agentams

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Paketo turinio sąrašas (be diegimo)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Vienkartinis naudojimas be diegimo

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Iš vietinio klono

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Vėlesnis atnaujinimas

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Reikalavimai

| Reikalavimas | Kodėl |
|--------------|-------|
| **Git saugykla** | Knyga saugo trumpus SHA; dreifas naudoja `git log` |
| **Projekto atmintis** | Kažkas, ką distill skaito (žr. žemiau) |
| **Agent Skills hostas** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Atminties backend'ai (pirmas prieinamas laimi)

1. **mem0** (arba panašus projekto atminties MCP/API) — filtruokite šiai saugyklai
2. **claude-mem** / vietinė stebėjimų saugykla
3. **Failų sistemos užrašai** — `MEMORY.md`, `docs/memory/`, sesijų stenogramos, į kurias nurodote

Jei niekas neduoda projekto masto atminčių, `distill-skill` **švariai sustoja** ir praneša, ko ieškojo. Niekada neišgalvoja atminčių.

## Greitas startas

1. Dirbkite saugykloje kelias sesijas su įjungta atmintimi (arba įklijuokite sesijos užrašus).
2. Paprašykite agento paleisti **distill-skill**:

   > Destiliuok įgūdį apie tai, kaip diegiame šią programą.

   Arba paketinis režimas (be temos):

   > Paleisk distill-skill paketiniu režimu kiekvienam tankiam atminties klasteriui.

3. Peržiūrėkite siūlomą `.agents/skills/<name>/SKILL.md` ir knygos įrašą. Commit'inkite, kai esate patenkinti.
4. Po tolesnio darbo paleiskite **skill-audit**:

   > Audituok mūsų repo įgūdžius dėl puvimo.

5. Tik mechaniniam lintui:

   > skill-audit --fix

6. Turinui atnaujinti paleiskite atspausdintus tolesnius veiksmus:

   > distill-skill deploy-wrangler

## Kaip veikia ciklas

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

### Griežtos taisyklės (abu įgūdžiai)

1. **Atmintis yra žalia; įgūdžiai yra kuruojami.** Niekada nemeskite atminties žodis į žodį.
2. **Tikrinkite pagal gyvus failus.** Netikrinti teiginiai tampa išlygomis, o ne tvirtinimais.
3. **Auditas aptinka; distill patikrina iš naujo.** Auditas tyliai neperrašo įgūdžių kūnų.
4. **Griežtas vietos atmetimas.** Rinkitės kodą/konfigūraciją/testus, o ne įgūdžio išradimą.
5. **Žmogaus peržiūros vartai.** Nedarykite tylaus commit'o destiliuotiems įgūdžiams.

## Įgūdžių nuoroda

### distill-skill

**Kada naudoti:** kristalizuoti atmintį į automatiškai įkeliamus įgūdžius; learn-on-the-job perėjimas; paversti pasikartojančius modelius į `SKILL.md`.

| Režimas | Įvestis | Elgsena |
|---------|---------|---------|
| Vienas | Tema arba įgūdžio pavadinimas | Destiliuoja vieną įgūdį |
| Paketas | Tuščia tema | Kiekvienas tankus klasteris (riba: pirmiausia planas, jei >5 įgūdžiai) |

**Vamzdynas:** rasti atmintį → klasterizuoti → deduplikuoti/žymėti (NEW/UPDATE/SKIP/PRUNE) → traukti ir žymėti → patikrinti gyvai → rašyti → knyga → keep-iff-improves vartai → ataskaita.

**Etiketės:**

| Etiketė | Veiksmas |
|---------|----------|
| NEW | Sukurti `SKILL.md` |
| UPDATE | Kompaktiškas perrašymas (niekada nepridėti / niekada „Recent updates“) |
| SKIP | Palikti nepaliestą |
| PRUNE | Siūlyti trynimą (be tylaus `rm`) |

**Rašo:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Jei saugykla jau naudoja `.claude/skills/`, naudojamas tas medis + atitinkamas knygos kelias. **Vienas medis saugyklai — be dvigubo rašymo.**

Detalės: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) ir jos `references/`.

### skill-audit

**Kada naudoti:** audituoti / atnaujinti / genėti įgūdžius; tikrinti puvimą; klasifikuoti KEEP/REFRESH/MERGE/PRUNE.

| Vėliava | Reikšmė |
|---------|---------|
| `--report-only` | Niekada nerašo (numatytoji kelių įgūdžių paleidimams) |
| `--fix` | Tik mechaninis lintas + aprašymo susiaurinimas + patvirtinti PRUNE |
| `--changed-since <ref>` | Tik įgūdžiai, kurių šaltiniai pasikeitė nuo `<ref>` |

**Pagrindinės etiketės:**

| Etiketė | Reikšmė | Turinys perrašymas |
|---------|---------|--------------------|
| KEEP | Šaltiniai švarūs, trigeris aiškus | — |
| REFRESH | Dreifas arba pasenę teiginiai | Paleisti `distill-skill <name>` |
| MERGE | Sutapimas ant tų pačių šaltinių | Vartotojas parenka savininką |
| PRUNE | Tema dingusi | Patvirtinti trynimą + knygos pašalinimą |

**Šalutinės vėliavos** (niekada nepakeičia pagrindinės etiketės): `prime?`, `untested-gate?`, pasirenkamos naudojimo vėliavos `never-loaded` / `hot-but-flagged`.

Detalės: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Kilmės knyga (provenance ledger)

Šalutinis failas (niekada po `skills/`, kad neįsikeltų automatiškai):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Laukas | Paskirtis |
|--------|-----------|
| `source_of_truth` | Gyvi failai, kuriuos įgūdis mapeina — pigus dreifo signalas |
| `last_verified_git` | Trumpas SHA, kai teiginiai paskutinį kartą patvirtinti |
| `source_memory_ids` | Kilmė atgal į atmintį |
| `behavior_tested` | Pasirenkamas RED/GREEN rezultatas disciplinos įgūdžiams |

Pilna schema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Pavyzdys: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Kaip atrodo geras destiliuotas įgūdis

- **Description** = tikslus automatinio įkėlimo trigeris (užduotys, failai, veiksmažodžiai) — ne darbo eigos išmetimas
- **Kūnas** = žemėlapis + žingsniai + spąstai; rinkitės nuorodas į gyvus failus, o ne nukopijuotą turinį
- **Eilučių biudžetas** = tikslas 40–90 eilučių; įspėjimas virš 120; skaidyti apie ~160
- **Žemėlapis prieš discipliną** = faktų žemėlapiams reikia gyvos patikros; vartų taisyklės gali naudoti pasirenkamą RED/GREEN

Šablonas: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Pavyzdys: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Paketo išdėstymas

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

## Hosto suderinamumas

| Hosto pavyzdžiai | Tipinis projekto įgūdžių kelias |
|------------------|---------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globalūs vartotojo įgūdžiai | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` diegia į pasirinktus agentus. Distill **rašo** projekto vietinius įgūdžius, kad juos būtų galima commit'inti ir dalytis su komanda.

## Saugumas ir privatumas

- **Pagal numatymą nedestruktyvus** — skill-audit yra tik ataskaita, nebent perduodate `--fix`
- **Niekada neredaguoja vartotojo globalių įgūdžių** — tik praneša apie sutapimą
- **Niekada netrina įgūdžių katalogų be patvirtinimo**
- **Be tylių commit'ų** — žmogaus peržiūros vartai ant distill išvesties
- **Atmintis lieka jūsų** — šis paketas teikia tik instrukcijas; jis neskambina namo
- **Elgsenos RED/GREEN** yra pasirenkamas, kai hostas neturi subagentų (pažymėta `untested-gate?`)

Nedėkite paslapčių į destiliuotus įgūdžius. Rinkitės nuorodas į aplinkos kintamųjų *pavadinimus*, ne reikšmes.

## DUK

**Ar man reikia mem0?**  
Ne. Veikia bet koks atminties paviršius, įskaitant užrašus, kuriuos įklijuojate. Be jokio atminties šaltinio distill sustoja su aiškia žinute.

**Ar tai perrašys mano esamus įgūdžius?**  
Tik įgūdžius, kuriuos destiliavimo metu pasirenkate UPDATE. Auditas niekada neperrašo kūnų; REFRESH visada grąžina į distill.

**Kur turėtų gyventi įgūdžiai?**  
Rinkitės `.agents/skills/` kelių agentų saugykloms. Būkite nuoseklūs su medžiu, kurį jūsų komanda jau naudoja.

**Kodėl pasenęs įgūdis blogesnis už jokį?**  
Automatinis įkėlimas įveda neteisingą žemėlapį į agento kontekstą atitinkančiose užduotyse. skill-audit egzistuoja, kad tai pagautų.

**Ar galiu naudoti tik vieną iš dviejų įgūdžių?**  
Taip, bet ciklas silpnesnis. Distill be audito kaupia puvimą; auditas be distill neturi kokybiško turinio, kurį prižiūrėti.

**Ar tai susiję su Anthropic / Vercel / OpenAI?**  
Ne. Jis seka atviru [Agent Skills](https://agentskills.io) formatu ir diegiamas per bendruomenės `npx skills` CLI.

## Kūrimas

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Bendradarbių pastabos: [AGENTS.md](../../AGENTS.md). Pakeitimų žurnalas: [CHANGELOG.md](../../CHANGELOG.md).

### Redagavimo gairės

1. Laikykite kiekvieną `skills/*/SKILL.md` liekną; gylį dėkite į `references/`.
2. Aprašymai yra **tik trigeriai** — frontmatter'e nėra darbo eigos išmetimų.
3. Likite pernešami: be hosto įrankių ID, be absoliučių namų kelių.
4. `name` frontmatter'e turi sutapti su tėvinio katalogo pavadinimu.
5. Didinkite `metadata.version` ir `CHANGELOG.md` vartotojui matomiems pakeitimams.
6. Demonstracijos gyvena po `examples/`, niekada po `skills/` (kitaip jos įdiegiamos).

### Vertimų atnaujinimas

Anglų kalba (`README.md`) yra tiesos šaltinis. Vertimai gyvena `docs/i18n/README.<lang>.md`. Keisdami vartotojui matomą dokumentaciją, pirmiausia atnaujinkite anglų, tada atnaujinkite vertimus.

## Licencija

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Susiję

- [Agent Skills specifikacija](https://agentskills.io)
- [skills.sh](https://skills.sh) — atraskite ir diegkite įgūdžius
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Šis paketas GitHub](https://github.com/alexio777/learn-on-the-job)
