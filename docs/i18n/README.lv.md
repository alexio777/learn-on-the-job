# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Valodas:**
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
**Latviešu** ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[visi tulkojumi](README.md)

---

Aģentu prasmes, kas pārvērš **projekta atmiņu** kurētās, automātiski ielādējamās prasmēs — un neļauj tām pūt.

Lielākā daļa atmiņas sistēmu tikai **uzkrāj**. Tās atceras visu: strupceļus, pagaidu haku, novecojušus secinājumus. Šī pakotne aizver cilpu ar divām savstarpēji papildinošām prasmēm:

| Prasme | Loma |
|--------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Atmiņa → verificēts `SKILL.md` + izcelsmes grāmata |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Driftēšana / pārklāšanās / uzpūšanās → **KEEP · REFRESH · MERGE · PRUNE** |

Darbojas ar jebkuru [Agent Skills](https://agentskills.io)–saderīgu resursdatoru: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot un līdzīgiem. Instalē vienreiz ar [`npx skills`](https://github.com/vercel-labs/skills); atklāj vietnē [skills.sh](https://skills.sh).

## Kāpēc tas pastāv

Kodināšanas aģenti kļūst gudrāki, kad var atkārtoti izmantot to, ko iemācījušies **jūsu repozitorijā**. Sesijas atmiņa (mem0, claude-mem, piezīmes) ir laba uzkrāšanai — bet neapstrādāta atmiņa ir slikts automātiskās ielādes trigeris:

- tā sajauc ilgstošus faktus ar vienreizēju atkļūdošanu
- tā noveco, kad kods pārvietojas
- tā nemāca aģentam, *kad* ielādēt zināšanas

**Agent Skills** risina atklāšanu un progresīvo ielādi. **Learn on the Job** ir trūkstošais tilts: kristalizē verificētus modeļus prasmēs, tad auditē tās, lai novecojušas kartes nesaindētu nākamo uzdevumu.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Kam tas ir paredzēts

- Komandas, kas **ikdienā** dzenā kodināšanas aģentus uz ilgmūžīgiem repozitorijiem
- Ikviens, kura aģentam jau ir projekta atmiņa, bet nekad nepārvērš to atkārtoti izmantojamās prasmēs
- Uzturētāji, kas vēlas prasmes, kuras **norāda uz dzīviem failiem**, nevis viki stila kopējumus, kas driftē
- Cilvēki, kas piegādā prasmes daudzaģentu iestatījumiem (`.agents/skills` / `.claude/skills`)

## Iespējas

- **Divu prasmju cilpa** — mācīties (`distill-skill`) un aizmirst nepareizo (`skill-audit`)
- **Verifikācija pret dzīviem failiem** — katrs nestspējīgs apgalvojums tiek pārbaudīts pret pašreizējo koku
- **Izcelsmes grāmata** — lēts driftēšanas signāls (`source_of_truth` + `last_verified_git`)
- **No aizmugures neatkarīga atmiņa** — mem0, claude-mem vai parastas piezīmes; droši apstājas, ja nekas nav
- **Pārnesama** — bez resursdatoram specifiskiem rīku ID; darbojas ar Agent Skills klientiem
- **Pēc noklusējuma droša** — audits ir tikai pārskats, ja vien nenorādāt `--fix`; bez klusas dzēšanas
- **Novietojuma stingra atteikšanās** — dod priekšroku kodam/konfigurācijai/testiem, nevis prasmes izgudrošanai
- **Progresīva atklāšana** — liesi `SKILL.md` ķermeņi; detaļas `references/`

## Instalēšana

### Ieteicams

```bash
npx skills add alexio777/learn-on-the-job
```

### Tikai noteiktas prasmes

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globāla instalācija (visi projekti)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Mērķēt noteiktus aģentus

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Pakotnes satura saraksts (bez instalēšanas)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Vienreizēja lietošana bez instalēšanas

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### No lokāla klona

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Vēlāka atjaunināšana

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Priekšnosacījumi

| Prasība | Kāpēc |
|---------|-------|
| **Git repozitorijs** | Grāmata glabā īsos SHA; driftēšana izmanto `git log` |
| **Projekta atmiņa** | Kaut kas, ko distill lasa (skat. zemāk) |
| **Agent Skills resursdators** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Atmiņas aizmugures (pirmā pieejamā uzvar)

1. **mem0** (vai līdzīgs projekta atmiņas MCP/API) — filtrē uz šo repozitoriju
2. **claude-mem** / lokāla novērojumu krātuve
3. **Failu sistēmas piezīmes** — `MEMORY.md`, `docs/memory/`, sesiju stenogrammas, uz kurām norādāt

Ja nekas nedod projekta mēroga atmiņas, `distill-skill` **tīri apstājas** un ziņo, ko meklēja. Tas nekad neizgudro atmiņas.

## Ātrais sākums

1. Strādājiet repozitorijā dažas sesijas ar ieslēgtu atmiņu (vai ielīmējiet sesijas piezīmes).
2. Lūdziet aģentu palaist **distill-skill**:

   > Destilē prasmi par to, kā mēs izvietojam šo lietotni.

   Vai partijas režīms (bez tēmas):

   > Palaid distill-skill partijas režīmā katram blīvam atmiņas klasterim.

3. Pārskatiet ierosināto `.agents/skills/<name>/SKILL.md` un grāmatas ierakstu. Veiciet commit, kad esat apmierināts.
4. Pēc turpmāka darba palaidiet **skill-audit**:

   > Auditē mūsu repo prasmes attiecībā uz pūšanu.

5. Tikai mehāniskam lintam:

   > skill-audit --fix

6. Satura atsvaidzināšanai palaidiet izdrukātās turpmākās darbības:

   > distill-skill deploy-wrangler

## Kā darbojas cilpa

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

### Stingrie noteikumi (abas prasmes)

1. **Atmiņa ir neapstrādāta; prasmes ir kurētas.** Nekad neizmetiet atmiņu burtiski.
2. **Verificējiet pret dzīviem failiem.** Neverificēti apgalvojumi kļūst par atrunām, nevis apgalvojumiem.
3. **Audits atklāj; distill verificē no jauna.** Audits klusi nepārraksta prasmju ķermeņus.
4. **Novietojuma stingra atteikšanās.** Dodiet priekšroku kodam/konfigurācijai/testiem, nevis prasmes izgudrošanai.
5. **Cilvēka pārskata vārti.** Nedariet klusu commit destilētām prasmēm.

## Prasmju atsauce

### distill-skill

**Kad lietot:** kristalizēt atmiņu automātiski ielādējamās prasmēs; learn-on-the-job gājiens; pārvērst atkārtotus modeļus `SKILL.md`.

| Režīms | Ievade | Uzvedība |
|--------|--------|----------|
| Viena | Tēma vai prasmes nosaukums | Destilē vienu prasmi |
| Partija | Tukša tēma | Katrs blīvs klasteris (limits: vispirms plānojiet, ja >5 prasmes) |

**Caurule:** atrast atmiņu → klasterizēt → deduplicēt/marķēt (NEW/UPDATE/SKIP/PRUNE) → izvilkt un atzīmēt → verificēt dzīvi → rakstīt → grāmata → keep-iff-improves vārti → pārskats.

**Etiķetes:**

| Etiķete | Darbība |
|---------|---------|
| NEW | Izveidot `SKILL.md` |
| UPDATE | Kompakta pārrakstīšana (nekad nepievienot / nekad „Recent updates“) |
| SKIP | Atstāt neskartu |
| PRUNE | Ierosināt dzēšanu (bez klusa `rm`) |

**Raksta:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Ja repo jau izmanto `.claude/skills/`, tiek izmantots tas koks + atbilstošais grāmatas ceļš. **Viens koks uz repozitoriju — bez dubultrakstīšanas.**

Detaļas: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) un tā `references/`.

