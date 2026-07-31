# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Γλώσσες:**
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
**Ελληνικά** ·
[Dansk](README.da.md) ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md) ·
[όλες οι μεταφράσεις](README.md)

---

Δεξιότητες (skills) για πράκτορες που μετατρέπουν τη **μνήμη του έργου** σε επιμελημένες, αυτόματα φορτωμένες δεξιότητες — και εμποδίζουν αυτές τις δεξιότητες να «σαπίσουν».

Τα περισσότερα συστήματα μνήμης μόνο **συσσωρεύουν**. Θυμούνται τα πάντα: αδιέξοδα, προσωρινά «τρυπάκια», ξεπερασμένα συμπεράσματα. Αυτό το πακέτο κλείνει τον βρόχο με δύο συμπληρωματικές δεξιότητες:

| Δεξιότητα | Ρόλος |
|-----------|-------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Μνήμη → επαληθευμένο `SKILL.md` + βιβλίο προέλευσης (provenance ledger) |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Απόκλιση / επικάλυψη / φούσκωμα → **KEEP · REFRESH · MERGE · PRUNE** |

Λειτουργεί με οποιονδήποτε συμβατό οικοδεσπότη [Agent Skills](https://agentskills.io): Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot και συναφή. Εγκατάσταση μία φορά μέσω [`npx skills`](https://github.com/vercel-labs/skills)· ανακάλυψη στο [skills.sh](https://skills.sh).

## Γιατί υπάρχει

Οι πράκτορες κώδικα γίνονται πιο ικανοί όταν μπορούν να επαναχρησιμοποιήσουν ό,τι έμαθαν **στο δικό σας αποθετήριο**. Η μνήμη συνεδρίας (mem0, claude-mem, σημειώσεις) είναι εξαιρετική για συσσώρευση — αλλά η ακατέργαστη μνήμη είναι κακός πυροδότης αυτόματης φόρτωσης:

- αναμειγνύει διαρκή γεγονότα με εφάπαξ αποσφαλμάτωση
- παλιώνει όταν μετακινείται ο κώδικας
- δεν διδάσκει τον πράκτορα *πότε* να φορτώσει τη γνώση

Τα **Agent Skills** λύνουν την ανακάλυψη και τη σταδιακή φόρτωση. Το **Learn on the Job** είναι η γέφυρα που έλειπε: κρυσταλλώνει επαληθευμένα μοτίβα σε δεξιότητες και μετά τις ελέγχει, ώστε ξεπερασμένοι χάρτες να μην δηλητηριάσουν την επόμενη εργασία.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Για ποιον είναι

- Ομάδες που τρέχουν πράκτορες κώδικα **καθημερινά** σε μακρόβια αποθετήρια
- Όποιον ήδη έχει μνήμη έργου, αλλά ποτέ δεν τη μετατρέπει σε επαναχρησιμοποιήσιμες δεξιότητες
- Συντηρητές που θέλουν δεξιότητες που **δείχνουν σε ζωντανά αρχεία**, όχι wiki-αντίγραφα που αποκλίνουν
- Όσους παραδίδουν δεξιότητες σε πολυ-πρακτορικές διατάξεις (`.agents/skills` / `.claude/skills`)

## Χαρακτηριστικά

- **Βρόχος δύο δεξιοτήτων** — μάθηση (`distill-skill`) και «ξέχνα ό,τι είναι λάθος» (`skill-audit`)
- **Επαλήθευση σε ζωντανά αρχεία** — κάθε κρίσιμος ισχυρισμός ελέγχεται ως προς το τρέχον δέντρο
- **Βιβλίο προέλευσης** — φθηνό σήμα απόκλισης (`source_of_truth` + `last_verified_git`)
- **Μνήμη ανεξάρτητη από backend** — mem0, claude-mem ή απλές σημειώσεις· κλείνει με ασφάλεια αν δεν υπάρχει τίποτα
- **Φορητό** — χωρίς αναγνωριστικά εργαλείων δεσμευμένα σε έναν οικοδεσπότη
- **Ασφαλές από προεπιλογή** — ο έλεγχος είναι μόνο αναφορά, εκτός αν περάσετε `--fix`· χωρίς σιωπηρές διαγραφές
- **Σκληρή άρνηση λάθος τοποθέτησης** — προτιμά κώδικα/ρυθμίσεις/δοκιμές αντί να κατασκευάσει δεξιότητα
- **Σταδιακή αποκάλυψη** — λιτά σώματα `SKILL.md`· λεπτομέρειες στο `references/`

## Εγκατάσταση

### Προτεινόμενη

```bash
npx skills add alexio777/learn-on-the-job
```

### Μόνο συγκεκριμένες δεξιότητες

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Καθολική εγκατάσταση (όλα τα έργα)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Στόχευση συγκεκριμένων πρακτόρων

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Λίστα περιεχομένων πακέτου (χωρίς εγκατάσταση)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Εφάπαξ χρήση χωρίς εγκατάσταση

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Από τοπικό checkout

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Αργότερη ενημέρωση

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Προϋποθέσεις

| Απαίτηση | Γιατί |
|----------|-------|
| **Αποθετήριο Git** | Το ledger αποθηκεύει σύντομα SHA· η απόκλιση χρησιμοποιεί `git log` |
| **Μνήμη έργου** | Κάτι για να διαβάσει το distill (βλ. παρακάτω) |
| **Οικοδεσπότης Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backend μνήμης (το πρώτο διαθέσιμο κερδίζει)

1. **mem0** (ή παρόμοιο MCP/API μνήμης έργου) — φιλτράρετε σε αυτό το αποθετήριο
2. **claude-mem** / τοπική αποθήκη παρατηρήσεων
3. **Σημειώσεις στο σύστημα αρχείων** — `MEMORY.md`, `docs/memory/`, απομαγνητοφωνήσεις συνεδριών που υποδεικνύετε

Αν τίποτα δεν αποδώσει μνήμες στο πεδίο του έργου, το `distill-skill` **σταματά καθαρά** και αναφέρει τι έψαξε. Ποτέ δεν επινοεί μνήμες.

## Γρήγορη εκκίνηση

1. Δουλέψτε σε ένα αποθετήριο για μερικές συνεδρίες με ενεργή μνήμη (ή επικολλήστε σημειώσεις συνεδρίας).
2. Ζητήστε από τον πράκτορα να εκτελέσει **distill-skill**:

   > Αποστάλαξε μια δεξιότητα για το πώς κάνουμε deploy αυτή την εφαρμογή.

   Ή μαζική λειτουργία (χωρίς θέμα):

   > Τρέξε distill-skill σε batch mode για κάθε πυκνό cluster μνήμης.

3. Εξετάστε το προτεινόμενο `.agents/skills/<name>/SKILL.md` και την καταχώριση στο ledger. Κάντε commit όταν είστε ικανοποιημένοι.
4. Μετά από περισσότερη δουλειά, τρέξτε **skill-audit**:

   > Έλεγξε τις δεξιότητες του αποθετηρίου για σήψη.

5. Μόνο για μηχανικό lint:

   > skill-audit --fix

6. Για ανανέωση περιεχομένου, εκτελέστε τα follow-up που τυπώνονται:

   > distill-skill deploy-wrangler

## Πώς λειτουργεί ο βρόχος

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

### Σκληροί κανόνες (και οι δύο δεξιότητες)

1. **Η μνήμη είναι ακατέργαστη· οι δεξιότητες είναι επιμελημένες.** Ποτέ μην ρίχνετε τη μνήμη αυτούσια.
2. **Επαληθεύστε ως προς ζωντανά αρχεία.** Μη επαληθευμένοι ισχυρισμοί γίνονται επιφυλάξεις, όχι βεβαιώσεις.
3. **Ο έλεγχος εντοπίζει· το distill επανεπαληθεύει.** Ο έλεγχος δεν ξαναγράφει σιωπηλά τα σώματα των δεξιοτήτων.
4. **Σκληρή άρνηση λάθος τοποθέτησης.** Προτιμήστε κώδικα/ρυθμίσεις/δοκιμές αντί να κατασκευάσετε δεξιότητα.
5. **Πύλη ανθρώπινης αναθεώρησης.** Μην κάνετε silent-commit σε destilled skills.

## Αναφορά δεξιοτήτων

### distill-skill

**Πότε να χρησιμοποιηθεί:** κρυστάλλωση μνήμης σε αυτόματα φορτωμένες δεξιότητες· πέρασμα learn-on-the-job· μετατροπή επαναλαμβανόμενων μοτίβων σε `SKILL.md`.

| Λειτουργία | Είσοδος | Συμπεριφορά |
|------------|---------|-------------|
| Μονή | θέμα ή όνομα δεξιότητας | αποστάζει μία δεξιότητα |
| Μαζική | κενό θέμα | κάθε πυκνό cluster (όριο: σχέδιο πρώτα αν >5 skills) |

**Αγωγός:** εντοπισμός μνήμης → ομαδοποίηση → dedup/ετικέτα (NEW/UPDATE/SKIP/PRUNE) → ανάκτηση & ετικέτες → ζωντανή επαλήθευση → εγγραφή → ledger → πύλη keep-iff-improves → αναφορά.

**Ετικέτες:**

| Ετικέτα | Ενέργεια |
|---------|----------|
| NEW | Δημιουργία `SKILL.md` |
| UPDATE | Συμπαγής επανεγγραφή (ποτέ append / ποτέ «Recent updates») |
| SKIP | Αφήνεται ανέπαφο |
| PRUNE | Πρόταση διαγραφής (χωρίς silent `rm`) |

**Γράφει:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Αν το αποθετήριο χρησιμοποιεί ήδη `.claude/skills/`, χρησιμοποιείται αυτό το δέντρο + η αντίστοιχη διαδρομή ledger. **Ένα δέντρο ανά αποθετήριο — χωρίς dual-write.**

Λεπτομέρειες: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) και τα `references/` του.

