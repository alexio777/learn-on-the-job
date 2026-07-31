# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Sprachen:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
**Deutsch** ·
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
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[alle Übersetzungen](README.md)

---

Agent-Skills, die **Projektgedächtnis in kuratierte, automatisch ladende Skills** verwandeln — und verhindern, dass diese Skills verrotten.

Die meisten Memory-Systeme **sammeln nur**. Sie merken sich alles: Sackgassen, temporäre Workarounds, veraltete Schlussfolgerungen. Dieses Paket schließt den Kreislauf mit zwei sich ergänzenden Skills:

| Skill | Rolle |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memory → verifiziertes `SKILL.md` + Herkunftsregister |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Drift / Überlappung / Aufblähung → **KEEP · REFRESH · MERGE · PRUNE** |

Funktioniert mit jedem [Agent Skills](https://agentskills.io)–kompatiblen Host: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot und weiteren. Einmal installieren über [`npx skills`](https://github.com/vercel-labs/skills); entdecken auf [skills.sh](https://skills.sh).

## Warum es das gibt

Coding-Agenten werden stärker, wenn sie wiederverwenden können, was sie **in Ihrem Repository** gelernt haben. Sitzungsgedächtnis (mem0, claude-mem, Notizen) eignet sich gut zum Sammeln — rohes Memory ist aber ein schlechter Auslöser fürs automatische Laden:

- Es mischt dauerhafte Fakten mit einmaligem Debugging
- Es veraltet, wenn sich der Code bewegt
- Es lehrt den Agenten nicht, *wann* er das Wissen laden soll

**Agent Skills** lösen Entdeckung und schrittweises Laden. **Learn on the Job** ist die fehlende Brücke: verifizierte Muster zu Skills kristallisieren und sie auditieren, damit veraltete Karten die nächste Aufgabe nicht vergiften.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Für wen

- Teams, die Coding-Agenten **täglich** auf langlebigen Repos einsetzen
- Alle, deren Agent bereits Projektgedächtnis führt, es aber nie in wiederverwendbare Skills verwandelt
- Maintainer, die Skills wollen, die **auf Live-Dateien zeigen**, nicht Wiki-Copy-Paste, das driftet
- Wer Skills in Multi-Agent-Setups ausliefert (`.agents/skills` / `.claude/skills`)

## Funktionen

- **Zwei-Skill-Loop** — lernen (`distill-skill`) und Falsches vergessen (`skill-audit`)
- **Verifikation an Live-Dateien** — jede tragende Behauptung wird gegen den aktuellen Tree geprüft
- **Herkunftsregister** — günstiges Drift-Signal (`source_of_truth` + `last_verified_git`)
- **Backend-agnostisches Memory** — mem0, claude-mem oder einfache Notizen; stoppt sauber, wenn nichts da ist
- **Portabel** — keine host-spezifischen Tool-IDs; funktioniert über Agent-Skills-Clients hinweg
- **Standardmäßig sicher** — Audit ist nur Bericht, außer mit `--fix`; keine stillen Löschungen
- **Harte Platzierungs-Ablehnung** — lieber Code/Config/Tests als einen Skill zu erfinden
- **Progressive Offenlegung** — schlanke `SKILL.md`-Bodies; Details in `references/`

## Installation

### Empfohlen

```bash
npx skills add alexio777/learn-on-the-job
```

### Nur bestimmte Skills

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Globale Installation (alle Projekte)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Bestimmte Agenten ansteuern

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Paketinhalt auflisten (ohne Installation)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Einmalige Nutzung ohne Installation

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Aus lokalem Checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Später aktualisieren

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Voraussetzungen

| Anforderung | Warum |
|-------------|-------|
| **Git-Repository** | Register speichert kurze SHAs; Drift nutzt `git log` |
| **Projektgedächtnis** | Etwas, das distill lesen kann (siehe unten) |
| **Agent-Skills-Host** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Memory-Backends (das erste verfügbare gewinnt)

1. **mem0** (oder ähnliches Projekt-Memory-MCP/API) — auf dieses Repo filtern
2. **claude-mem** / lokaler Beobachtungsspeicher
3. **Dateisystem-Notizen** — `MEMORY.md`, `docs/memory/`, Sitzungstranskripte, auf die Sie zeigen

Wenn nichts projektspezifische Memories liefert, **stoppt** `distill-skill` **sauber** und meldet, wonach gesucht wurde. Es erfindet nie Memories.

## Schnellstart

1. Arbeiten Sie einige Sitzungen im Repo mit eingeschaltetem Memory (oder fügen Sie Sitzungsnotizen ein).
2. Bitten Sie den Agenten, **distill-skill** auszuführen:

   > Destilliere einen Skill dazu, wie wir diese App deployen.

   Oder Batch-Modus (ohne Thema):

   > Führe distill-skill im Batch-Modus für jedes dichte Memory-Cluster aus.

3. Prüfen Sie das vorgeschlagene `.agents/skills/<name>/SKILL.md` und den Register-Eintrag. Committen, wenn es passt.
4. Nach weiterer Arbeit **skill-audit** ausführen:

   > Auditiere unsere Repo-Skills auf Verrottung.

5. Nur mechanisches Lint:

   > skill-audit --fix

6. Für Inhalts-Refresh die ausgegebenen Follow-ups ausführen:

   > distill-skill deploy-wrangler

## So funktioniert der Kreislauf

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

### Harte Regeln (beide Skills)

1. **Memory ist roh; Skills sind kuratiert.** Memory niemals wörtlich abladen.
2. **Gegen Live-Dateien verifizieren.** Ungeprüfte Behauptungen werden zu Absicherungen, nicht zu Assertionen.
3. **Audit erkennt; distill re-verifiziert.** Audit schreibt Skill-Bodies nicht still um.
4. **Harte Platzierungs-Ablehnung.** Lieber Code/Config/Tests als einen Skill zu erfinden.
5. **Menschliche Review-Schwelle.** Destillierte Skills nicht still committen.

## Referenz der Skills

### distill-skill

**Wann nutzen:** Memory zu auto-ladenden Skills kristallisieren; learn-on-the-job-Durchlauf; wiederkehrende Muster in `SKILL.md` verwandeln.

| Modus | Eingabe | Verhalten |
|-------|---------|-----------|
| Einzel | Thema oder Skill-Name | Einen Skill destillieren |
| Batch | Leeres Thema | Jedes dichte Cluster (Cap: erst planen, wenn >5 Skills) |

**Pipeline:** Memory finden → clustern → deduplizieren/labeln (NEW/UPDATE/SKIP/PRUNE) → holen & taggen → live verifizieren → schreiben → Register → keep-iff-improves-Gate → Bericht.

**Labels:**

| Label | Aktion |
|-------|--------|
| NEW | `SKILL.md` anlegen |
| UPDATE | Kompakte Neufassung (nie anhängen / nie „Recent updates“) |
| SKIP | Unverändert lassen |
| PRUNE | Löschung vorschlagen (kein stilles `rm`) |

**Schreibt:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Nutzt das Repo bereits `.claude/skills/`, werden dieser Tree und der passende Register-Pfad verwendet. **Ein Tree pro Repo — kein Dual-Write.**

Details: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) und seine `references/`.