### skill-audit

**Kad lietot:** auditēt / atsvaidzināt / apgriezt prasmes; pārbaudīt pūšanu; klasificēt KEEP/REFRESH/MERGE/PRUNE.

| Karogs | Nozīme |
|--------|--------|
| `--report-only` | Nekad neraksta (noklusējums vairāku prasmju palaišanai) |
| `--fix` | Tikai mehānisks lints + apraksta sašaurināšana + apstiprinātie PRUNE |
| `--changed-since <ref>` | Tikai prasmes, kuru avoti mainījušies kopš `<ref>` |

**Galvenās etiķetes:**

| Etiķete | Nozīme | Satura pārrakstīšana |
|---------|--------|----------------------|
| KEEP | Avoti tīri, trigeris skaidrs | — |
| REFRESH | Driftēšana vai novecojuši apgalvojumi | Palaist `distill-skill <name>` |
| MERGE | Pārklāšanās uz tiem pašiem avotiem | Lietotājs izvēlas īpašnieku |
| PRUNE | Temats pazudis | Apstiprināt dzēšanu + grāmatas noņemšanu |

**Blakus karogi** (nekad neaizstāj galveno etiķeti): `prime?`, `untested-gate?`, izvēles lietojuma karogi `never-loaded` / `hot-but-flagged`.

Detaļas: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Izcelsmes grāmata (provenance ledger)

Blakus fails (nekad zem `skills/`, lai neielādētos automātiski):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Lauks | Mērķis |
|-------|--------|
| `source_of_truth` | Dzīvie faili, kurus prasme kartē — lēts driftēšanas signāls |
| `last_verified_git` | Īss SHA, kad apgalvojumi pēdējo reizi apstiprināti |
| `source_memory_ids` | Izcelsme atpakaļ uz atmiņu |
| `behavior_tested` | Izvēles RED/GREEN iznākums disciplīnas prasmēm |