### skill-audit

**Πότε να χρησιμοποιηθεί:** έλεγχος / ανανέωση / κλάδεμα δεξιοτήτων· έλεγχος σήψης· ταξινόμηση KEEP/REFRESH/MERGE/PRUNE.

| Σημαία | Σημασία |
|--------|---------|
| `--report-only` | Ποτέ δεν γράφει (προεπιλογή για multi-skill runs) |
| `--fix` | Μηχανικό lint + σφίξιμο description + μόνο επιβεβαιωμένα PRUNE |
| `--changed-since <ref>` | Μόνο δεξιότητες των οποίων οι πηγές άλλαξαν από το `<ref>` |

**Κύριες ετικέτες:**

| Ετικέτα | Σημασία | Επανεγγραφή περιεχομένου |
|---------|---------|---------------------------|
| KEEP | Πηγές καθαρές, πυροδότης σαφής | — |
| REFRESH | Απόκλιση ή ξεπερασμένοι ισχυρισμοί | Τρέξτε `distill-skill <name>` |
| MERGE | Επικάλυψη στις ίδιες πηγές | Ο χρήστης επιλέγει κάτοχο |
| PRUNE | Το αντικείμενο εξαφανίστηκε | Επιβεβαίωση διαγραφής + αφαίρεση από ledger |

