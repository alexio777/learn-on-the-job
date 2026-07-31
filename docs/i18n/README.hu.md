# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Nyelvek:**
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
**Magyar** ·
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
[összes fordítás](README.md)

---

Ágenskészségek, amelyek a **projektmemóriát kurált, automatikusan betöltődő készségekké** alakítják — és megakadályozzák, hogy ezek a készségek elromoljanak.

A legtöbb memóriarendszer csak **halmoz**. Mindent megjegyez: zsákutcákat, ideiglenes trükköket, elavult következtetéseket. Ez a csomag két kiegészítő készséggel zárja a hurkot:

| Készség | Szerep |
|---------|--------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memória → ellenőrzött `SKILL.md` + eredetnyilvántartás (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Elcsúszás / átfedés / felfújódás → **KEEP · REFRESH · MERGE · PRUNE** |

Bármely [Agent Skills](https://agentskills.io)–kompatibilis gazdával működik: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot és társaik. Telepítés egyszer az [`npx skills`](https://github.com/vercel-labs/skills) segítségével; felfedezés a [skills.sh](https://skills.sh) oldalon.

## Miért létezik ez

A kódoló ágensek okosabbak, ha újra tudják használni, amit **a te repódban** tanultak. A munkamenet-memória (mem0, claude-mem, jegyzetek) jól halmoz — a nyers memória viszont gyenge automatikus betöltési jel:

- tartós tényeket kever egyszeri hibakereséssel
- elavul, amikor a kód elmozdul
- nem tanítja meg az ágenst, *mikor* töltse be a tudást

Az **Agent Skills** a felfedezést és a fokozatos betöltést oldja meg. A **Learn on the Job** a hiányzó híd: ellenőrzött mintákat kristályosít készségekké, majd auditálja őket, hogy az elavult térképek ne mérgezzék a következő feladatot.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Kinek szól

- Csapatoknak, akik **naponta** futtatnak kódoló ágenseket hosszú életű repókon
- Bárkinek, akinek az ágense már gyűjt projektmemóriát, de soha nem alakítja újrahasznosítható készségekké
- Karbantartóknak, akik olyan készségeket akarnak, amelyek **élő fájlokra mutatnak**, nem wiki-stílusú másolatokra, amelyek elcsúsznak
- Akik többágenses környezetbe szállítanak készségeket (`.agents/skills` / `.claude/skills`)

## Funkciók

- **Kétkészséges hurok** — tanulás (`distill-skill`) és a hibás elfelejtése (`skill-audit`)
- **Ellenőrzés élő fájlokon** — minden teherbíró állítás a jelenlegi fával szemben ellenőrizve
- **Eredetnyilvántartás** — olcsó elcsúszásjel (`source_of_truth` + `last_verified_git`)
- **Háttértől független memória** — mem0, claude-mem vagy egyszerű jegyzetek; ha nincs forrás, tiszta megállás
- **Hordozható** — nincsenek gazda-specifikus eszközazonosítók; több Agent Skills kliensen is működik
- **Alapértelmezetten biztonságos** — az audit csak jelent, amíg nem adod a `--fix` jelzőt; nincsenek csendes törlések
- **Elhelyezés hard-fail** — inkább kód/konfig/tesztek, mint kitalált készség gyártása
- **Fokozatos feltárás** — karcsú `SKILL.md` törzsek; a részletek a `references/` alatt

## Telepítés

### Ajánlott

```bash
npx skills add alexio777/learn-on-the-job
```

### Csak meghatározott készségek

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globális telepítés (minden projekt)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Meghatározott ágensek célzása

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### A csomag tartalmának listázása (telepítés nélkül)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Egyszeri használat telepítés nélkül

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Helyi klónból

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Későbbi frissítés

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Előfeltételek

| Követelmény | Miért |
|-------------|-------|
| **Git repozitórium** | A nyilvántartás rövid SHA-kat tárol; az elcsúszás a `git log`-ot használja |
| **Projektmemória** | Valami, amit a distill olvashat (lásd alább) |
| **Agent Skills gazda** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Memóriahátterek (az első elérhető nyer)

1. **mem0** (vagy hasonló projektmemória MCP/API) — szűrés erre a repóra
2. **claude-mem** / helyi megfigyeléstár
3. **Fájlrendszeres jegyzetek** — `MEMORY.md`, `docs/memory/`, munkamenet-átiratok, amikre rábököl

Ha semmi nem ad projekt-szintű memóriát, a `distill-skill` **tisztán megáll**, és elmondja, mit keresett. Soha nem talál ki memóriákat.

## Gyors kezdés

1. Dolgozz néhány munkamenetet a repóban bekapcsolt memóriával (vagy illeszd be a munkamenet-jegyzeteket).
2. Kérd az ágenst, hogy futtassa a **distill-skill**-t:

   > Desztillálj egy készséget arról, hogyan deployoljuk ezt az alkalmazást.

   Vagy kötegelt mód (téma nélkül):

   > Futtasd a distill-skill-t kötegelt módban minden sűrű memóriaklaszterre.

3. Nézd át a javasolt `.agents/skills/<name>/SKILL.md` fájlt és a nyilvántartás-bejegyzést. Ha rendben van, commitold.
4. További munka után futtasd a **skill-audit**-ot:

   > Auditáld a repó készségeit elavulás szempontjából.

5. Csak mechanikus linthez:

   > skill-audit --fix

6. Tartalomfrissítéshez futtasd a kiírt folytatásokat:

   > distill-skill deploy-wrangler

## Hogyan működik a hurok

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

### Kemény szabályok (mindkét készség)

1. **A memória nyers; a készségek kuráltak.** Soha ne ürítsd a memóriát szó szerint.
2. **Ellenőrizd élő fájlokkal.** Az ellenőrizetlen állítások óvatos megfogalmazássá válnak, nem kijelentésekké.
3. **Az audit észlel; a distill újraellenőriz.** Az audit nem írja át csendben a készségtörzseket.
4. **Elhelyezés hard-fail.** Inkább kód/konfig/tesztek, mint kitalált készség.
5. **Emberi ellenőrzési kapu.** Ne commitold csendben a desztillált készségeket.

## Készség-referencia

### distill-skill

**Mikor használd:** memória kikristályosítása automatikusan betöltődő készségekké; learn-on-the-job átfutás; ismétlődő minták `SKILL.md`-be fordítása.

| Mód | Bemenet | Viselkedés |
|-----|---------|------------|
| Egyedi | Téma vagy készségnév | Egy készséget desztillál |
| Kötegelt | Üres téma | Minden sűrű klaszter (ha >5 készség, előbb terv) |

**Csővezeték:** memória megkeresése → klaszterezés → dedup/címkézés (NEW/UPDATE/SKIP/PRUNE) → kihúzás és jelölés → élő ellenőrzés → írás → nyilvántartás → keep-iff-improves kapu → jelentés.

**Címkék:**

| Címke | Művelet |
|-------|---------|
| NEW | `SKILL.md` létrehozása |
| UPDATE | Tömör újraírás (soha nem append / soha nem „Recent updates”) |
| SKIP | Érintetlenül hagyás |
| PRUNE | Törlés javasolása (nincs csendes `rm`) |

**Írások:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Ha a repó már a `.claude/skills/` fát használja, az a fa és a hozzá tartozó nyilvántartás-útvonal kerül használatra. **Egy fa repónként — nincs kettős írás.**

Részletek: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) és a `references/` mappája.

### skill-audit

**Mikor használd:** készségek auditálása / frissítése / metszése; elavulás ellenőrzése; KEEP/REFRESH/MERGE/PRUNE osztályozás.

| Jelző | Jelentés |
|-------|----------|
| `--report-only` | Soha nem ír (többkészséges futtatások alapértelmezése) |
| `--fix` | Csak mechanikus lint + leírás-szűkítés + megerősített PRUNE-ok |
| `--changed-since <ref>` | Csak azok a készségek, amelyek forrásai megváltoztak a `<ref>` óta |

**Elsődleges címkék:**

| Címke | Jelentés | Tartalom-újraírás |
|-------|----------|-------------------|
| KEEP | Források tiszták, a trigger éles | — |
| REFRESH | Elcsúszás vagy elavult állítások | Futtasd: `distill-skill <name>` |
| MERGE | Átfedés ugyanazokon a forrásokon | A felhasználó választja a gazdát |
| PRUNE | A tárgy eltűnt | Törlés megerősítése + nyilvántartás-bejegyzés eldobása |

**Mellékjelzők** (soha nem helyettesítik az elsődleges címkét): `prime?`, `untested-gate?`, opcionális használati jelzők `never-loaded` / `hot-but-flagged`.

Részletek: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Eredetnyilvántartás (provenance ledger)

Mellékfájl (soha nem a `skills/` alatt, hogy ne töltődjön be automatikusan):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Mező | Cél |
|------|-----|
| `source_of_truth` | Élő fájlok, amelyeket a készség leképez — olcsó elcsúszásjel |
| `last_verified_git` | Rövid SHA, amikor az állításokat utoljára megerősítették |
| `source_memory_ids` | Eredet vissza a memóriába |
| `behavior_tested` | Opcionális RED/GREEN kimenet diszciplína-készségekhez |

Teljes séma: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Példa: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Milyen a jó desztillált készség

- **Description** = pontos automatikus betöltési trigger (feladatok, fájlok, igék) — nem munkafolyamat-kiírás
- **Törzs** = térkép + lépések + buktatók; inkább hivatkozások élő fájlokra, mint másolt tartalom
- **Sorkeret** = cél 40–90 sor; figyelmeztetés 120 felett; vágás ~160 körül
- **Térkép vs. diszciplína** = a ténytérképek élő ellenőrzést igényelnek; a kapuszabályok használhatnak opcionális RED/GREEN-t

Sablon: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Minta: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Csomagelrendezés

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

## Gazdakompatibilitás

| Gazda példák | Tipikus projekt-készségút |
|--------------|---------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globális felhasználói készségek | `~/.agents/skills/`, `~/.claude/skills/`, … |

Az `npx skills add` a kiválasztott ágensekbe telepít. A distill **projekt-helyi** készségeket ír, hogy commitolhatók és a csapattal megoszthatók legyenek.

## Biztonság és adatvédelem

- **Alapértelmezetten nem romboló** — a skill-audit csak jelent, amíg nincs `--fix`
- **Soha nem szerkeszti a felhasználói globális készségeket** — csak az átfedést jelenti
- **Soha nem töröl készségkönyvtárakat megerősítés nélkül**
- **Nincsenek csendes commitok** — emberi ellenőrzés a distill kimenetén
- **A memória a tiéd marad** — a csomag csak utasításokat szállít; nem telefonál haza
- **A viselkedési RED/GREEN** opcionális, ha a gazdának nincsenek alágensei (jelölve: `untested-gate?`)

Ne tegyél titkokat a desztillált készségekbe. Inkább környezeti változó *nevekre* mutass, ne értékekre.

## Gyakori kérdések

**Szükségem van mem0-ra?**  
Nem. Bármely memóriafelület működik, beleértve a beillesztett jegyzeteket is. Memóriaforrás nélkül a distill egyértelmű üzenettel megáll.

**Felülírja a meglévő készségeimet?**  
Csak azokat, amelyeket desztill során UPDATE-re jelölsz. Az audit soha nem írja át a törzseket; a REFRESH mindig visszavezet a distill-hez.

**Hol legyenek a készségek?**  
Többágenses repóknál inkább `.agents/skills/`. Maradj annak a fának a konzisztenciájánál, amelyet a csapatod már használ.

**Miért rosszabb az elavult készség, mint a semmi?**  
Az automatikus betöltés rossz térképet injektál az ágens kontextusába az egyező feladatoknál. A skill-audit ezért létezik.

**Használhatom csak az egyiket a két készség közül?**  
Igen, de a hurok gyengébb. Distill audit nélkül elavulást halmoz; audit distill nélkül nincs mit jó minőségben karbantartani.

**Kapcsolódik az Anthropic / Vercel / OpenAI-hoz?**  
Nem. Az nyílt [Agent Skills](https://agentskills.io) formátumot követi, és a közösségi `npx skills` CLI-n keresztül települ.

## Fejlesztés

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Közreműködői jegyzetek: [AGENTS.md](../../AGENTS.md). Változásnapló: [CHANGELOG.md](../../CHANGELOG.md).

### Szerkesztési irányelvek

1. Minden `skills/*/SKILL.md` maradjon karcsú; a mélységet tedd a `references/` alá.
2. A leírások **csak triggerek** — ne legyen munkafolyamat-kiírás a frontmatterben.
3. Maradj hordozható: ne legyenek gazda-specifikus eszközazonosítók, ne legyenek abszolút home-útvonalak.
4. A frontmatter `name` mezőjének egyeznie kell a szülőkönyvtár nevével.
5. Felhasználó számára látható változásoknál emeld a `metadata.version`-t és frissítsd a `CHANGELOG.md`-t.
6. A demók az `examples/` alatt élnek, soha nem a `skills/` alatt (különben települnek).

### Fordítások frissítése

Az angol (`README.md`) az igazság forrása. A fordítások a `docs/i18n/README.<lang>.md` fájlokban élnek. Felhasználói dokumentáció változásakor először az angolt frissítsd, aztán a fordításokat.

## Licenc

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Kapcsolódó

- [Agent Skills specifikáció](https://agentskills.io)
- [skills.sh](https://skills.sh) — készségek felfedezése és telepítése
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Ez a csomag a GitHubon](https://github.com/alexio777/learn-on-the-job)