Pilna shēma: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Piemērs: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Kā izskatās laba destilēta prasme

- **Description** = precīzs automātiskās ielādes trigeris (uzdevumi, faili, darbības vārdi) — nevis darbplūsmas izmetums
- **Ķermenis** = karte + soļi + slazdi; dodiet priekšroku saitēm uz dzīviem failiem, nevis kopētam saturam
- **Rindu budžets** = mērķis 40–90 rindas; brīdinājums virs 120; sadalīt pie ~160
- **Karte pret disciplīnu** = faktu kartēm nepieciešama dzīva verifikācija; vārtu noteikumi var izmantot izvēles RED/GREEN

Veidne: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Paraugs: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Pakotnes izkārtojums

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

## Resursdatora saderība

| Resursdatora piemēri | Tipiskais projekta prasmju ceļš |
|----------------------|--------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globālās lietotāja prasmes | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instalē atlasītajos aģentos. Distill **raksta** projekta lokālās prasmes, lai tās varētu commitēt un dalīties ar komandu.

## Drošība un privātums

- **Pēc noklusējuma nesagraujos** — skill-audit ir tikai pārskats, ja vien nenorādāt `--fix`
- **Nekad nerediģē lietotāja globālās prasmes** — tikai ziņo par pārklāšanos
- **Nekad nedzēš prasmju direktorijus bez apstiprinājuma**
- **Bez klusiem commit** — cilvēka pārskata vārti uz distill izvadi
- **Atmiņa paliek jūsu** — šī pakotne piegādā tikai instrukcijas; tā nezvana mājās
- **Uzvedības RED/GREEN** ir izvēles, ja resursdatoram nav apakšaģentu (atzīmēts `untested-gate?`)

Nelieciet noslēpumus destilētās prasmēs. Dodiet priekšroku norādēm uz vides mainīgo *nosaukumiem*, nevis vērtībām.

## Bieži uzdotie jautājumi

**Vai man vajag mem0?**  
Nē. Darbojas jebkura atmiņas virsma, ieskaitot piezīmes, ko ielīmējat. Bez atmiņas avota distill apstājas ar skaidru ziņojumu.

**Vai tas pārrakstīs manas esošās prasmes?**  
Tikai prasmes, ko destillēšanas laikā izvēlaties UPDATE. Audits nekad nepārraksta ķermeņus; REFRESH vienmēr ved atpakaļ uz distill.

**Kur prasmes jāievieto?**  
Dodiet priekšroku `.agents/skills/` daudzaģentu repozitorijiem. Palieciet konsekventi ar koku, ko jūsu komanda jau izmanto.

**Kāpēc novecojusi prasme ir sliktāka par nevienu?**  
Automātiskā ielāde ievada nepareizu karti aģenta kontekstā atbilstošos uzdevumos. skill-audit pastāv, lai to noķertu.

**Vai varu izmantot tikai vienu no divām prasmēm?**  
Jā, bet cilpa ir vājāka. Distill bez audita uzkrāj pūšanu; audits bez distill nav ko kvalitatīvi uzturēt.

**Vai tas ir saistīts ar Anthropic / Vercel / OpenAI?**  
Nē. Tas seko atvērtajam [Agent Skills](https://agentskills.io) formātam un instalējas caur kopienas `npx skills` CLI.

## Izstrāde

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Līdzstrādnieku piezīmes: [AGENTS.md](../../AGENTS.md). Izmaiņu žurnāls: [CHANGELOG.md](../../CHANGELOG.md).

### Rediģēšanas vadlīnijas

1. Turiet katru `skills/*/SKILL.md` liesu; dziļumu lieciet `references/`.
2. Apraksti ir **tikai trigeri** — frontmatterā nav darbplūsmas izmetumu.
3. Palieciet pārnesami: bez resursdatora rīku ID, bez absolūtiem mājas ceļiem.
4. `name` frontmatterā jāsakrīt ar vecākkataloga nosaukumu.
5. Palieliniet `metadata.version` un `CHANGELOG.md` pie lietotājam redzamām izmaiņām.
6. Demonstrācijas dzīvo zem `examples/`, nekad zem `skills/` (citādi tās tiek instalētas).

### Tulkojumu atjaunināšana

Angļu valoda (`README.md`) ir patiesības avots. Tulkojumi dzīvo `docs/i18n/README.<lang>.md`. Kad maināt lietotājam redzamo dokumentāciju, vispirms atjauniniet angļu, tad atsvaidziniet tulkojumus.

## Licence

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Saistīts

- [Agent Skills specifikācija](https://agentskills.io)
- [skills.sh](https://skills.sh) — atklājiet un instalējiet prasmes
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Šī pakotne GitHub](https://github.com/alexio777/learn-on-the-job)
