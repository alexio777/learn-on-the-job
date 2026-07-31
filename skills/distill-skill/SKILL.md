---
name: distill-skill
description: >-
  Use when the user wants to crystallize project memory into auto-loading repo
  skills, run a learn-on-the-job distill pass, turn repeated session patterns
  into SKILL.md files, or pair with skill-audit to keep those skills from rotting.
license: MIT
metadata:
  author: alexio777
  version: "1.0.0"
  homepage: https://github.com/alexio777/learn-on-the-job
---

# Distill Skill

Turn **project memory** into curated, auto-loading **repo skills**. Durable patterns
and non-obvious gotchas become a `SKILL.md` the agent loads on matching future tasks.

**Topic** = skill name or free text from the user. Empty topic = **batch** (every dense
cluster). Named topic = **single** skill.

## Hard principle

Memory is raw. Skills are curated.

- Never dump memory verbatim.
- Keep: repeated procedures, stable file/command facts, multi-hit gotchas, lasting decisions.
- Drop: fixed one-offs, dead ends, timestamps, PR numbers, superseded claims.
- **Verify every load-bearing claim against live files.** Unverified → hedge, not assertion.

## Procedure

### 1. Memory surface (fail closed)

Detect first available backend and scope to **this repo**. Details:
[references/memory-backends.md](references/memory-backends.md).

Order: mem0 (or similar) → claude-mem / local store → notes/transcripts the user provides.

No hits → stop; say what you looked for. Never invent memories.

### 2. Cluster → candidates

Search deploy, build, core domain, recurring bugs. Good target = multiple memories across
sessions about a **repeatable procedure with non-obvious traps**.

Each candidate: kebab-case name, one-line scope, rough count.

### 2a. Dedup and label

Inventory project skills (`.agents/skills/*/SKILL.md`, `.claude/skills/*/SKILL.md`).
User-global skill dirs are **read-only**.

| Label | Meaning |
|-------|---------|
| **NEW** | Create |
| **UPDATE** | Compact rewrite (never append) |
| **SKIP** | Nothing new |
| **PRUNE** | Subject gone → propose delete |

**Placement hard-fail before NEW:** prefer code/config/tests/docs. Only skill what cannot
live there cleanly. See [references/skill-shape.md](references/skill-shape.md).

### 2b. Selection

Present labelled candidates. Batch defaults to all non-SKIP; single maps the named topic.
No interactive UI → take defaults and say so. Only selected continue.

### 3. Pull, anti-stale, tag

Pull cluster memories. Also search `stale|superseded|deprecated|renamed|removed`.

Tag: durable · gotcha · superseded (newer wins) · transient (drop) · needs-verification.

Filter **meta-observations** ("distilled skill X", PR chatter) — not domain evidence.

### 4. Verify live

Read files, run relevant commands, check configs. Correct drift. Hedge the rest.

### 5. Write

One project tree, consistently. Prefer `.agents/skills/<name>/SKILL.md` (cross-agent).
Use `.claude/skills/` only if that is already the repo convention. **No dual-write.**

| Label | Action |
|-------|--------|
| NEW | Fresh file from [assets/skill-template.md](assets/skill-template.md) |
| UPDATE | Full compact rewrite — no "Recent updates" sections |
| PRUNE | Propose delete at review gate; no silent `rm` |
| SKIP | Leave untouched |

Shape and line budget: [references/skill-shape.md](references/skill-shape.md).

### 5b. Ledger

Sidecar next to the skill tree (never under `skills/`):

`.agents/distill-skill-ledger.json` or `.claude/distill-skill-ledger.json`

Schema: [references/ledger-schema.md](references/ledger-schema.md).

Set `source_of_truth`, `last_verified_git` (`git rev-parse --short HEAD`),
`source_memory_ids`. Drop entries for PRUNEd skills. Keep minimal.

### 5c. Keep-iff-improves gate

Map skills → whole-file live drift-check. Discipline skills → optional RED/GREEN when
the host can run a fresh subagent pass.

Protocol: [references/behavioral-gate.md](references/behavioral-gate.md).

Gate fails → do **not** write; keep last-good; report **needs manual revision**.

### 6. Quality gate, report, no silent commit

Per touched skill: frontmatter valid · `name` == dir · trigger crisp · claims verified ·
line budget · ledger updated · gate passed (or needs-manual-revision).

Deliver path + label, facts kept (memory → live-file), noise dropped, hedges, gate outcome.
Batch: summary `skill · label · #kept · #dropped`. If >5 skills or a huge diff → plan first;
write one skill at a time.

Commit only if the user asked.

## Pair with skill-audit

Distill learns. **skill-audit** forgets what is no longer true (KEEP / REFRESH / MERGE / PRUNE).