### skill-audit

**Wann nutzen:** Skills auditieren / refreshen / prunen; Verrottung prüfen; KEEP/REFRESH/MERGE/PRUNE klassifizieren.

| Flag | Bedeutung |
|------|-----------|
| `--report-only` | Schreibt nie (Standard bei Multi-Skill-Läufen) |
| `--fix` | Nur mechanisches Lint + Description-Straffung + bestätigte PRUNEs |
| `--changed-since <ref>` | Nur Skills, deren Quellen sich seit `<ref>` geändert haben |

**Primäre Labels:**

| Label | Bedeutung | Inhalts-Rewrite |
|-------|-----------|-----------------|
| KEEP | Quellen sauber, Trigger knackig | — |
| REFRESH | Drift oder veraltete Claims | `distill-skill <name>` ausführen |
| MERGE | Überlappung auf denselben Quellen | Nutzer wählt Owner |
| PRUNE | Gegenstand weg | Löschung bestätigen + Register-Eintrag entfernen |

**Nebenflags** (ersetzen nie das Primärlabel): `prime?`, `untested-gate?`, optionale Nutzungsflags `never-loaded` / `hot-but-flagged`.

Details: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Herkunftsregister

Sidecar (nie unter `skills/`, damit es nie auto-geladen wird):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Feld | Zweck |
|------|-------|
| `source_of_truth` | Live-Dateien, die der Skill mappt — günstiges Drift-Signal |
| `last_verified_git` | Kurzer SHA, als Claims zuletzt bestätigt wurden |
| `source_memory_ids` | Herkunft zurück zum Memory |
| `behavior_tested` | Optionaler RED/GREEN-Ausgang für Disziplin-Skills |

