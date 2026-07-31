# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Lingue:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
[Deutsch](README.de.md) ·
[Français](README.fr.md) ·
[Español](README.es.md) ·
**Italiano** ·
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
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[tutte le traduzioni](README.md)

---

Skill per agenti che trasformano la **memoria di progetto in skill curate a caricamento automatico** — e impediscono a quelle skill di marcire.

La maggior parte dei sistemi di memoria si limita ad **accumulare**. Ricordano tutto: vicoli ciechi, hack temporanei, conclusioni obsolete. Questo pacchetto chiude il ciclo con due skill complementari:

| Skill | Ruolo |
|-------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memoria → `SKILL.md` verificato + ledger di provenienza |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / sovrapposizione / gonfiore → **KEEP · REFRESH · MERGE · PRUNE** |

Funziona con qualsiasi host compatibile [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot e simili. Installazione unica via [`npx skills`](https://github.com/vercel-labs/skills); scoperta su [skills.sh](https://skills.sh).

## Perché esiste

Gli agenti di codice diventano più forti quando riutilizzano ciò che hanno imparato **nel tuo repository**. La memoria di sessione (mem0, claude-mem, note) è ottima per accumulare — ma la memoria grezza è un pessimo trigger di caricamento automatico:

- Mescola fatti duraturi con debugging una tantum
- Invecchia quando il codice si muove
- Non insegna all’agente *quando* caricare la conoscenza

**Agent Skills** risolve scoperta e caricamento progressivo. **Learn on the Job** è il ponte mancante: cristallizzare pattern verificati in skill e auditarli così che mappe stantie non avvelenino il compito successivo.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Per chi

- Team che eseguono agenti di codice **ogni giorno** su repository di lunga vita
- Chi ha già memoria di progetto ma non la trasforma mai in skill riutilizzabili
- Maintainer che vogliono skill che **puntano a file vivi**, non copia-incolla stile wiki che deriva
- Chi distribuisce skill in setup multi-agente (`.agents/skills` / `.claude/skills`)

## Funzionalità

- **Loop a due skill** — imparare (`distill-skill`) e dimenticare ciò che è sbagliato (`skill-audit`)
- **Verifica su file vivi** — ogni affermazione portante è controllata contro l’albero attuale
- **Ledger di provenienza** — segnale di drift economico (`source_of_truth` + `last_verified_git`)
- **Memoria indipendente dal backend** — mem0, claude-mem o note semplici; si ferma in modo pulito se non c’è nulla
- **Portabile** — nessun ID di strumento legato all’host; funziona tra client Agent Skills
- **Sicuro di default** — l’audit è solo report salvo con `--fix`; nessuna cancellazione silenziosa
- **Rifiuto duro di collocazione errata** — preferire codice/config/test piuttosto che inventare una skill
- **Divulgazione progressiva** — corpi `SKILL.md` snelli; dettaglio in `references/`

## Installazione

### Consigliata

```bash
npx skills add alexio777/learn-on-the-job
```

### Solo skill specifiche

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Installazione globale (tutti i progetti)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Mirare ad agenti specifici

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Elencare il contenuto del pacchetto (senza installare)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Uso monouso senza installazione

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Da un checkout locale

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Aggiornare in seguito

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Prerequisiti

| Requisito | Perché |
|-----------|--------|
| **Repository Git** | Il ledger memorizza SHA brevi; il drift usa `git log` |
| **Memoria di progetto** | Qualcosa che distill possa leggere (vedi sotto) |
| **Host Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backend di memoria (vince il primo disponibile)

1. **mem0** (o MCP/API simile di memoria di progetto) — filtrare su questo repository
2. **claude-mem** / store locale di osservazioni
3. **Note sul filesystem** — `MEMORY.md`, `docs/memory/`, trascrizioni di sessione che indichi

Se nulla produce memorie con ambito di progetto, `distill-skill` **si ferma in modo pulito** e riferisce cosa ha cercato. Non inventa mai memorie.

## Avvio rapido

1. Lavora in un repository per alcune sessioni con la memoria attiva (o incolla note di sessione).
2. Chiedi all’agente di eseguire **distill-skill**:

   > Distilla una skill su come effettuiamo il deploy di questa app.

   Oppure modalità batch (senza argomento):

   > Esegui distill-skill in modalità batch per ogni cluster denso di memoria.

3. Rivedi il `.agents/skills/<name>/SKILL.md` proposto e la voce del ledger. Fai commit quando sei soddisfatto.
4. Dopo altro lavoro, esegui **skill-audit**:

   > Audita le skill del repository per marcescenza.

5. Solo lint meccanico:

   > skill-audit --fix

6. Per il refresh del contenuto, esegui i follow-up stampati:

   > distill-skill deploy-wrangler

## Come funziona il ciclo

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

### Regole rigide (entrambe le skill)

1. **La memoria è grezza; le skill sono curate.** Non scaricare mai la memoria alla lettera.
2. **Verifica contro file vivi.** Le affermazioni non verificate diventano cautele, non asserzioni.
3. **L’audit rileva; distill ri-verifica.** L’audit non riscrive silenziosamente i corpi delle skill.
4. **Rifiuto duro di collocazione errata.** Preferire codice/config/test piuttosto che inventare una skill.
5. **Gate di revisione umana.** Non fare commit silenzioso delle skill distillate.

## Riferimento skill

### distill-skill

**Quando usarla:** cristallizzare la memoria in skill a caricamento automatico; passaggio learn-on-the-job; trasformare pattern ripetuti in `SKILL.md`.

| Modalità | Input | Comportamento |
|----------|-------|---------------|
| Singola | Argomento o nome skill | Distilla una skill |
| Batch | Argomento vuoto | Ogni cluster denso (cap: pianifica prima se >5 skill) |

**Pipeline:** localizza memoria → cluster → deduplica/etichetta (NEW/UPDATE/SKIP/PRUNE) → estrai e tagga → verifica live → scrivi → ledger → gate keep-iff-improves → report.

**Etichette:**

| Etichetta | Azione |
|-----------|--------|
| NEW | Crea `SKILL.md` |
| UPDATE | Riscrittura compatta (mai append / mai «Recent updates») |
| SKIP | Lascia intatto |
| PRUNE | Propone cancellazione (nessun `rm` silenzioso) |

**Scrive:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Se il repository usa già `.claude/skills/`, si usano quell’albero e il percorso ledger corrispondente. **Un albero per repository — niente doppia scrittura.**

Dettagli: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) e le sue `references/`.

### skill-audit

**Quando usarla:** auditar / aggiornare / potare skill; controllare marcescenza; classificare KEEP/REFRESH/MERGE/PRUNE.

| Flag | Significato |
|------|-------------|
| `--report-only` | Non scrive mai (default per run multi-skill) |
| `--fix` | Solo lint meccanico + stringimento descrizioni + PRUNE confermati |
| `--changed-since <ref>` | Solo skill le cui fonti sono cambiate da `<ref>` |

**Etichette primarie:**

| Etichetta | Significato | Riscrittura contenuto |
|-----------|-------------|------------------------|
| KEEP | Fonti pulite, trigger nitido | — |
| REFRESH | Drift o claim stantie | Esegui `distill-skill <name>` |
| MERGE | Sovrapposizione sulle stesse fonti | L’utente sceglie il proprietario |
| PRUNE | Soggetto sparito | Conferma cancellazione + drop dal ledger |

**Flag secondari** (non sostituiscono mai l’etichetta primaria): `prime?`, `untested-gate?`, flag di uso opzionali `never-loaded` / `hot-but-flagged`.

Dettagli: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Ledger di provenienza

File sidecar (mai sotto `skills/`, così non si carica automaticamente):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Campo | Scopo |
|-------|-------|
| `source_of_truth` | File vivi che la skill mappa — segnale di drift economico |
| `last_verified_git` | SHA breve quando i claim sono stati confermati l’ultima volta |
| `source_memory_ids` | Provenienza di ritorno alla memoria |
| `behavior_tested` | Esito RED/GREEN opzionale per skill di disciplina |

Schema completo: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Esempio: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Come appare una buona skill distillata

- **Description** = trigger preciso di caricamento automatico (compiti, file, verbi) — non un dump di workflow
- **Corpo** = mappa + passi + insidie; preferire link a file vivi rispetto a contenuto copiato
- **Budget di righe** = obiettivo 40–90 righe; avviso oltre 120; spezzare oltre ~160
- **Mappa vs disciplina** = le mappe di fatti richiedono verifica live; le regole di gate possono usare RED/GREEN opzionale

Modello: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Esempio: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Struttura del pacchetto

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

## Compatibilità host

| Esempi di host | Percorso tipico delle skill di progetto |
|----------------|------------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Skill utente globali | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installa negli agenti che selezioni. Distill **scrive** skill locali al progetto così possono essere committate e condivise con il team.

## Sicurezza e privacy

- **Non distruttivo di default** — skill-audit è solo report salvo con `--fix`
- **Non modifica mai skill utente globali** — segnala solo la sovrapposizione
- **Non cancella mai directory di skill senza conferma**
- **Nessun commit silenzioso** — gate di revisione umana sull’output di distill
- **La memoria resta tua** — questo pacchetto fornisce solo istruzioni; non chiama casa
- **RED/GREEN comportamentale** è opzionale se l’host non ha subagent (flag `untested-gate?`)

Non mettere segreti nelle skill distillate. Preferisci puntatori ai *nomi* delle variabili d’ambiente, non ai valori.

## Domande frequenti

**Mi serve mem0?**  
No. Qualsiasi superficie di memoria funziona, incluse note incollate. Senza fonte di memoria, distill si ferma con un messaggio chiaro.

**Sovrascriverà le mie skill esistenti?**  
Solo le skill che selezioni per UPDATE durante distill. L’audit non riscrive mai i corpi; REFRESH passa sempre di nuovo da distill.

**Dove dovrebbero vivere le skill?**  
Preferisci `.agents/skills/` per repository multi-agente. Resta coerente con l’albero che il team usa già.

**Perché una skill stantia è peggio di nessuna?**  
Il caricamento automatico inietta una mappa sbagliata nel contesto dell’agente sui compiti corrispondenti. skill-audit esiste per intercettarlo.

**Posso usare solo una delle due skill?**  
Sì, ma il loop è più debole. Distill senza audit accumula marcescenza; audit senza distill non ha nulla di alta qualità da mantenere.

**È affiliato ad Anthropic / Vercel / OpenAI?**  
No. Segue il formato aperto [Agent Skills](https://agentskills.io) e si installa tramite il CLI community `npx skills`.

## Sviluppo

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Note per i contributor: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Linee guida di modifica

1. Mantieni snello ogni `skills/*/SKILL.md`; metti la profondità in `references/`.
2. Le description sono **solo trigger** — niente dump di workflow nel frontmatter.
3. Resta portabile: nessun ID di strumento host, nessun percorso home assoluto.
4. `name` nel frontmatter deve coincidere con il nome della directory genitore.
5. Incrementa `metadata.version` e `CHANGELOG.md` su cambiamenti visibili all’utente.
6. Le demo vivono sotto `examples/`, mai sotto `skills/` (altrimenti vengono installate).

### Aggiornare le traduzioni

L’inglese (`README.md`) è la fonte di verità. Le traduzioni vivono in `docs/i18n/README.<lang>.md`. Quando cambi documentazione rivolta all’utente, aggiorna prima l’inglese, poi rinfresca le traduzioni.

## Licenza

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Correlati

- [Specifiche Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — scoprire e installare skill
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Questo pacchetto su GitHub](https://github.com/alexio777/learn-on-the-job)
