# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Teangacha:**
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
**Gaeilge** ·
[Malti](README.mt.md) ·
[gach aistriúchán](README.md)

---

Scileanna gníomhairí a iompaíonn **cuimhne an tionscadail** ina scileanna curáilte a luchtaítear go huathoibríoch — agus a choisceann orthu lobhadh.

Ní dhéanann formhór na gcóras cuimhne ach **carnú**. Cuimhníonn siad gach rud: bóithre cúl deireadh, hacks sealadacha, conclúidí atá as dáta. Dúnann an pacáiste seo an lúb le dhá scil chomhlántacha:

| Scil | Ról |
|------|-----|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Cuimhne → `SKILL.md` fíoraithe + leabhar tionscnaimh |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Sraonadh / forluí / atú → **KEEP · REFRESH · MERGE · PRUNE** |

Oibríonn sé le haon óstach atá comhoiriúnach le [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot agus a leithéid. Suiteáil uair amháin le [`npx skills`](https://github.com/vercel-labs/skills); aimsigh ar [skills.sh](https://skills.sh).

## Cén fáth a bhfuil sé seo ann

Éiríonn gníomhairí códaithe níos cliste nuair is féidir leo athúsáid a bhaint as a bhfoghlaim siad **i do stór**. Tá cuimhne seisiúin (mem0, claude-mem, nótaí) go maith le haghaidh carnú — ach is droch-spreagadh uathlódála í an chuimhne amh:

- meascann sí fíricí marthanacha le dífhabhtú aonuaire
- éiríonn sí as dáta nuair a ghluaiseann an cód
- ní mhúineann sí don ghníomhaire *cathain* an t-eolas a lódáil

Réitíonn **Agent Skills** fionnachtain agus lódáil chéimnitheach. Is é **Learn on the Job** an droichead atá in easnamh: criostalaigh patrúin fhíoraithe ina scileanna, ansin iniúch iad ionas nach nimhneoidh léarscáileanna as dáta an chéad tasc eile.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Cé dó é

- Foirne a rith gníomhairí códaithe **go laethúil** ar stórtha fadsaoil
- Duine ar bith a bhfuil cuimhne tionscadail ag a ngníomhaire cheana ach nach n-iompraíonn riamh ina scileanna in-athúsáidte í
- Cothaitheoirí a theastaíonn scileanna uathu a **dhíríonn ar chomhaid bheo**, ní cóipeanna stíl-vicí a shraonann
- Daoine a sheolann scileanna chuig socruithe ilghníomhairí (`.agents/skills` / `.claude/skills`)

## Gnéithe

- **Lúb dhá scil** — foghlaim (`distill-skill`) agus déan dearmad ar an rud atá mícheart (`skill-audit`)
- **Fíorú in aghaidh comhad beo** — seiceáiltear gach éileamh tábhachtach in aghaidh an chrainn reatha
- **Leabhar tionscnaimh** — comhartha sraonta saor (`source_of_truth` + `last_verified_git`)
- **Cuimhne neamhspleách ar backend** — mem0, claude-mem, nó nótaí plain; stopann go sábháilte mura bhfuil aon cheann ann
- **Iniompartha** — gan aitheantais uirlisí sainiúla d’óstach; oibríonn ar fud cliant Agent Skills
- **Sábháilte de réir réamhshocraithe** — is tuairisc amháin é an t-iniúchadh mura gcuireann tú `--fix` ar aghaidh; gan scriosadh ciúin
- **Teip chrua ar shuíomh** — is fearr cód/cumraíocht/tástálacha ná scil a dhéanamh suas
- **Nochtadh forásach** — coirp caola `SKILL.md`; mionsonraí i `references/`

## Suiteáil

### Moltar

```bash
npx skills add alexio777/learn-on-the-job
```

### Scileanna ar leith amháin

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Suiteáil dhomhanda (gach tionscadal)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Díriú ar ghníomhairí ar leith

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Liosta ábhar an phacáiste (gan suiteáil)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Úsáid aonuaire gan suiteáil

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Ó chlón áitiúil

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Nuashonrú níos déanaí

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Réamhriachtanais

| Riachtanas | Cén fáth |
|------------|----------|
| **Stór Git** | Stórálann an leabhar SHAnna gearra; úsáideann sraonadh `git log` |
| **Cuimhne tionscadail** | Rud éigin le go léifeadh distill é (féach thíos) |
| **Óstach Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backends cuimhne (buaileann an chéad cheann atá ar fáil)

1. **mem0** (nó MCP/API cuimhne tionscadail cosúil leis) — scag chuig an stór seo
2. **claude-mem** / stór breathnóireachta áitiúil
3. **Nótaí chóras comhad** — `MEMORY.md`, `docs/memory/`, tras-scríbhinní seisiúin a dhíríonn tú orthu

Mura dtugann aon rud cuimhní atá scóipeáilte don tionscadal, stopann `distill-skill` **go glan** agus tuairiscíonn sé cad a d’iarr sé. Ní chumadh sé cuimhní riamh.

## Tús tapa

1. Oibrigh i stór ar feadh cúpla seisiún le cuimhne ar siúl (nó greamaigh nótaí seisiúin).
2. Iarr ar an ngníomhaire **distill-skill** a rith:

   > Driog scil maidir leis an gcaoi a n-imscarann muid an aip seo.

   Nó modh baisce (gan ábhar):

   > Rith distill-skill i mód baisce do gach braisle dhlúth cuimhne.

3. Athbhreithnigh an `.agents/skills/<name>/SKILL.md` molta agus iontráil an leabhair. Déan commit nuair a bhíonn tú sásta.
4. Tar éis níos mó oibre, rith **skill-audit**:

   > Iniúch scileanna ár stóir le haghaidh lobhadh.

5. Do lint meicniúil amháin:

   > skill-audit --fix

6. Chun an t-ábhar a athnuachan, rith na leanúnachais clóite:

   > distill-skill deploy-wrangler

## Conas a oibríonn an lúb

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

### Rialacha crua (an dá scil)

1. **Is amh í an chuimhne; is curáilte iad na scileanna.** Ná dumpáil cuimhne go litriúil riamh.
2. **Fíoraigh in aghaidh comhad beo.** Éiríonn éilimh neamhfhíoraithe ina gcosaintí, ní ina ndearbhuithe.
3. **Braitheann iniúchadh; athfhíoraíonn distill.** Ní athscríobhann iniúchadh coirp scileanna go ciúin.
4. **Teip chrua ar shuíomh.** Is fearr cód/cumraíocht/tástálacha ná scil a dhéanamh suas.
5. **Geata athbhreithnithe daonna.** Ná déan commit ciúin ar scileanna driogtha.

## Tagairt scileanna

### distill-skill

**Cathain le húsáid:** cuimhne a chriostalú ina scileanna uathlódála; pas learn-on-the-job; patrúin athuair a iompú ina `SKILL.md`.

| Mód | Ionchur | Iompar |
|-----|---------|--------|
| Aonair | Ábhar nó ainm scile | Driogann scil amháin |
| Baisc | Ábhar folamh | Gach braisle dhlúth (teorainn: pleanáil ar dtús má tá >5 scil) |

**Píblíne:** aimsigh cuimhne → braisle → díbhlianna/lipéad (NEW/UPDATE/SKIP/PRUNE) → tarraing & clibeáil → fíoraigh beo → scríobh → leabhar → geata keep-iff-improves → tuairisc.

**Lipéid:**

| Lipéad | Gníomh |
|--------|--------|
| NEW | Cruthaigh `SKILL.md` |
| UPDATE | Athscríobh dlúth (ná cuir leis riamh / ná „Recent updates“ riamh) |
| SKIP | Fág gan teagmháil |
| PRUNE | Mol scriosadh (gan `rm` ciúin) |

**Scríobhann:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Má úsáideann an stór `.claude/skills/` cheana, úsáidtear an crann sin + cosán meaitseála an leabhair. **Crann amháin in aghaidh an stóir — gan dé-scríobh.**

Sonraí: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) agus a `references/`.

### skill-audit

**Cathain le húsáid:** scileanna a iniúchadh / a athnuachan / a bhearradh; lobhadh a sheiceáil; KEEP/REFRESH/MERGE/PRUNE a aicmiú.

| Bratach | Brí |
|---------|-----|
| `--report-only` | Ná scríobh riamh (réamhshocrú do rith ilscile) |
| `--fix` | Lint meicniúil + teannadh cur síos + PRUNEanna deimhnithe amháin |
| `--changed-since <ref>` | Scileanna amháin a n-athraigh a bhfoinsí ó `<ref>` |

**Príomhlipéid:**

| Lipéad | Brí | Athscríobh ábhair |
|--------|-----|-------------------|
| KEEP | Foinsí glana, spreagadh soiléir | — |
| REFRESH | Sraonadh nó éilimh as dáta | Rith `distill-skill <name>` |
| MERGE | Forluí ar na foinsí céanna | Roghnaíonn an t-úsáideoir úinéir |
| PRUNE | Tá an t-ábhar imithe | Deimhnigh scriosadh + titim leabhair |

**Bratacha taobh** (ná cuir in ionad an phríomhlipéid riamh): `prime?`, `untested-gate?`, bratacha úsáide roghnacha `never-loaded` / `hot-but-flagged`.

Sonraí: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Leabhar tionscnaimh (provenance ledger)

Comhad taobh (ní faoi `skills/` riamh, ionas nach lódálann sé go huathoibríoch):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Réimse | Cuspóir |
|--------|---------|
| `source_of_truth` | Comhaid bheo a mhapálann an scil — comhartha sraonta saor |
| `last_verified_git` | SHA gearr nuair a deimhníodh na héilimh an uair dheireanach |
| `source_memory_ids` | Tionscnamh ar ais chuig an gcuimhne |
| `behavior_tested` | Toradh RED/GREEN roghnach do scileanna smachta |

Scéimre iomlán: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Sampla: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Cén chuma atá ar scil dhea-dhriogtha

- **Description** = spreagadh uathlódála beacht (tascanna, comhaid, briathra) — ní dump sreabhadh oibre
- **Corp** = léarscáil + céimeanna + gaistí; is fearr naisc chuig comhaid bheo ná ábhar cóipeáilte
- **Buiséad línte** = sprioc 40–90 líne; rabhadh thar 120; scoilt thart ar ~160
- **Léarscáil vs smacht** = teastaíonn fíorú beo ó léarscáileanna fíricí; féadfaidh rialacha geata RED/GREEN roghnach a úsáid

Teimpléad: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Sampla: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Leagan amach an phacáiste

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

## Comhoiriúnacht óstaigh

| Samplaí óstaigh | Cosán tipiciúil scile tionscadail |
|-----------------|-----------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Scileanna úsáideora domhanda | `~/.agents/skills/`, `~/.claude/skills/`, … |

Suiteálann `npx skills add` sna gníomhairí a roghnaíonn tú. **Scríobhann** Distill scileanna áitiúla tionscadail ionas gur féidir iad a chur i commit agus a roinnt leis an bhfoireann.

## Sábháilteacht agus príobháideachas

- **Neamh-scriosta de réir réamhshocraithe** — is tuairisc amháin é skill-audit mura gcuireann tú `--fix` ar aghaidh
- **Ní athraíonn sé scileanna domhanda úsáideora riamh** — ní thuairiscíonn sé ach forluí
- **Ní scriosann sé eolaire scileanna riamh gan deimhniú**
- **Gan commit ciúin** — geata athbhreithnithe daonna ar aschur distill
- **Fanann an chuimhne leatsa** — seolann an pacáiste seo treoracha amháin; ní ghlaonn sé abhaile
- **Tá RED/GREEN iompraíochta roghnach** nuair nach bhfuil foghníomhairí ag an óstach (bratach `untested-gate?`)

Ná cuir rúin i scileanna driogtha. Is fearr pointeálacha chuig *ainmneacha* athróg comhshaoil, ní luachanna.

## Ceisteanna coitianta

**An bhfuil mem0 de dhíth orm?**  
Níl. Oibríonn aon dromchla cuimhne, lena n-áirítear nótaí a ghreamaíonn tú. Gan aon fhoinse cuimhne, stopann distill le teachtaireacht shoiléir.

**An scríobhfaidh sé mo scileanna atá ann cheana thar?**  
Scileanna amháin a roghnaíonn tú le haghaidh UPDATE le linn distill. Ní athscríobhann iniúchadh coirp riamh; seolann REFRESH ar ais chuig distill i gcónaí.

**Cá háit ar cheart do scileanna maireachtáil?**  
Is fearr `.agents/skills/` do stórtha ilghníomhairí. Fan comhsheasmhach leis an gcrann a úsáideann d’fhoireann cheana.

**Cén fáth a bhfuil scil as dáta níos measa ná aon scil?**  
Instálann uathlódáil léarscáil mhícheart i gcomhthéacs an ghníomhaire ar thascanna meaitseála. Tá skill-audit ann chun é sin a ghabháil.

**An féidir liom ceann amháin den dá scil a úsáid?**  
Is féidir, ach tá an lúb níos laige. Carnann Distill lobhadh gan iniúchadh; níl aon ábhar ar ardchaighdeán ag iniúchadh gan distill le cothabháil.

**An bhfuil baint aige seo le Anthropic / Vercel / OpenAI?**  
Níl. Leanann sé formáid oscailte [Agent Skills](https://agentskills.io) agus suiteáiltear é tríd an CLI pobail `npx skills`.

## Forbairt

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Nótaí rannpháirtí: [AGENTS.md](../../AGENTS.md). Log athruithe: [CHANGELOG.md](../../CHANGELOG.md).

### Treoirlínte eagarthóireachta

1. Coinnigh gach `skills/*/SKILL.md` caol; cuir doimhneacht i `references/`.
2. Is **spreagthaí amháin** iad cur síos — gan dump sreabhadh oibre sa frontmatter.
3. Fan iniompartha: gan aitheantais uirlisí óstaigh, gan cosáin bhaile absalóideacha.
4. Ní mór `name` sa frontmatter a bheith cothrom le hainm an eolaire tuismitheora.
5. Ardaigh `metadata.version` agus `CHANGELOG.md` ar athruithe infheicthe don úsáideoir.
6. Maireann taispeántais faoi `examples/`, ní faoi `skills/` riamh (nó suiteáiltear iad).

### Aistriúcháin a nuashonrú

Is é an Béarla (`README.md`) foinse na fírinne. Maireann aistriúcháin i `docs/i18n/README.<lang>.md`. Nuair a athraíonn tú doiciméadú atá infheicthe don úsáideoir, nuashonraigh an Béarla ar dtús, ansin athnuaigh na haistriúcháin.

## Ceadúnas

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Gaolmhar

- [Sonraíocht Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — aimsigh agus suiteáil scileanna
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [An pacáiste seo ar GitHub](https://github.com/alexio777/learn-on-the-job)