Vollständiges Schema: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Beispiel: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Wie ein guter destillierter Skill aussieht

- **Description** = präziser Auto-Load-Trigger (Aufgaben, Dateien, Verben) — kein Workflow-Dump
- **Body** = Karte + Schritte + Stolperfallen; lieber Links auf Live-Dateien als kopierte Inhalte
- **Zeilenbudget** = Ziel 40–90 Zeilen; Warnung ab 120; splitten ab ~160
- **Karte vs. Disziplin** = Faktenkarten brauchen Live-Verifikation; Gate-Regeln dürfen optionales RED/GREEN nutzen

Vorlage: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Beispiel: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Paketstruktur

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

## Kompatibilität der Hosts

| Host-Beispiele | Typischer Projekt-Skill-Pfad |
|----------------|------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Globale User-Skills | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installiert in die gewählten Agenten. Distill **schreibt** projektlokale Skills, damit sie committet und mit dem Team geteilt werden können.

## Sicherheit und Datenschutz

- **Standardmäßig nicht-destruktiv** — skill-audit ist nur Bericht, außer mit `--fix`
- **Bearbeitet nie globale User-Skills** — meldet nur Überlappung
- **Löscht nie Skill-Verzeichnisse ohne Bestätigung**
- **Keine stillen Commits** — menschliche Review-Schwelle auf Distill-Ausgabe
- **Memory bleibt Ihres** — dieses Paket liefert nur Anweisungen; es telefoniert nicht nach Hause
- **Verhaltens-RED/GREEN** ist optional, wenn der Host keine Subagents hat (Flag `untested-gate?`)

Keine Geheimnisse in destillierte Skills schreiben. Lieber Zeiger auf Env-Var-*Namen*, nicht Werte.

## Häufige Fragen

**Brauche ich mem0?**  
Nein. Jede Memory-Oberfläche funktioniert, inklusive eingefügter Notizen. Ohne Memory-Quelle stoppt distill mit einer klaren Meldung.

**Überschreibt das meine bestehenden Skills?**  
Nur Skills, die Sie bei distill für UPDATE auswählen. Audit schreibt Bodies nie um; REFRESH führt immer zurück zu distill.

**Wo sollen Skills liegen?**  
Bevorzugen Sie `.agents/skills/` für Multi-Agent-Repos. Bleiben Sie konsistent mit dem Tree, den Ihr Team bereits nutzt.

**Warum ist ein veralteter Skill schlimmer als keiner?**  
Auto-Load injiziert eine falsche Karte in den Agentenkontext bei passenden Aufgaben. skill-audit existiert, um das abzufangen.

**Kann ich nur einen der beiden Skills nutzen?**  
Ja, aber der Loop ist schwächer. Distill ohne Audit häuft Verrottung an; Audit ohne Distill hat nichts Hochwertiges zu pflegen.

**Ist das mit Anthropic / Vercel / OpenAI verbunden?**  
Nein. Es folgt dem offenen [Agent Skills](https://agentskills.io)-Format und installiert über das Community-CLI `npx skills`.

## Entwicklung

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Hinweise für Mitwirkende: [AGENTS.md](../../AGENTS.md). Changelog: [CHANGELOG.md](../../CHANGELOG.md).

### Bearbeitungsrichtlinien

1. Jedes `skills/*/SKILL.md` schlank halten; Tiefe in `references/`.
2. Descriptions sind **nur Trigger** — keine Workflow-Dumps im Frontmatter.
3. Portabel bleiben: keine host-spezifischen Tool-IDs, keine absoluten Home-Pfade.
4. `name` im Frontmatter muss dem Namen des Elternverzeichnisses entsprechen.
5. Bei nutzersichtbaren Änderungen `metadata.version` und `CHANGELOG.md` anheben.
6. Demos liegen unter `examples/`, nie unter `skills/` (sonst werden sie installiert).

### Übersetzungen aktualisieren

Englisch (`README.md`) ist die Quelle der Wahrheit. Übersetzungen liegen in `docs/i18n/README.<lang>.md`. Bei Änderungen an nutzerseitiger Doku zuerst Englisch aktualisieren, dann Übersetzungen nachziehen.

## Lizenz

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Verwandtes

- [Agent Skills Spezifikation](https://agentskills.io)
- [skills.sh](https://skills.sh) — Skills entdecken und installieren
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Dieses Paket auf GitHub](https://github.com/alexio777/learn-on-the-job)
