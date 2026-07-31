# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Limbi:**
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
**Română** ·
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
[toate traducerile](README.md)

---

Competențe (skills) pentru agenți care transformă **memoria de proiect în competențe curate, încărcate automat** — și împiedică aceste competențe să se degradeze.

Majoritatea sistemelor de memorie doar **acumulează**. Țin minte totul: fundături, hack-uri temporare, concluzii depășite. Acest pachet închide bucla cu două competențe complementare:

| Competență | Rol |
|------------|-----|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Memorie → `SKILL.md` verificat + registru de proveniență |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Derapare / suprapunere / umflare → **KEEP · REFRESH · MERGE · PRUNE** |

Funcționează cu orice gazdă compatibilă [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot și similare. Instalare o singură dată prin [`npx skills`](https://github.com/vercel-labs/skills); descoperire pe [skills.sh](https://skills.sh).

## De ce există

Agenții de codare devin mai inteligenți când pot reutiliza ce au învățat **în depozitul tău**. Memoria de sesiune (mem0, claude-mem, note) e bună pentru acumulare — dar memoria brută este un declanșator slab de încărcare automată:

- amestecă fapte durabile cu depanare unică
- se învechște când codul se mută
- nu învață agentul *când* să încarce cunoștințele

**Agent Skills** rezolvă descoperirea și încărcarea progresivă. **Learn on the Job** este puntea lipsă: cristalizează tipare verificate în competențe, apoi le auditează ca hărțile învechite să nu otrăvească următoarea sarcină.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Pentru cine este

- Echipe care rulează agenți de codare **zilnic** pe depozite de lungă durată
- Oricine al cărui agent deja păstrează memorie de proiect, dar nu o transformă niciodată în competențe reutilizabile
- Mentenanți care vor competențe care **indică fișiere vii**, nu copii de tip wiki care derapează
- Cine livrează competențe în setup-uri multi-agent (`.agents/skills` / `.claude/skills`)

## Caracteristici

- **Buclă cu două competențe** — învață (`distill-skill`) și uită ce e greșit (`skill-audit`)
- **Verificare pe fișiere vii** — fiecare afirmație de greutate e verificată față de arborele curent
- **Registru de proveniență** — semnal ieftin de derapare (`source_of_truth` + `last_verified_git`)
- **Memorie independentă de backend** — mem0, claude-mem sau note simple; se oprește curat dacă nu există sursă
- **Portabil** — fără ID-uri de unelte specifice gazdei; funcționează pe clienți Agent Skills
- **Sigur implicit** — auditul e doar raport, decât dacă treci `--fix`; fără ștergeri silențioase
- **Eșec dur la plasare greșită** — preferă cod/config/teste în loc să fabrice o competență
- **Dezvăluire progresivă** — corpuri `SKILL.md` slabe; detaliul în `references/`

## Instalare

### Recomandat

```bash
npx skills add alexio777/learn-on-the-job
```

### Doar competențe specifice

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Instalare globală (toate proiectele)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Țintire către agenți specifici

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Listarea conținutului pachetului (fără instalare)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Utilizare unică fără instalare

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Dintr-un checkout local

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Actualizare ulterioară

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Cerințe preliminare

| Cerință | De ce |
|---------|-------|
| **Depozit Git** | Registrul stochează SHA scurte; deraparea folosește `git log` |
| **Memorie de proiect** | Ceva de citit pentru distill (vezi mai jos) |
| **Gazdă Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backend-uri de memorie (primul disponibil câștigă)

1. **mem0** (sau MCP/API similar de memorie de proiect) — filtrează pe acest depozit
2. **claude-mem** / magazin local de observații
3. **Note pe sistemul de fișiere** — `MEMORY.md`, `docs/memory/`, transcrieri de sesiune pe care le indici

Dacă nimic nu produce memorii în scopul proiectului, `distill-skill` **se oprește curat** și raportează ce a căutat. Nu inventează niciodată memorii.

## Pornire rapidă

1. Lucrează câteva sesiuni într-un depozit cu memoria pornită (sau lipește note de sesiune).
2. Cere agentului să ruleze **distill-skill**:

   > Distilează o competență despre cum facem deploy la această aplicație.

   Sau mod batch (fără temă):

   > Rulează distill-skill în mod batch pentru fiecare cluster dens de memorie.

3. Revizuiește `.agents/skills/<name>/SKILL.md` propus și intrarea din registru. Fă commit când ești mulțumit.
4. După mai multă muncă, rulează **skill-audit**:

   > Auditează competențele depozitului pentru degradare.

5. Doar pentru lint mecanic:

   > skill-audit --fix

6. Pentru reîmprospătarea conținutului, rulează urmările tipărite:

   > distill-skill deploy-wrangler

## Cum funcționează bucla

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

### Reguli dure (ambele competențe)

1. **Memoria e brută; competențele sunt curate.** Nu goli niciodată memoria textual.
2. **Verifică față de fișierele vii.** Afirmațiile neverificate devin nuanțări, nu aserțiuni.
3. **Auditul detectează; distill re-verifică.** Auditul nu rescrie silențios corpurile competențelor.
4. **Eșec dur la plasare.** Preferă cod/config/teste în loc să fabrice o competență.
5. **Poartă de revizuire umană.** Nu face commit silențios la competențele distilate.

## Referință competențe

### distill-skill

**Când să o folosești:** cristalizează memoria în competențe cu încărcare automată; trecere learn-on-the-job; transformă tipare repetate în `SKILL.md`.

| Mod | Intrare | Comportament |
|-----|---------|--------------|
| Unic | Temă sau nume de competență | Distilează o competență |
| Batch | Temă goală | Fiecare cluster dens (dacă >5 competențe, planifică mai întâi) |

**Conductă:** localizează memoria → clusterează → deduplică/etichetează (NEW/UPDATE/SKIP/PRUNE) → extrage și marchează → verifică live → scrie → registru → poartă keep-iff-improves → raport.

**Etichete:**

| Etichetă | Acțiune |
|----------|---------|
| NEW | Creează `SKILL.md` |
| UPDATE | Rescriere compactă (niciodată append / niciodată „Recent updates”) |
| SKIP | Lasă neatins |
| PRUNE | Propune ștergere (fără `rm` silențios) |

**Scrie:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Dacă depozitul folosește deja `.claude/skills/`, se folosește acel arbore + calea de registru corespunzătoare. **Un arbore pe depozit — fără scriere dublă.**

Detalii: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) și `references/`.

### skill-audit

**Când să o folosești:** auditează / reîmprospătează / taie competențe; verifică degradarea; clasifică KEEP/REFRESH/MERGE/PRUNE.

| Flag | Semnificație |
|------|--------------|
| `--report-only` | Nu scrie niciodată (implicit pentru rulări multi-competență) |
| `--fix` | Doar lint mecanic + strângere de descrieri + PRUNE confirmate |
| `--changed-since <ref>` | Doar competențele ale căror surse s-au schimbat de la `<ref>` |

**Etichete primare:**

| Etichetă | Semnificație | Rescriere conținut |
|----------|--------------|--------------------|
| KEEP | Surse curate, declanșator precis | — |
| REFRESH | Derapare sau afirmații învechite | Rulează `distill-skill <name>` |
| MERGE | Suprapunere pe aceleași surse | Utilizatorul alege proprietarul |
| PRUNE | Subiectul a dispărut | Confirmă ștergerea + elimină din registru |

**Flag-uri secundare** (nu înlocuiesc niciodată eticheta primară): `prime?`, `untested-gate?`, flag-uri opționale de utilizare `never-loaded` / `hot-but-flagged`.

Detalii: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Registru de proveniență (provenance ledger)

Fișier lateral (niciodată sub `skills/`, ca să nu se încarce automat):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Câmp | Scop |
|------|------|
| `source_of_truth` | Fișierele vii pe care le mapează competența — semnal ieftin de derapare |
| `last_verified_git` | SHA scurt când afirmațiile au fost confirmate ultima oară |
| `source_memory_ids` | Proveniență înapoi către memorie |
| `behavior_tested` | Rezultat opțional RED/GREEN pentru competențe de disciplină |

Schema completă: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Exemplu: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Cum arată o competență distilată bună

- **Description** = declanșator precis de încărcare automată (sarcini, fișiere, verbe) — nu un dump de flux de lucru
- **Corp** = hartă + pași + capcane; preferă legături către fișiere vii în loc de conținut copiat
- **Buget de linii** = țintă 40–90; avertizare peste 120; împarte după ~160
- **Hartă vs. disciplină** = hărțile de fapte au nevoie de verificare live; regulile de poartă pot folosi RED/GREEN opțional

Șablon: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Exemplu: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Structura pachetului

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

## Compatibilitate gazde

| Exemple de gazde | Cale tipică de competențe în proiect |
|------------------|--------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Competențe globale de utilizator | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` instalează în agenții pe care îi selectezi. Distill **scrie** competențe locale de proiect ca să le poți commit-a și partaja cu echipa.

## Siguranță și confidențialitate

- **Nedeztructiv implicit** — skill-audit e doar raport, decât dacă folosești `--fix`
- **Nu editează niciodată competențele globale ale utilizatorului** — raportează doar suprapunerea
- **Nu șterge niciodată directoare de competențe fără confirmare**
- **Fără commit-uri silențioase** — poartă de revizuire umană pe ieșirea distill
- **Memoria rămâne a ta** — pachetul livrează doar instrucțiuni; nu sună acasă
- **RED/GREEN comportamental** e opțional când gazda nu are subagenți (marcat `untested-gate?`)

Nu pune secrete în competențele distilate. Preferă pointeri către *numele* variabilelor de mediu, nu valorile.

## Întrebări frecvente

**Am nevoie de mem0?**  
Nu. Orice suprafață de memorie funcționează, inclusiv note pe care le lipești. Fără nicio sursă de memorie, distill se oprește cu un mesaj clar.

**Va suprascrie competențele mele existente?**  
Doar pe cele pe care le selectezi pentru UPDATE în timpul distill. Auditul nu rescrie niciodată corpurile; REFRESH trece mereu înapoi prin distill.

**Unde ar trebui să trăiască competențele?**  
Preferă `.agents/skills/` pentru depozite multi-agent. Rămâi consistent cu arborele pe care echipa ta îl folosește deja.

**De ce e o competență învechită mai rea decât nicio competență?**  
Încărcarea automată injectează o hartă greșită în contextul agentului pe sarcinile potrivite. skill-audit există ca să prindă asta.

**Pot folosi doar una dintre cele două competențe?**  
Da, dar bucla e mai slabă. Distill fără audit acumulează degradare; audit fără distill nu are conținut de calitate de întreținut.

**Este afiliat cu Anthropic / Vercel / OpenAI?**  
Nu. Urmează formatul deschis [Agent Skills](https://agentskills.io) și se instalează prin CLI-ul comunitar `npx skills`.

## Dezvoltare

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Note pentru contribuitori: [AGENTS.md](../../AGENTS.md). Jurnal de modificări: [CHANGELOG.md](../../CHANGELOG.md).

### Ghid de editare

1. Păstrează fiecare `skills/*/SKILL.md` slab; pune adâncimea în `references/`.
2. Descrierile sunt **doar declanșatori** — fără dump-uri de flux de lucru în frontmatter.
3. Rămâi portabil: fără ID-uri de unelte ale gazdei, fără căi home absolute.
4. `name` din frontmatter trebuie să fie egal cu numele directorului părinte.
5. Crește `metadata.version` și actualizează `CHANGELOG.md` la schimbări vizibile utilizatorului.
6. Demo-urile trăiesc sub `examples/`, niciodată sub `skills/` (altfel se instalează).

### Actualizarea traducerilor

Engleza (`README.md`) este sursa de adevăr. Traducerile trăiesc în `docs/i18n/README.<lang>.md`. Când schimbi documentația vizibilă utilizatorului, actualizează mai întâi engleza, apoi reîmprospătează traducerile.

## Licență

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Conexe

- [Specificația Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — descoperă și instalează competențe
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Acest pachet pe GitHub](https://github.com/alexio777/learn-on-the-job)
