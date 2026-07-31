# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Langues :**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
[한국어](README.ko.md) ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
[Deutsch](README.de.md) ·
**Français** ·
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
[toutes les traductions](README.md)

---

Des compétences d’agent qui transforment la **mémoire de projet en compétences curées, chargées automatiquement** — et empêchent ces compétences de pourrir.

La plupart des systèmes de mémoire ne font qu’**accumuler**. Ils se souviennent de tout : impasses, bricolages temporaires, conclusions obsolètes. Ce paquet referme la boucle avec deux compétences complémentaires :

| Compétence | Rôle |
|------------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | Mémoire → `SKILL.md` vérifié + registre de provenance |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | Dérive / chevauchement / gonflement → **KEEP · REFRESH · MERGE · PRUNE** |

Fonctionne avec tout hôte compatible [Agent Skills](https://agentskills.io) : Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot et assimilés. Installation unique via [`npx skills`](https://github.com/vercel-labs/skills) ; découverte sur [skills.sh](https://skills.sh).

## Pourquoi ça existe

Les agents de code sont plus forts lorsqu’ils réutilisent ce qu’ils ont appris **dans votre dépôt**. La mémoire de session (mem0, claude-mem, notes) est excellente pour accumuler — mais la mémoire brute est un mauvais déclencheur de chargement automatique :

- Elle mélange faits durables et débogage ponctuel
- Elle devient obsolète quand le code bouge
- Elle n’apprend pas à l’agent *quand* charger la connaissance

**Agent Skills** résout la découverte et le chargement progressif. **Learn on the Job** est le pont manquant : cristalliser des motifs vérifiés en compétences, puis les auditer pour que des cartes périmées n’empoisonnent pas la tâche suivante.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## Pour qui

- Les équipes qui font tourner des agents de code **chaque jour** sur des dépôts de longue durée
- Quiconque dont l’agent garde déjà une mémoire de projet sans jamais en faire des compétences réutilisables
- Les mainteneurs qui veulent des compétences qui **pointent vers des fichiers vivants**, pas du copier-coller de type wiki qui dérive
- Ceux qui livrent des compétences dans des setups multi-agents (`.agents/skills` / `.claude/skills`)

## Fonctionnalités

- **Boucle à deux compétences** — apprendre (`distill-skill`) et oublier ce qui est faux (`skill-audit`)
- **Vérification sur fichiers vivants** — chaque affirmation structurante est contrôlée contre l’arbre actuel
- **Registre de provenance** — signal de dérive peu coûteux (`source_of_truth` + `last_verified_git`)
- **Mémoire indépendante du backend** — mem0, claude-mem ou notes simples ; s’arrête proprement s’il n’y a rien
- **Portable** — pas d’identifiants d’outils liés à un hôte ; fonctionne sur les clients Agent Skills
- **Sûr par défaut** — l’audit est en lecture seule sauf avec `--fix` ; pas de suppressions silencieuses
- **Refus ferme de mauvais placement** — préférer code/config/tests plutôt que fabriquer une compétence
- **Divulgation progressive** — corps `SKILL.md` légers ; détails dans `references/`

## Installation

### Recommandé

```bash
npx skills add alexio777/learn-on-the-job
```

### Compétences spécifiques uniquement

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### Installation globale (tous les projets)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### Cibler des agents précis

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### Lister le contenu du paquet (sans installer)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### Usage ponctuel sans installation

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### Depuis un clone local

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### Mettre à jour plus tard

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## Prérequis

| Exigence | Pourquoi |
|----------|----------|
| **Dépôt Git** | Le registre stocke des SHA courts ; la dérive utilise `git log` |
| **Mémoire de projet** | Quelque chose que distill puisse lire (voir ci-dessous) |
| **Hôte Agent Skills** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### Backends de mémoire (le premier disponible gagne)

1. **mem0** (ou MCP/API de mémoire de projet similaire) — filtrer sur ce dépôt
2. **claude-mem** / magasin local d’observations
3. **Notes sur le système de fichiers** — `MEMORY.md`, `docs/memory/`, transcriptions de session que vous indiquez

Si rien ne fournit de mémoires au périmètre du projet, `distill-skill` **s’arrête proprement** et indique ce qu’il a cherché. Il n’invente jamais de mémoires.

## Démarrage rapide

1. Travaillez quelques sessions dans un dépôt avec la mémoire activée (ou collez des notes de session).
2. Demandez à l’agent d’exécuter **distill-skill** :

   > Distille une compétence sur la façon dont nous déployons cette application.

   Ou mode lot (sans sujet) :

   > Lance distill-skill en mode lot pour chaque cluster de mémoire dense.

3. Relisez le `.agents/skills/<name>/SKILL.md` proposé et l’entrée du registre. Committez quand c’est bon.
4. Après davantage de travail, lancez **skill-audit** :

   > Audite les compétences du dépôt pour détecter la pourriture.

5. Pour le lint mécanique uniquement :

   > skill-audit --fix

6. Pour rafraîchir le contenu, exécutez les suivis affichés :

   > distill-skill deploy-wrangler

## Comment fonctionne la boucle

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

### Règles dures (les deux compétences)

1. **La mémoire est brute ; les compétences sont curées.** Ne jamais déverser la mémoire telle quelle.
2. **Vérifier contre les fichiers vivants.** Les affirmations non vérifiées deviennent des précautions, pas des assertions.
3. **L’audit détecte ; distill re-vérifie.** L’audit ne réécrit pas silencieusement les corps des compétences.
4. **Refus ferme de mauvais placement.** Préférer code/config/tests plutôt que fabriquer une compétence.
5. **Porte de relecture humaine.** Ne pas committer silencieusement les compétences distillées.

## Référence des compétences

### distill-skill

**Quand l’utiliser :** cristalliser la mémoire en compétences auto-chargées ; passe learn-on-the-job ; transformer des motifs répétés en `SKILL.md`.

| Mode | Entrée | Comportement |
|------|--------|--------------|
| Unique | Sujet ou nom de compétence | Distiller une compétence |
| Lot | Sujet vide | Chaque cluster dense (plafond : planifier d’abord si >5 compétences) |

**Pipeline :** localiser la mémoire → regrouper → dédupliquer/étiqueter (NEW/UPDATE/SKIP/PRUNE) → extraire et marquer → vérifier en direct → écrire → registre → porte keep-iff-improves → rapport.

**Étiquettes :**

| Étiquette | Action |
|-----------|--------|
| NEW | Créer `SKILL.md` |
| UPDATE | Réécriture compacte (jamais d’append / jamais « Recent updates ») |
| SKIP | Laisser intact |
| PRUNE | Proposer la suppression (pas de `rm` silencieux) |

**Écrit :**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

Si le dépôt utilise déjà `.claude/skills/`, cet arbre et le chemin de registre correspondant sont utilisés. **Un arbre par dépôt — pas d’écriture double.**

Détails : [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) et ses `references/`.

### skill-audit

**Quand l’utiliser :** auditer / rafraîchir / élaguer des compétences ; vérifier la pourriture ; classer KEEP/REFRESH/MERGE/PRUNE.

| Indicateur | Signification |
|------------|---------------|
| `--report-only` | N’écrit jamais (défaut pour les runs multi-compétences) |
| `--fix` | Lint mécanique + resserrement des descriptions + PRUNE confirmés uniquement |
| `--changed-since <ref>` | Uniquement les compétences dont les sources ont changé depuis `<ref>` |

**Étiquettes primaires :**

| Étiquette | Signification | Réécriture du contenu |
|-----------|---------------|------------------------|
| KEEP | Sources propres, déclencheur net | — |
| REFRESH | Dérive ou affirmations obsolètes | Lancer `distill-skill <name>` |
| MERGE | Chevauchement sur les mêmes sources | L’utilisateur choisit le propriétaire |
| PRUNE | Sujet disparu | Confirmer la suppression + retrait du registre |

**Indicateurs secondaires** (ne remplacent jamais l’étiquette primaire) : `prime?`, `untested-gate?`, indicateurs d’usage optionnels `never-loaded` / `hot-but-flagged`.

Détails : [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## Registre de provenance

Fichier satellite (jamais sous `skills/`, pour ne jamais se charger automatiquement) :

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| Champ | Rôle |
|-------|------|
| `source_of_truth` | Fichiers vivants que la compétence cartographie — signal de dérive peu coûteux |
| `last_verified_git` | SHA court au moment de la dernière confirmation des affirmations |
| `source_memory_ids` | Provenance vers la mémoire |
| `behavior_tested` | Résultat RED/GREEN optionnel pour les compétences de discipline |

Schéma complet : [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
Exemple : [examples/sample-ledger.json](../../examples/sample-ledger.json).

## À quoi ressemble une bonne compétence distillée

- **Description** = déclencheur précis de chargement automatique (tâches, fichiers, verbes) — pas un dump de workflow
- **Corps** = carte + étapes + pièges ; préférer des liens vers des fichiers vivants au contenu copié
- **Budget de lignes** = viser 40–90 lignes ; avertir au-delà de 120 ; scinder au-delà de ~160
- **Carte vs discipline** = les cartes de faits nécessitent une vérification vivante ; les règles de porte peuvent utiliser un RED/GREEN optionnel

Modèle : [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
Exemple : [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## Structure du paquet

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

## Compatibilité des hôtes

| Exemples d’hôtes | Chemin typique des compétences projet |
|------------------|----------------------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Compétences utilisateur globales | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add` installe dans les agents que vous sélectionnez. Distill **écrit** des compétences locales au projet pour qu’elles puissent être commitées et partagées avec l’équipe.

## Sécurité et vie privée

- **Non destructif par défaut** — skill-audit est en lecture seule sauf avec `--fix`
- **N’édite jamais les compétences utilisateur globales** — signale seulement le chevauchement
- **Ne supprime jamais des répertoires de compétences sans confirmation**
- **Pas de commits silencieux** — porte de relecture humaine sur la sortie de distill
- **La mémoire reste la vôtre** — ce paquet ne fournit que des instructions ; il n’appelle pas de serveur distant
- **RED/GREEN comportemental** est optionnel si l’hôte n’a pas de sous-agents (indicateur `untested-gate?`)

N’insérez pas de secrets dans les compétences distillées. Préférez des pointeurs vers les *noms* de variables d’environnement, pas les valeurs.

## Questions fréquentes

**Ai-je besoin de mem0 ?**  
Non. Toute surface de mémoire fonctionne, y compris des notes collées. Sans source de mémoire, distill s’arrête avec un message clair.

**Cela va-t-il écraser mes compétences existantes ?**  
Uniquement les compétences que vous sélectionnez pour UPDATE pendant distill. L’audit ne réécrit jamais les corps ; REFRESH renvoie toujours vers distill.

**Où doivent vivre les compétences ?**  
Préférez `.agents/skills/` pour les dépôts multi-agents. Restez cohérent avec l’arbre que votre équipe utilise déjà.

**Pourquoi une compétence périmée est-elle pire qu’aucune ?**  
Le chargement automatique injecte une mauvaise carte dans le contexte de l’agent sur les tâches correspondantes. skill-audit existe pour intercepter cela.

**Puis-je n’utiliser qu’une des deux compétences ?**  
Oui, mais la boucle est plus faible. Distill sans audit accumule la pourriture ; audit sans distill n’a rien de haute qualité à entretenir.

**Est-ce affilié à Anthropic / Vercel / OpenAI ?**  
Non. Cela suit le format ouvert [Agent Skills](https://agentskills.io) et s’installe via le CLI communautaire `npx skills`.

## Développement

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

Notes contributeurs : [AGENTS.md](../../AGENTS.md). Journal des changements : [CHANGELOG.md](../../CHANGELOG.md).

### Lignes directrices d’édition

1. Garder chaque `skills/*/SKILL.md` léger ; mettre la profondeur dans `references/`.
2. Les descriptions sont **uniquement des déclencheurs** — pas de dump de workflow dans le frontmatter.
3. Rester portable : pas d’identifiants d’outils d’hôte, pas de chemins home absolus.
4. `name` dans le frontmatter doit égaler le nom du répertoire parent.
5. Incrémenter `metadata.version` et `CHANGELOG.md` pour les changements visibles par l’utilisateur.
6. Les démos vivent sous `examples/`, jamais sous `skills/` (sinon elles s’installent).

### Mettre à jour les traductions

L’anglais (`README.md`) est la source de vérité. Les traductions vivent dans `docs/i18n/README.<lang>.md`. Lors d’un changement de documentation utilisateur, mettez d’abord l’anglais à jour, puis rafraîchissez les traductions.

## Licence

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## Liens

- [Spécification Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh) — découvrir et installer des compétences
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [Ce paquet sur GitHub](https://github.com/alexio777/learn-on-the-job)
