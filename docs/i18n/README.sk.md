# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Jazyky:**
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
**Slovenčina** ·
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
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[všetky preklady](README.md)

---

Zručnosti pre agentov, ktoré **premenia pamäť projektu na kurátorované, automaticky načítané skills** — a zabránia im, aby zhnili.

Väčšina pamäťových systémov len **hromadí**. Pamätajú si všetko: slepé uličky, dočasné hacky, zastarané závery. Tento balík uzatvára slučku dvoma doplňujúcimi sa zručnosťami:

| Skill | Úloha |
|-------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Pamäť → overený `SKILL.md` + kniha pôvodu (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / prekrytie / nafúknutie → **KEEP · REFRESH · MERGE · PRUNE** |

Funguje s ľubovoľným hostiteľom kompatibilným s [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot a podobnými. Inštalácia raz cez [`npx skills`](https://github.com/vercel-labs/skills); objavovanie na [skills.sh](https://skills.sh).

## Prečo to existuje

Kódovacie agenty sú múdrejšie, keď môžu znova použiť to, čo sa naučili **vo vašom repozitári**. Sezná pamäť (mem0, claude-mem, poznámky) skvele hromadí — ale surová pamäť je zlý spúšťač automatického načítania:

- mieša trvalé fakty s jednorazovým ladením
- zastaráva, keď sa kód posunie
- neučí agenta, *kedy* má znalosť načítať

**Agent Skills** riešia objavovanie a progresívne načítanie. **Learn on the Job** je chýbajúci most: kryštalizuje overené vzory do skills a potom ich audituje, aby zastarané mapy neotrávili ďalšiu úlohu.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Pre koho je

- Tímy, ktoré **denne** spúšťajú kódovacie agenty na dlhožijúcich repozitároch
- Ktokoľvek, ktorého agent už drží projektovú pamäť, ale nikdy ju nepremení na znovupoužiteľné skills
- Správcovia, ktorí chcú skills, ktoré **ukazujú na živé súbory**, nie wiki-style kopírovanie, ktoré sa vzdiali
- Ľudia dodávajúci skills do multi-agent nastavení (`.agents/skills` / `.claude/skills`)

## Funkcie

- **Slučka dvoch skills** — učenie (`distill-skill`) a zabúdanie toho, čo je zle (`skill-audit`)
- **Overenie proti živým súborom** — každé nosné tvrdenie sa kontroluje voči aktuálnemu stromu
- **Kniha pôvodu (provenance ledger)** — lacný signál driftu (`source_of_truth` + `last_verified_git`)
- **Pamäť nezávislá od backendu** — mem0, claude-mem alebo obyčajné poznámky; bezpečne sa zastaví, ak nič nie je
- **Prenositeľné** — bez ID nástrojov viazaných na jedného hostiteľa; funguje naprieč klientmi Agent Skills
- **V predvolenom stave bezpečné** — audit je len report, ak nepoužijete `--fix`; žiadne tiché mazania
- **Tvrdé odmietnutie zlého umiestnenia** — radšej kód/konfigurácia/testy než vymýšľanie skill
- **Progresívne odhaľovanie** — štíhle telá `SKILL.md`; detaily v `references/`

## Inštalácia

### Odporúčané

```bash
npx skills add alexio777/learn-on-the-job
```

### Iba vybrané skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globálna inštalácia (všetky projekty)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Cielenie na konkrétnych agentov

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Zoznam obsahu balíka (bez inštalácie)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Jednorazové použitie bez inštalácie

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Z lokálneho klonu

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Neskoršia aktualizácia

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Predpoklady

| Požiadavka | Prečo |
|------------|-------|
| **Git repozitár** | Ledger ukladá krátke SHA; drift používa `git log` |
| **Projektová pamäť** | Niečo, čo distill číta (pozri nižšie) |
| **Hostiteľ Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backendy pamäte (prvý dostupný vyhráva)

1. **mem0** (alebo podobné MCP/API projektovej pamäte) — filtrujte na tento repozitár
2. **claude-mem** / lokálne úložisko pozorovaní
3. **Súborové poznámky** — `MEMORY.md`, `docs/memory/`, prepisy sedení, na ktoré ukážete

Ak nič nevydá pamäte v rozsahu projektu, `distill-skill` sa **čisto zastaví** a nahlási, čo hľadal. Nikdy nevymýšľa pamäte.

## Rýchly štart

1. Pracujte v repozitári niekoľko sedení so zapnutou pamäťou (alebo vložte poznámky zo sedení).
2. Požiadajte agenta, aby spustil **distill-skill**:

   > Destiluj skill o tom, ako nasadzujeme túto aplikáciu.

   Alebo dávkový režim (bez témy):

   > Spusti distill-skill v dávkovom režime pre každý hustý zhluk pamäte.

3. Skontrolujte navrhovaný `.agents/skills/<name>/SKILL.md` a záznam v ledgeri. Commitnite, až budete spokojní.
4. Po ďalšej práci spustite **skill-audit**:

   > Zaudituj skills v repozitári kvôli hnitiu.

5. Iba mechanický lint:

   > skill-audit --fix

6. Na obnovenie obsahu spustite vytlačené následné kroky:

   > distill-skill deploy-wrangler

## Ako slučka funguje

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

### Tvrdé pravidlá (obe skills)

1. **Pamäť je surová; skills sú kurátorované.** Nikdy neodkladajte pamäť doslova.
2. **Overujte proti živým súborom.** Neoverené tvrdenia sa stávajú výhradami, nie aserciami.
3. **Audit deteguje; distill znova overuje.** Audit ticho neprepisuje telá skills.
4. **Tvrdé odmietnutie zlého umiestnenia.** Preferujte kód/konfiguráciu/testy pred vymýšľaním skill.
5. **Ľudská brána kontroly.** Destilované skills neticho necommitujte.

## Referencia skills

### distill-skill

**Kedy použiť:** kryštalizovať pamäť do automaticky načítaných skills; priechod learn-on-the-job; previesť opakujúce sa vzory do `SKILL.md`.

| Režim | Vstup | Správanie |
|-------|-------|-----------|
| Single | Téma alebo meno skill | Destiluje jednu skill |
| Batch | Prázdna téma | Každý hustý zhluk (limit: najprv plán, ak >5 skills) |

**Pipeline:** nájdi pamäť → zhlukuj → deduplikuj/označ (NEW/UPDATE/SKIP/PRUNE) → stiahni a označ → over naživo → zapíš → ledger → brána keep-iff-improves → report.

**Štítky:**

| Štítok | Akcia |
|--------|-------|
| NEW | Vytvor `SKILL.md` |
| UPDATE | Kompaktný prepis (nikdy append / nikdy „Recent updates“) |
| SKIP | Nechaj nedotknuté |
| PRUNE | Navrhni zmazanie (žiadne tiché `rm`) |

**Zapisuje:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Ak repozitár už používa `.claude/skills/`, použije sa tento strom a zodpovedajúca cesta ledgeru. **Jeden strom na repozitár — žiadny dual-write.**

Podrobnosti: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) a jeho `references/`.

### skill-audit

**Kedy použiť:** auditovať / obnovovať / orezávať skills; kontrolovať hnitie; klasifikovať KEEP/REFRESH/MERGE/PRUNE.

| Prepínač | Význam |
|----------|--------|
| `--report-only` | Nikdy nezapisuje (predvolené pre behy s viacerými skills) |
| `--fix` | Mechanický lint + utiahnutie description + iba potvrdené PRUNE |
| `--changed-since <ref>` | Iba skills, ktorých zdroje sa zmenili od `<ref>` |

**Primárne štítky:**

| Štítok | Význam | Prepis obsahu |
|--------|--------|---------------|
| KEEP | Zdroje čisté, spúšťač ostrý | — |
| REFRESH | Drift alebo zastarané tvrdenia | Spusti `distill-skill <name>` |
| MERGE | Prekrytie na rovnakých zdrojoch | Používateľ zvolí vlastníka |
| PRUNE | Predmet zmizol | Potvrď zmazanie + drop v ledgeri |

**Vedľajšie príznaky** (nikdy nenahrádzajú primárny štítok): `prime?`, `untested-gate?`, voliteľné príznaky použitia `never-loaded` / `hot-but-flagged`.

Podrobnosti: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Kniha pôvodu (provenance ledger)

Bočný súbor (nikdy pod `skills/`, aby sa nikdy nenačítal automaticky):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Pole | Účel |
|------|------|
| `source_of_truth` | Živé súbory, ktoré skill mapuje — lacný signál driftu |
| `last_verified_git` | Krátky SHA, keď boli tvrdenia naposledy potvrdené |
| `source_memory_ids` | Pôvod späť do pamäte |
| `behavior_tested` | Voliteľný výsledok RED/GREEN pre skills disciplíny |

Úplná schéma: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Príklad: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Ako vyzerá dobrá destilovaná skill

- **Description** = presný spúšťač automatického načítania (úlohy, súbory, slovesá) — nie výpis workflow
- **Telo** = mapa + kroky + pasce; radšej odkazy na živé súbory než skopírovaný obsah
- **Rozpočet riadkov** = cieľ 40–90 riadkov; varovanie nad 120; rozdelenie nad ~160
- **Mapa vs disciplína** = mapy faktov potrebujú živé overenie; pravidlá brán môžu použiť voliteľné RED/GREEN

Šablóna: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Ukážka: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Rozloženie balíka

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

## Kompatibilita hostiteľov

| Príklady hostiteľov | Typická cesta skills v projekte |
|---------------------|---------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globálne používateľské skills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` inštaluje do agentov, ktoré vyberiete. Distill **zapisuje** projektové skills, aby ich bolo možné commitnúť a zdieľať s tímom.

## Bezpečnosť a súkromie

- **V predvolenom stave nedestruktívne** — skill-audit je len report, ak nepoužijete `--fix`
- **Nikdy neupravuje globálne používateľské skills** — iba hlási prekrytie
- **Nikdy nemaže adresáre skills bez potvrdenia**
- **Žiadne tiché commity** — ľudská brána kontroly na výstupe distill
- **Pamäť ostáva vaša** — tento balík dodáva len inštrukcie; nevolá domov
- **Behaviorálne RED/GREEN** je voliteľné, keď hostiteľ nemá subagentov (označené `untested-gate?`)

Do destilovaných skills nedávajte tajomstvá. Preferujte ukazovatele na *názvy* premenných prostredia, nie na hodnoty.

## Často kladené otázky

**Potrebujem mem0?**  
Nie. Funguje akákoľvek pamäťová plocha vrátane vložených poznámok. Bez zdroja pamäte sa distill jasne zastaví.

**Prepíše to moje existujúce skills?**  
Len tie, ktoré pri distill vyberiete pre UPDATE. Audit nikdy neprepisuje telá; REFRESH vždy vedie späť cez distill.

**Kde by mali skills bývať?**  
Pre multi-agent repozitáre preferujte `.agents/skills/`. Zostaňte konzistentní so stromom, ktorý tím už používa.

**Prečo je zastaraná skill horšia než žiadna?**  
Automatické načítanie vstrekuje zlú mapu do kontextu agenta pri zodpovedajúcich úlohách. skill-audit existuje, aby to zachytil.

**Môžem používať len jednu z dvoch skills?**  
Áno, ale slučka je slabšia. Distill bez auditu hromadí hnitie; audit bez distill nemá kvalitný obsah na údržbu.

**Je to spriaznené s Anthropic / Vercel / OpenAI?**  
Nie. Dodržiava otvorený formát [Agent Skills](https://agentskills.io) a inštaluje sa cez komunitné CLI `npx skills`.

## Vývoj

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Poznámky pre prispievateľov: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Pokyny na úpravy

1. Každý `skills/*/SKILL.md` držte štíhly; hĺbku dajte do `references/`.
2. Descriptions sú **iba spúšťače** — vo frontmatteri žiadne výpisy workflow.
3. Zostaňte prenositeľní: bez ID nástrojov hostiteľa, bez absolútnych ciest domovského adresára.
4. `name` vo frontmatteri musí byť rovnaké ako meno nadradeného adresára.
5. Pri zmenách viditeľných pre používateľa zdvihnite `metadata.version` a `CHANGELOG.md`.
6. Demo žijú pod `examples/`, nikdy pod `skills/` (inak sa nainštalujú).

### Aktualizácia prekladov

Angličtina (`README.md`) je zdroj pravdy. Preklady sú v `docs/i18n/README.<lang>.md`. Keď meníte docs pre používateľa, najprv aktualizujte angličtinu, potom obnovte preklady.

## Licencia

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Súvisiace

- [Špecifikácia Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — objavujte a inštalujte skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Tento balík na GitHube](https://github.com/alexio777/learn-on-the-job)
