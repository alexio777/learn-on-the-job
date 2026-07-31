# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Jeziki:**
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
**Slovenščina** ·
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
[vsi prevodi](README.md)

---

Spretnosti za agente, ki **pomnilnik projekta** spremenijo v kurirane, samodejno naložene spretnosti — in preprečijo, da bi zgnile.

Večina sistemov spomina le **kopiči**. Zapomnijo si vse: slepe ulice, začasne trike, zastarele sklepe. Ta paket zanko sklene z dvema dopolnjujočima se spretnostima:

| Spretnost | Vloga |
|-----------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Spomin → preverjen `SKILL.md` + knjiga izvora |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Zanašanje / prekrivanje / napihnjenost → **KEEP · REFRESH · MERGE · PRUNE** |

Deluje s katerim koli gostiteljem [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot in sorodnimi. Namestitev z [`npx skills`](https://github.com/vercel-labs/skills); odkrivanje na [skills.sh](https://skills.sh).

## Zakaj to obstaja

Kodni agenti so močnejši, ko lahko ponovno uporabijo, kar so se naučili **v vašem repozitoriju**. Sejni spomin (mem0, claude-mem, zapiski) je dober za kopičenje — surov spomin pa je slab sprožilec samodejnega nalaganja:

- meša trajna dejstva z enkratnim odpravljanjem napak
- zastari, ko se koda premakne
- agenta ne nauči, *kdaj* naj naloži znanje

**Agent Skills** rešujejo odkrivanje in postopno nalaganje. **Learn on the Job** je manjkajoči most: preverjene vzorce strdi v spretnosti in jih revidira, da zastareli zemljevidi ne zastrupijo naslednje naloge.

```text
delo v seji → spomin → distill → SKILL.md (+ knjiga izvora)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Za koga je

- Ekipe, ki **vsak dan** poganjajo kodne agente na dolgoživečih repozitorijih
- Kdor že ima projektni spomin, a ga nikoli ne pretvori v ponovno uporabne spretnosti
- Vzdrževalci, ki želijo spretnosti, ki **kažejo na žive datoteke**, ne wiki-kopij, ki se oddaljijo
- Kdor dostavlja spretnosti v večagentne postavitve (`.agents/skills` / `.claude/skills`)

## Značilnosti

- **Zanka dveh spretnosti** — učenje (`distill-skill`) in pozabljanje napačnega (`skill-audit`)
- **Preverjanje na živih datotekah** — vsaka ključna trditev se preveri proti trenutnemu drevesu
- **Knjiga izvora** — poceni signal zanašanja (`source_of_truth` + `last_verified_git`)
- **Spomin neodvisen od zaledja** — mem0, claude-mem ali zapiski; varno se ustavi, če ničesar ni
- **Prenosljivo** — brez ID-jev orodij, vezanih na enega gostitelja
- **Varnost privzeto** — revizija je le poročilo, razen z `--fix`; brez tihih brisanj
- **Trda zavrnitev napačne umestitve** — raje koda/konfiguracija/testi kot izmišljena spretnost
- **Postopno razkritje** — vitka telesa `SKILL.md`; podrobnosti v `references/`

## Namestitev

### Priporočeno

```bash
npx skills add alexio777/learn-on-the-job
```

### Samo določene spretnosti

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globalna namestitev (vsi projekti)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Določeni agenti

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Seznam vsebine paketa (brez namestitve)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Enkratna uporaba brez namestitve

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Iz lokalnega klona

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Kasnejša posodobitev

```bash
npx skills update distill-skill skill-audit
```

## Predpogoji

| Zahteva | Zakaj |
|---------|-------|
| **Git repozitorij** | Knjiga shrani kratke SHA; zanašanje uporablja `git log` |
| **Projektni spomin** | Kar distill bere (glej spodaj) |
| **Gostitelj Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Zaledja spomina (prvo razpoložljivo zmaga)

1. **mem0** (ali podoben MCP/API) — filtriraj na ta repozitorij
2. **claude-mem** / lokalna shramba opažanj
3. **Datotečni zapiski** — `MEMORY.md`, `docs/memory/`, prepisi sej

Če ni spominov v obsegu projekta, se `distill-skill` **čisto ustavi** in pove, kaj je iskal. Nikoli ne izmišlja spominov.

## Hiter začetek

1. Nekaj sej delajte v repozitoriju z vklopljenim spominom (ali prilepite zapiske).
2. Agenta prosite, naj zažene **distill-skill**:

   > Destiliraj spretnost o tem, kako nameščamo to aplikacijo.

3. Preglejte predlagani `.agents/skills/<ime>/SKILL.md` in vnos v knjigi. Ko ste zadovoljni, naredite commit.
4. Kasneje zaženite **skill-audit**:

   > Preglej spretnosti repozitorija glede gnitja.

5. Samo mehanski popravki:

   > skill-audit --fix

6. Za osvežitev vsebine zaženite izpisane ukaze:

   > distill-skill deploy-wrangler

## Kako deluje zanka

```text
  delo v seji
       │
       ▼
  shramba spomina  ──distill-skill──►  .agents/skills/<ime>/SKILL.md
       │                                    │
       │                                    ├── distill-skill-ledger.json
       │                                    │     (source_of_truth + sha)
       │                                    ▼
       └────────────── skill-audit ◄── zanašanje / prekrivanje / napihnjenost
                              │
                    KEEP / REFRESH / MERGE / PRUNE
                              │
                    REFRESH ──► spet distill-skill
```

### Trda pravila (obe spretnosti)

1. **Spomin je surov; spretnosti so kurirane.** Nikoli ne odlagajte spomina dobesedno.
2. **Preverite na živih datotekah.** Nepreverjene trditve postanejo zadržki, ne trditve.
3. **Revizija odkrije; distill znova preveri.** Revizija ne prepisuje teles spretnosti na tiho.
4. **Trda zavrnitev napačne umestitve.** Raje koda/konfiguracija/testi kot izmišljena spretnost.
5. **Človeški pregled.** Destiliranih spretnosti ne commitajte na tiho.

## Referenca spretnosti

### distill-skill

**Kdaj uporabiti:** strditi spomin v samodejno naložene spretnosti; prehod learn-on-the-job; ponavljajoče vzorce v `SKILL.md`.

| Način | Vhod | Vedenje |
|-------|------|---------|
| Ena | tema ali ime spretnosti | destilira eno spretnost |
| Paket | prazna tema | vsak gost klaster (če >5, najprej načrt) |

**Cevovod:** poišči spomin → gruči → odstrani podvojitve/označi (NEW/UPDATE/SKIP/PRUNE) → potegni in označi → preveri živo → zapiši → knjiga → vrata keep-iff-improves → poročilo.

**Zapisuje:**

```text
.agents/skills/<ime>/SKILL.md
.agents/distill-skill-ledger.json
```

Če repozitorij že uporablja `.claude/skills/`, se uporabi to drevo. **Eno drevo na repozitorij — brez dvojnega pisanja.**

Podrobnosti: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**Kdaj uporabiti:** revidirati / osvežiti / obrezati spretnosti; preveriti gnitje; razvrstiti KEEP/REFRESH/MERGE/PRUNE.

| Zastavica | Pomen |
|-----------|-------|
| `--report-only` | nikoli ne piše (privzeto za več spretnosti) |
| `--fix` | samo mehanski lint + potrjeni PRUNE |
| `--changed-since <ref>` | samo spretnosti, katerih viri so se spremenili od `<ref>` |

| Oznaka | Pomen | Naslednji korak |
|--------|-------|-----------------|
| KEEP | viri čisti, sprožilec jasen | — |
| REFRESH | zanašanje ali zastarele trditve | `distill-skill <ime>` |
| MERGE | prekrivanje na istih virih | uporabnik izbere lastnika |
| PRUNE | predmet je izginil | potrdi brisanje + vnos v knjigi |

Podrobnosti: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Knjiga izvora (provenance ledger)

Stranska datoteka (nikoli pod `skills/`, da se ne naloži kot spretnost):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Polje | Namen |
|-------|-------|
| `source_of_truth` | žive datoteke, ki jih spretnost mapira — poceni signal zanašanja |
| `last_verified_git` | kratek SHA, ko so bile trditve nazadnje potrjene |
| `source_memory_ids` | izvor nazaj v spomin |
| `behavior_tested` | neobvezen izid RED/GREEN za disciplinske spretnosti |

Shema: [ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Primer: [sample-ledger.json](../../examples/sample-ledger.json).

## Kako izgleda dobra destilirana spretnost

- **description** = natančen sprožilec samodejnega nalaganja (naloge, datoteke, glagoli) — ne izpis poteka
- **telo** = zemljevid + koraki + pastice; raje povezave na žive datoteke kot kopije vsebine
- **proračun vrstic** = cilj 40–90; opozorilo nad 120; razcep pri ~160
- **zemljevid proti disciplini** = zemljevidi dejstev potrebujejo živo preverjanje; pravila vrat lahko uporabijo neobvezen RED/GREEN

Predloga: [skill-template.md](../../skills/distill-skill/assets/skill-template.md).

## Zgradba paketa

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<jezik>.md
```

## Združljivost gostiteljev

| Primeri gostiteljev | Tipična pot spretnosti v projektu |
|---------------------|-----------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globalne uporabniške spretnosti | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` namesti v izbrane agente. Distill **zapiše** projektne spretnosti, da jih lahko commitate in delite z ekipo.

## Varnost in zasebnost

- **Privzeto nedejavno uničujoče** — skill-audit je le poročilo, razen z `--fix`
- **Nikoli ne ureja globalnih uporabniških spretnosti** — samo poroča o prekrivanju
- **Nikoli ne briše imenikov spretnosti brez potrditve**
- **Brez tihih commitov** — človeški pregled na izhodu distill
- **Spomin ostane vaš** — paket je le navodila; ne kliče domov
- **Vedenjski RED/GREEN** je neobvezen, če gostitelj nima podagentov (oznaka `untested-gate?`)

V destilirane spretnosti ne dajajte skrivnosti. Raje imena spremenljivk okolja, ne vrednosti.

## Pogosta vprašanja

**Ali potrebujem mem0?**  
Ne. Deluje katera koli površina spomina, vključno s prilepljenimi zapiski. Brez vira se distill jasno ustavi.

**Ali bo prepisal moje obstoječe spretnosti?**  
Samo tiste, ki jih v distill izberete kot UPDATE. Revizija nikoli ne prepisuje teles; REFRESH vedno gre nazaj skozi distill.

**Kam naj gredo spretnosti?**  
Za večagentne repozitorije raje `.agents/skills/`. Ostanite pri drevesu, ki ga ekipa že uporablja.

**Zakaj je zastarela spretnost slabša od nobene?**  
Samodejno nalaganje vbrizga napačen zemljevid v kontekst na ujemajočih nalogah. Zato obstaja skill-audit.

**Ali lahko uporabim samo eno od dveh spretnosti?**  
Da, a zanka je šibkejša. Distill brez revizije kopiči gnilobo; revizija brez distill nima kakovostne vsebine za vzdrževanje.

**Ali je to povezano z Anthropic / Vercel / OpenAI?**  
Ne. Sledi odprtemu formatu [Agent Skills](https://agentskills.io) in se namešča prek skupnostnega CLI `npx skills`.

## Razvoj

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Smernice za urejanje

1. Vsak `skills/*/SKILL.md` naj bo vitak; globino dajte v `references/`.
2. Opisi so **samo sprožilci** — v frontmatterju ni izpisa poteka.
3. Ostanite prenosljivi: brez ID-jev orodij gostitelja, brez absolutnih poti domačega imenika.
4. `name` v frontmatterju mora biti enako imenu nadrejenega imenika.
5. Ob spremembah, vidnih uporabniku, posodobite `metadata.version` in `CHANGELOG.md`.
6. Predstavitve so v `examples/`, nikoli v `skills/` (sicer se namestijo).

### Posodabljanje prevodov

Angleščina (`README.md`) je vir resnice. Prevodi so v `docs/i18n/README.<jezik>.md`. Najprej posodobite angleščino, nato prevode.

## Licenca

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Sorodno

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
