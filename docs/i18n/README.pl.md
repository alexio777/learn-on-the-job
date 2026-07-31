# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Języki:**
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
**Polski** ·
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
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[wszystkie tłumaczenia](README.md)

---

Umiejętności agenta, które **zamieniają pamięć projektu w kuratorowane, automatycznie ładowane skills** — i nie pozwalają im gnić.

Większość systemów pamięci tylko **gromadzi**. Pamiętają wszystko: ślepe uliczki, tymczasowe haki, przestarzałe wnioski. Ten pakiet zamyka pętlę dwiema uzupełniającymi się umiejętnościami:

| Skill | Rola |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Pamięć → zweryfikowany `SKILL.md` + rejestr pochodzenia (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Dryf / nakładanie / rozrost → **KEEP · REFRESH · MERGE · PRUNE** |

Działa z dowolnym hostem zgodnym z [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot i podobnymi. Instalacja raz przez [`npx skills`](https://github.com/vercel-labs/skills); odkrywanie na [skills.sh](https://skills.sh).

## Po co to istnieje

Agenci kodujący stają się mądrzejsi, gdy mogą ponownie wykorzystać to, czego nauczyli się **w Twoim repozytorium**. Pamięć sesji (mem0, claude-mem, notatki) świetnie gromadzi — ale surowa pamięć to słaby wyzwalacz auto-ładowania:

- miesza trwałe fakty z jednorazowym debugowaniem
- starzeje się, gdy kod się przesuwa
- nie uczy agenta, *kiedy* załadować wiedzę

**Agent Skills** rozwiązują odkrywanie i progresywne ładowanie. **Learn on the Job** to brakujący most: krystalizuje zweryfikowane wzorce w skills, a potem je audytuje, by nieaktualne mapy nie zatruwały następnego zadania.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Dla kogo jest

- Zespoły, które **codziennie** uruchamiają agentów kodujących na długo żyjących repozytoriach
- Każdy, czyj agent już trzyma pamięć projektu, ale nigdy nie zamienia jej w wielokrotnego użytku skills
- Opiekunowie, którzy chcą skills **wskazujących na żywe pliki**, a nie wiki-kopiuj-wklej, które dryfują
- Osoby dostarczające skills do konfiguracji multi-agent (`.agents/skills` / `.claude/skills`)

## Funkcje

- **Pętla dwóch skills** — uczenie (`distill-skill`) i zapominanie tego, co błędne (`skill-audit`)
- **Weryfikacja względem żywych plików** — każde nośne twierdzenie jest sprawdzane wobec bieżącego drzewa
- **Rejestr pochodzenia (provenance ledger)** — tani sygnał dryfu (`source_of_truth` + `last_verified_git`)
- **Pamięć niezależna od backendu** — mem0, claude-mem lub zwykłe notatki; bezpiecznie się zatrzymuje, gdy nic nie ma
- **Przenośność** — bez ID narzędzi powiązanych z jednym hostem; działa na klientach Agent Skills
- **Bezpieczeństwo domyślne** — audyt to tylko raport, chyba że podasz `--fix`; bez cichych usunięć
- **Twarde odrzucenie złego umiejscowienia** — woli kod/konfigurację/testy niż fabrykowanie skill
- **Progresywne ujawnianie** — szczupłe ciała `SKILL.md`; szczegóły w `references/`

## Instalacja

### Zalecane

```bash
npx skills add alexio777/learn-on-the-job
```

### Tylko wybrane skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Instalacja globalna (wszystkie projekty)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Wybrane agenty

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Lista zawartości pakietu (bez instalacji)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Jednorazowe użycie bez instalacji

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Z lokalnego klonu

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Późniejsza aktualizacja

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Wymagania wstępne

| Wymaganie | Dlaczego |
|-----------|----------|
| **Repozytorium Git** | Ledger przechowuje krótkie SHA; dryf używa `git log` |
| **Pamięć projektu** | Coś, co distill może czytać (patrz niżej) |
| **Host Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backendy pamięci (pierwszy dostępny wygrywa)

1. **mem0** (lub podobne MCP/API pamięci projektu) — filtruj do tego repozytorium
2. **claude-mem** / lokalny magazyn obserwacji
3. **Notatki w systemie plików** — `MEMORY.md`, `docs/memory/`, transkrypty sesji, na które wskażesz

Jeśli nic nie dostarczy pamięci w zakresie projektu, `distill-skill` **czysto się zatrzymuje** i raportuje, czego szukał. Nigdy nie wymyśla pamięci.

## Szybki start

1. Pracuj w repozytorium przez kilka sesji z włączoną pamięcią (lub wklej notatki z sesji).
2. Poproś agenta o uruchomienie **distill-skill**:

   > Wydestyluj skill o tym, jak wdrażamy tę aplikację.

   Albo tryb wsadowy (bez tematu):

   > Uruchom distill-skill w trybie wsadowym dla każdego gęstego klastra pamięci.

3. Przejrzyj proponowany `.agents/skills/<name>/SKILL.md` i wpis w ledgerze. Zrób commit, gdy będziesz zadowolony.
4. Po dalszej pracy uruchom **skill-audit**:

   > Zrób audyt skills w repozytorium pod kątem gnicia.

5. Tylko mechaniczny lint:

   > skill-audit --fix

6. Do odświeżenia treści uruchom wydrukowane follow-upy:

   > distill-skill deploy-wrangler

## Jak działa pętla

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

### Twarde reguły (obie skills)

1. **Pamięć jest surowa; skills są kuratorowane.** Nigdy nie zrzucaj pamięci dosłownie.
2. **Weryfikuj względem żywych plików.** Niezweryfikowane twierdzenia stają się zastrzeżeniami, nie asercjami.
3. **Audyt wykrywa; distill ponownie weryfikuje.** Audyt nie przepisuje cicho ciał skills.
4. **Twarde odrzucenie złego umiejscowienia.** Preferuj kod/konfigurację/testy zamiast fabrykowania skill.
5. **Brama przeglądu człowieka.** Nie commituj cicho wydestylowanych skills.

## Leksykon skills

### distill-skill

**Kiedy używać:** krystalizować pamięć w automatycznie ładowane skills; przebieg learn-on-the-job; zamieniać powtarzające się wzorce w `SKILL.md`.

| Tryb | Wejście | Zachowanie |
|------|---------|------------|
| Single | Temat lub nazwa skill | Destyluje jedną skill |
| Batch | Pusty temat | Każdy gęsty klaster (limit: najpierw plan, jeśli >5 skills) |

**Pipeline:** zlokalizuj pamięć → klasteryzuj → dedup/etykietuj (NEW/UPDATE/SKIP/PRUNE) → pobierz i oznacz → zweryfikuj na żywo → zapisz → ledger → brama keep-iff-improves → raport.

**Etykiety:**

| Etykieta | Akcja |
|----------|-------|
| NEW | Utwórz `SKILL.md` |
| UPDATE | Zwarte przepisanie (nigdy append / nigdy „Recent updates”) |
| SKIP | Zostaw nietknięte |
| PRUNE | Zaproponuj usunięcie (bez cichego `rm`) |

**Zapisuje:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Jeśli repozytorium już używa `.claude/skills/`, używane jest to drzewo i odpowiadająca mu ścieżka ledgera. **Jedno drzewo na repozytorium — bez dual-write.**

Szczegóły: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) oraz jego `references/`.

### skill-audit

**Kiedy używać:** audytować / odświeżać / przycinać skills; sprawdzać gnicie; klasyfikować KEEP/REFRESH/MERGE/PRUNE.

| Flaga | Znaczenie |
|-------|-----------|
| `--report-only` | Nigdy nie zapisuje (domyślne dla uruchomień wielu skills) |
| `--fix` | Mechaniczny lint + zaostrzenie description + tylko potwierdzone PRUNE |
| `--changed-since <ref>` | Tylko skills, których źródła zmieniły się od `<ref>` |

**Główne etykiety:**

| Etykieta | Znaczenie | Przepisanie treści |
|----------|-----------|--------------------|
| KEEP | Źródła czyste, wyzwalacz ostry | — |
| REFRESH | Dryf lub nieaktualne twierdzenia | Uruchom `distill-skill <name>` |
| MERGE | Nakładanie na tych samych źródłach | Użytkownik wybiera właściciela |
| PRUNE | Temat zniknął | Potwierdź usunięcie + drop w ledgerze |

**Flagi poboczne** (nigdy nie zastępują głównej etykiety): `prime?`, `untested-gate?`, opcjonalne flagi użycia `never-loaded` / `hot-but-flagged`.

Szczegóły: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Rejestr pochodzenia (provenance ledger)

Plik boczny (nigdy pod `skills/`, żeby nigdy nie ładował się automatycznie):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Pole | Cel |
|------|-----|
| `source_of_truth` | Żywe pliki mapowane przez skill — tani sygnał dryfu |
| `last_verified_git` | Krótki SHA, gdy twierdzenia zostały ostatnio potwierdzone |
| `source_memory_ids` | Pochodzenie z powrotem do pamięci |
| `behavior_tested` | Opcjonalny wynik RED/GREEN dla skills dyscypliny |

Pełny schemat: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Przykład: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Jak wygląda dobra wydestylowana skill

- **Description** = precyzyjny wyzwalacz auto-ładowania (zadania, pliki, czasowniki) — nie zrzut workflow
- **Ciało** = mapa + kroki + pułapki; preferuj linki do żywych plików niż skopiowaną treść
- **Budżet linii** = cel 40–90 linii; ostrzeżenie powyżej 120; podział powyżej ~160
- **Mapa vs dyscyplina** = mapy faktów wymagają weryfikacji na żywo; reguły bramek mogą używać opcjonalnego RED/GREEN

Szablon: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Przykład: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Układ pakietu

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

## Zgodność z hostami

| Przykłady hostów | Typowa ścieżka skills w projekcie |
|------------------|-----------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globalne skills użytkownika | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instaluje do wybranych agentów. Distill **zapisuje** lokalne skills projektu, by można je commitować i dzielić z zespołem.

## Bezpieczeństwo i prywatność

- **Domyślnie niedestrukcyjne** — skill-audit to tylko raport, chyba że `--fix`
- **Nigdy nie edytuje globalnych skills użytkownika** — tylko raportuje nakładanie
- **Nigdy nie usuwa katalogów skills bez potwierdzenia**
- **Bez cichych commitów** — brama przeglądu człowieka na wyjściu distill
- **Pamięć zostaje Twoja** — ten pakiet dostarcza tylko instrukcje; nie dzwoni do domu
- **Behawioralne RED/GREEN** jest opcjonalne, gdy host nie ma subagentów (oznaczone `untested-gate?`)

Nie wkładaj sekretów do wydestylowanych skills. Preferuj wskaźniki do *nazw* zmiennych środowiskowych, nie wartości.

## Często zadawane pytania

**Czy potrzebuję mem0?**  
Nie. Działa dowolna powierzchnia pamięci, w tym wklejone notatki. Bez źródła pamięci distill zatrzymuje się z jasnym komunikatem.

**Czy nadpisze moje istniejące skills?**  
Tylko te, które podczas distill wybierzesz do UPDATE. Audyt nigdy nie przepisuje ciał; REFRESH zawsze wraca przez distill.

**Gdzie powinny mieszkać skills?**  
Dla repozytoriów multi-agent preferuj `.agents/skills/`. Bądź spójny z drzewem, którego zespół już używa.

**Dlaczego nieaktualna skill jest gorsza niż brak skill?**  
Auto-ładowanie wstrzykuje złą mapę do kontekstu agenta przy pasujących zadaniach. skill-audit istnieje, by to łapać.

**Czy mogę używać tylko jednej z dwóch skills?**  
Tak, ale pętla jest słabsza. Distill bez audytu gromadzi gnicie; audyt bez distill nie ma wysokiej jakości treści do utrzymania.

**Czy to jest powiązane z Anthropic / Vercel / OpenAI?**  
Nie. Podąża za otwartym formatem [Agent Skills](https://agentskills.io) i instaluje się przez społecznościowe CLI `npx skills`.

## Rozwój

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Notatki dla współtwórców: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Wytyczne edycji

1. Każdy `skills/*/SKILL.md` trzymaj szczupły; głębię umieszczaj w `references/`.
2. Descriptions to **tylko wyzwalacze** — bez zrzutów workflow w frontmatterze.
3. Pozostań przenośny: bez ID narzędzi hosta, bez absolutnych ścieżek domowych.
4. `name` we frontmatterze musi być równe nazwie katalogu nadrzędnego.
5. Przy zmianach widocznych dla użytkownika podbij `metadata.version` i `CHANGELOG.md`.
6. Demo żyją pod `examples/`, nigdy pod `skills/` (inaczej zostaną zainstalowane).

### Aktualizowanie tłumaczeń

Angielski (`README.md`) jest źródłem prawdy. Tłumaczenia są w `docs/i18n/README.<lang>.md`. Gdy zmieniasz docs widoczne dla użytkownika, najpierw zaktualizuj angielski, potem odśwież tłumaczenia.

## Licencja

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Powiązane

- [Specyfikacja Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — odkrywaj i instaluj skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Ten pakiet na GitHubie](https://github.com/alexio777/learn-on-the-job)