**Πλευρικές σημαίες** (ποτέ δεν αντικαθιστούν την κύρια ετικέτα): `prime?`, `untested-gate?`, προαιρετικές σημαίες χρήσης `never-loaded` / `hot-but-flagged`.

Λεπτομέρειες: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Βιβλίο προέλευσης (provenance ledger)

Παράπλευρο αρχείο (ποτέ κάτω από `skills/`, ώστε να μην φορτώνεται αυτόματα):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Πεδίο | Σκοπός |
|-------|--------|
| `source_of_truth` | Ζωντανά αρχεία που χαρτογραφεί η δεξιότητα — φθηνό σήμα απόκλισης |
| `last_verified_git` | Σύντομο SHA όταν επιβεβαιώθηκαν τελευταία οι ισχυρισμοί |
| `source_memory_ids` | Προέλευση πίσω στη μνήμη |
| `behavior_tested` | Προαιρετικό αποτέλεσμα RED/GREEN για δεξιότητες πειθαρχίας |

Πλήρες σχήμα: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Παράδειγμα: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## Πώς μοιάζει μια καλή destilled δεξιότητα

- **Description** = ακριβής πυροδότης αυτόματης φόρτωσης (εργασίες, αρχεία, ρήματα) — όχι απόρριψη ροής εργασίας
- **Σώμα** = χάρτης + βήματα + παγίδες· προτιμήστε συνδέσμους σε ζωντανά αρχεία αντί για αντιγραμμένο περιεχόμενο
- **Προϋπολογισμός γραμμών** = στόχος 40–90 γραμμές· προειδοποίηση μετά τις 120· διαχωρισμός μετά τις ~160
- **Χάρτης vs πειθαρχία** = χάρτες γεγονότων χρειάζονται ζωντανή επαλήθευση· κανόνες πύλης μπορούν να χρησιμοποιούν προαιρετικό RED/GREEN

Πρότυπο: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Δείγμα: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Διάταξη πακέτου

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

## Συμβατότητα οικοδεσπότη

| Παραδείγματα οικοδεσπότη | Τυπική διαδρομή δεξιοτήτων έργου |
|--------------------------|----------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Καθολικές δεξιότητες χρήστη | `~/.agents/skills/`, `~/.claude/skills/`, … |

Το `npx skills add` εγκαθιστά στους πράκτορες που επιλέγετε. Το Distill **γράφει** τοπικές δεξιότητες έργου ώστε να μπορούν να γίνουν commit και να μοιραστούν με την ομάδα.

