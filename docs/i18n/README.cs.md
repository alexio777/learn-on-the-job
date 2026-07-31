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
**Čeština** ·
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
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[všechny překlady](README.md)

---

Dovednosti pro agenty, které **proměňují paměť projektu v kurátorované, automaticky načítané skills** — a brání jim, aby shnily.

Většina paměťových systémů jen **hromadí**. Pamatují si všechno: slepé uličky, dočasné hacky, zastaralé závěry. Tento balíček uzavírá smyčku dvěma doplňujícími se dovednostmi:

| Skill | Role |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Paměť → ověřený `SKILL.md` + kniha původu (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / překryv / nafouknutí → **KEEP · REFRESH · MERGE · PRUNE** |

Funguje s libovolným hostitelem kompatibilním s [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot a podobnými. Instalace jednou přes [`npx skills`](https://github.com/vercel-labs/skills); objevování na [skills.sh](https://skills.sh).

## Proč to existuje

Kódovací agenti jsou chytřejší, když mohou znovu použít to, co se naučili **ve vašem repozitáři**. Sezení paměť (mem0, claude-mem, poznámky) skvěle hromadí — ale surová paměť je špatný spouštěč automatického načítání:

- mísí trvalá fakta s jednorázovým laděním
- zastarává, když se kód posune
- neučí agenta, *kdy* má znalost načíst

**Agent Skills** řeší objevování a progresivní načítání. **Learn on the Job** je chybějící most: krystalizuje ověřené vzory do skills a poté je audituje, aby zastaralé mapy neotrávily další úkol.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Pro koho je

- Týmy, které **denně** spouštějí kódovací agenty na dlouhožijících repozitářích
- Kdokoli, jehož agent už drží projektovou paměť, ale nikdy ji nepromění v znovupoužitelné skills
- Správci, kteří chtějí skills, jež **ukazují na živé soubory**, ne wiki-style kopírování, které se vzdaluje
- Lidé dodávající skills do multi-agent nastavení (`.agents/skills` / `.claude/skills`)

## Funkce

- **Smyčka dvou skills** — učení (`distill-skill`) a zapomínání toho, co je špatně (`skill-audit`)
- **Ověření proti živým souborům** — každé nosné tvrzení se kontroluje vůči aktuálnímu stromu
- **Kniha původu (provenance ledger)** — levný signál driftu (`source_of_truth` + `last_verified_git`)
- **Paměť nezávislá na backendu** — mem0, claude-mem nebo obyčejné poznámky; bezpečně se zastaví, pokud nic není
- **Přenositelné** — bez ID nástrojů vázaných na jednoho hostitele; funguje napříč klienty Agent Skills
- **Ve výchozím stavu bezpečné** — audit je jen report, pokud nepoužijete `--fix`; žádná tichá mazání
- **Tvrdé odmítnutí špatného umístění** — raději kód/konfigurace/testy než vymýšlení skill
- **Progresivní odhalování** — štíhlá těla `SKILL.md`; detaily v `references/`

## Instalace

### Doporučeno

```bash
npx skills add alexio777/learn-on-the-job
```

### Pouze vybrané skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globální instalace (všechny projekty)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Cílení na konkrétní agenty

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Seznam obsahu balíčku (bez instalace)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Jednorázové použití bez instalace

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Z lokálního klonu

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Pozdější aktualizace

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Předpoklady

| Požadavek | Proč |
|-----------|------|
| **Git repozitář** | Ledger ukládá krátké SHA; drift používá `git log` |
| **Projektová paměť** | Něco, co distill čte (viz níže) |
| **Hostitel Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backendy paměti (první dostupný vyhrává)

1. **mem0** (nebo podobné MCP/API projektové paměti) — filtrujte na tento repozitář
2. **claude-mem** / lokální úložiště pozorování
3. **Souborové poznámky** — `MEMORY.md`, `docs/memory/`, přepisy sezení, na které ukážete

Pokud nic nevydá paměti v rozsahu projektu, `distill-skill` se **čistě zastaví** a nahlásí, co hledal. Nikdy nevymýšlí paměti.

## Rychlý start

1. Pracujte v repozitáři několik sezení se zapnutou pamětí (nebo vložte poznámky ze sezení).
2. Požádejte agenta, aby spustil **distill-skill**:

   > Destiluj skill o tom, jak nasazujeme tuto aplikaci.

   Nebo dávkový režim (bez tématu):

   > Spusť distill-skill v dávkovém režimu pro každý hustý shluk paměti.

3. Zkontrolujte navrhovaný `.agents/skills/<name>/SKILL.md` a záznam v ledgeru. Commitněte, až budete spokojeni.
4. Po další práci spusťte **skill-audit**:

   > Zaudituj skills v repozitáři kvůli hnití.

5. Pouze mechanický lint:

   > skill-audit --fix

6. Pro obnovení obsahu spusťte vytištěné následné kroky:

   > distill-skill deploy-wrangler

## Jak smyčka funguje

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

### Tvrdá pravidla (obě skills)

1. **Paměť je surová; skills jsou kurátorované.** Nikdy neodkládejte paměť doslova.
2. **Ověřujte proti živým souborům.** Neověřená tvrzení se stávají výhradami, ne asercemi.
3. **Audit detekuje; distill znovu ověřuje.** Audit tiše nepřepisuje těla skills.
4. **Tvrdé odmítnutí špatného umístění.** Preferujte kód/konfiguraci/testy před vymýšlením skill.
5. **Lidská brána kontroly.** Destilované skills neticho necommitujte.

## Reference skills

### distill-skill

**Kdy použít:** krystalizovat paměť do automaticky načítaných skills; průchod learn-on-the-job; převést opakující se vzory do `SKILL.md`.

| Režim | Vstup | Chování |
|-------|-------|---------|
| Single | Téma nebo jméno skill | Destiluje jednu skill |
| Batch | Prázdné téma | Každý hustý shluk (limit: nejdřív plán, pokud >5 skills) |

**Pipeline:** najdi paměť → shlukuj → deduplikuj/označ (NEW/UPDATE/SKIP/PRUNE) → stáhni a označ → ověř živě → zapiš → ledger → brána keep-iff-improves → report.

**Štítky:**

| Štítek | Akce |
|--------|------|
| NEW | Vytvoř `SKILL.md` |
| UPDATE | Kompaktní přepis (nikdy append / nikdy „Recent updates“) |
| SKIP | Nech nedotčené |
| PRUNE | Navrhni smazání (žádné tiché `rm`) |

**Zapisuje:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Pokud repozitář už používá `.claude/skills/`, použije se tento strom a odpovídající cesta ledgeru. **Jeden strom na repozitář — žádný dual-write.**

Podrobnosti: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) a jeho `references/`.

### skill-audit

**Kdy použít:** auditovat / obnovovat / prořezávat skills; kontrolovat hnití; klasifikovat KEEP/REFRESH/MERGE/PRUNE.

| Přepínač | Význam |
|----------|--------|
| `--report-only` | Nikdy nezapisuje (výchozí pro běhy s více skills) |
| `--fix` | Mechanický lint + utažení description + pouze potvrzené PRUNE |
| `--changed-since <ref>` | Pouze skills, jejichž zdroje se změnily od `<ref>` |

**Primární štítky:**

| Štítek | Význam | Přepis obsahu |
|--------|--------|---------------|
| KEEP | Zdroje čisté, spouštěč ostrý | — |
| REFRESH | Drift nebo zastaralá tvrzení | Spusť `distill-skill <name>` |
| MERGE | Překryv na stejných zdrojích | Uživatel zvolí vlastníka |
| PRUNE | Předmět zmizel | Potvrď smazání + drop v ledgeru |

**Vedlejší příznaky** (nikdy nenahrazují primární štítek): `prime?`, `untested-gate?`, volitelné příznaky použití `never-loaded` / `hot-but-flagged`.

Podrobnosti: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Kniha původu (provenance ledger)

Postranní soubor (nikdy pod `skills/`, aby se nikdy nenačetl automaticky):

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
| `source_of_truth` | Živé soubory, které skill mapuje — levný signál driftu |
| `last_verified_git` | Krátký SHA, kdy byla tvrzení naposledy potvrzena |
| `source_memory_ids` | Původ zpět do paměti |
| `behavior_tested` | Volitelný výsledek RED/GREEN pro skills disciplíny |

Úplné schéma: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Příklad: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Jak vypadá dobrá destilovaná skill

- **Description** = přesný spouštěč automatického načítání (úkoly, soubory, slovesa) — ne výpis workflow
- **Tělo** = mapa + kroky + pastičky; raději odkazy na živé soubory než zkopírovaný obsah
- **Rozpočet řádků** = cíl 40–90 řádků; varování nad 120; rozdělení nad ~160
- **Mapa vs disciplína** = mapy faktů potřebují živé ověření; pravidla bran mohou použít volitelné RED/GREEN

Šablona: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Ukázka: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Rozložení balíčku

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

## Kompatibilita hostitelů

| Příklady hostitelů | Typická cesta skills v projektu |
|--------------------|---------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globální uživatelské skills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instaluje do agentů, které vyberete. Distill **zapisuje** projektové skills, aby je bylo možné commitnout a sdílet s týmem.

## Bezpečnost a soukromí

- **Ve výchozím stavu nedestruktivní** — skill-audit je jen report, pokud nepoužijete `--fix`
- **Nikdy neupravuje globální uživatelské skills** — pouze hlásí překryv
- **Nikdy nemaže adresáře skills bez potvrzení**
- **Žádné tiché commity** — lidská brána kontroly na výstupu distill
- **Paměť zůstává vaše** — tento balíček dodává jen instrukce; nevolá domů
- **Behaviorální RED/GREEN** je volitelné, když hostitel nemá subagenty (označeno `untested-gate?`)

Do destilovaných skills nedávejte tajemství. Preferujte ukazatele na *názvy* proměnných prostředí, ne na hodnoty.

## Často kladené otázky

**Potřebuji mem0?**  
Ne. Funguje jakákoli paměťová plocha, včetně vložených poznámek. Bez zdroje paměti se distill jasně zastaví.

**Přepíše to mé existující skills?**  
Jen ty, které při distill vyberete pro UPDATE. Audit nikdy nepřepisuje těla; REFRESH vždy vede zpět přes distill.

**Kde by měly skills bydlet?**  
Pro multi-agent repozitáře preferujte `.agents/skills/`. Zůstaňte konzistentní se stromem, který tým už používá.

**Proč je zastaralá skill horší než žádná?**  
Automatické načítání vstříkne špatnou mapu do kontextu agenta u odpovídajících úkolů. skill-audit existuje, aby to zachytil.

**Mohu používat jen jednu ze dvou skills?**  
Ano, ale smyčka je slabší. Distill bez auditu hromadí hnití; audit bez distill nemá kvalitní obsah k údržbě.

**Je to spřízněno s Anthropic / Vercel / OpenAI?**  
Ne. Dodržuje otevřený formát [Agent Skills](https://agentskills.io) a instaluje se přes komunitní CLI `npx skills`.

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

Poznámky pro přispěvatele: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Pokyny pro úpravy

1. Každý `skills/*/SKILL.md` držte štíhlý; hloubku dejte do `references/`.
2. Descriptions jsou **pouze spouštěče** — ve frontmatteru žádné výpisy workflow.
3. Zůstaňte přenositelní: bez ID nástrojů hostitele, bez absolutních cest domovského adresáře.
4. `name` ve frontmatteru musí být stejné jako jméno nadřazeného adresáře.
5. Při změnách viditelných pro uživatele zvedněte `metadata.version` a `CHANGELOG.md`.
6. Demo žijí pod `examples/`, nikdy pod `skills/` (jinak se nainstalují).

### Aktualizace překladů

Angličtina (`README.md`) je zdroj pravdy. Překlady jsou v `docs/i18n/README.<lang>.md`. Když měníte docs pro uživatele, nejdřív aktualizujte angličtinu, pak obnovte překlady.

## Licence

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Související

- [Specifikace Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — objevujte a instalujte skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Tento balíček na GitHubu](https://github.com/alexio777/learn-on-the-job)