## Ασφάλεια και ιδιωτικότητα

- **Μη καταστροφικό από προεπιλογή** — το skill-audit είναι μόνο αναφορά, εκτός αν `--fix`
- **Ποτέ δεν επεξεργάζεται καθολικές δεξιότητες χρήστη** — αναφέρει μόνο επικάλυψη
- **Ποτέ δεν διαγράφει καταλόγους δεξιοτήτων χωρίς επιβεβαίωση**
- **Χωρίς silent commits** — πύλη ανθρώπινης αναθεώρησης στην έξοδο του distill
- **Η μνήμη παραμένει δική σας** — το πακέτο παραδίδει μόνο οδηγίες· δεν «τηλεφωνεί σπίτι»
- **Το συμπεριφορικό RED/GREEN** είναι προαιρετικό όταν ο οικοδεσπότης δεν έχει υπο-πράκτορες (σημαία `untested-gate?`)

Μην βάζετε μυστικά σε destilled skills. Προτιμήστε δείκτες σε *ονόματα* μεταβλητών περιβάλλοντος, όχι τιμές.

## Συχνές ερωτήσεις

**Χρειάζομαι mem0;**  
Όχι. Οποιαδήποτε επιφάνεια μνήμης δουλεύει, συμπεριλαμβανομένων σημειώσεων που επικολλάτε. Χωρίς πηγή μνήμης, το distill σταματά με σαφές μήνυμα.

**Θα αντικαταστήσει τις υπάρχουσες δεξιότητές μου;**  
Μόνο δεξιότητες που επιλέγετε για UPDATE κατά το distill. Ο έλεγχος ποτέ δεν ξαναγράφει σώματα· το REFRESH πάντα επιστρέφει στο distill.

**Πού πρέπει να ζουν οι δεξιότητες;**  
Προτιμήστε `.agents/skills/` για πολυ-πρακτορικά αποθετήρια. Μείνετε συνεπείς με το δέντρο που ήδη χρησιμοποιεί η ομάδα σας.

**Γιατί μια ξεπερασμένη δεξιότητα είναι χειρότερη από καμία;**  
Η αυτόματη φόρτωση εγχέει λάθος χάρτη στο πλαίσιο του πράκτορα σε ταιριαστές εργασίες. Το skill-audit υπάρχει για να το πιάνει αυτό.

**Μπορώ να χρησιμοποιήσω μόνο μία από τις δύο δεξιότητες;**  
Ναι, αλλά ο βρόχος είναι πιο αδύναμος. Distill χωρίς audit συσσωρεύει σήψη· audit χωρίς distill δεν έχει υψηλής ποιότητας υλικό να συντηρήσει.

**Σχετίζεται αυτό με Anthropic / Vercel / OpenAI;**  
Όχι. Ακολουθεί την ανοιχτή μορφή [Agent Skills](https://agentskills.io) και εγκαθίσταται μέσω του κοινοτικού CLI `npx skills`.

## Ανάπτυξη

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Σημειώσεις συντελεστών: [AGENTS.md](../../AGENTS.md). Αλλαγές: [CHANGELOG.md](../../CHANGELOG.md).

### Οδηγίες επεξεργασίας

1. Κρατήστε κάθε `skills/*/SKILL.md` λιτό· βάθος στο `references/`.
2. Τα description είναι **μόνο πυροδότες** — χωρίς dumps ροής εργασίας στο frontmatter.
3. Μείνετε φορητοί: χωρίς αναγνωριστικά εργαλείων οικοδεσπότη, χωρίς απόλυτες διαδρομές home.
4. Το `name` στο frontmatter πρέπει να ισούται με το όνομα του γονικού καταλόγου.
5. Αυξήστε `metadata.version` και ενημερώστε το `CHANGELOG.md` σε αλλαγές ορατές στον χρήστη.
6. Τα demos ζουν στο `examples/`, ποτέ στο `skills/` (αλλιώς εγκαθίστανται).

### Ενημέρωση μεταφράσεων

Η αγγλική (`README.md`) είναι η πηγή αλήθειας. Οι μεταφράσεις ζουν στο `docs/i18n/README.<lang>.md`. Όταν αλλάζετε τεκμηρίωση προς χρήστες, ενημερώστε πρώτα τα αγγλικά, μετά ανανεώστε τις μεταφράσεις.

## Άδεια

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Σχετικά

- [Προδιαγραφή Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — ανακάλυψη και εγκατάσταση skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Αυτό το πακέτο στο GitHub](https://github.com/alexio777/learn-on-the-job)
