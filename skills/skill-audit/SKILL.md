---
name: skill-audit
description: >-
  Use when the user wants to audit, refresh, or prune repo skills; check skill
  rot or drift against source-of-truth files; classify skills KEEP / REFRESH /
  MERGE / PRUNE; or close the learn-on-the-job loop after distill-skill.
license: MIT
metadata:
  author: alexio777
  version: "1.0.0"
  homepage: https://github.com/alexio777/learn-on-the-job
---

# Skill Audit

**Repair** half of the learn-on-the-job loop. `distill-skill` mints skills; this skill
stops them **rotting**. A stale skill is worse than no skill — it auto-loads a wrong map.

**Target:** skill name = one skill; empty = all repo-local skills.

| Flag | Meaning |
|------|---------|
| `--report-only` | Never write (default for multi-skill runs) |
| `--fix` | Safe mechanical fixes only, after the report |
| `--changed-since <ref>` | Only skills whose sources changed since `<ref>` |

## Hard principle

**Audit detects; distill re-verifies.** Cheap and non-destructive by default.

With `--fix`, only: lint, tighten over-broad descriptions, and user-confirmed PRUNEs.
Content refresh → print `distill-skill <name>`, never silent body rewrite.

## Ledger

Sidecar: `.agents/distill-skill-ledger.json` and/or `.claude/distill-skill-ledger.json`.

Schema: [../distill-skill/references/ledger-schema.md](../distill-skill/references/ledger-schema.md).

Missing ledger → infer `source_of_truth` from cited paths; full re-check. Never trust
ledger over a live file.

## Procedure

### 1. Inventory

Glob `.agents/skills/*/SKILL.md` and `.claude/skills/*/SKILL.md`. Load matching ledgers.
User-global skill dirs: read-only, overlap only. Same name in two project trees → overlap flag.

### 2. Lint

Broken frontmatter · `name` ≠ directory · generic description · lines >120 warn / >160 split.
These are `--fix`-safe.

### 3. Drift (core)

Resolve `source_of_truth` (ledger, else body paths):

- Missing/renamed source → **PRUNE** or **REFRESH**
- Changed since `last_verified_git` (`git log <sha>..HEAD -- <files>`) → spot-check → **REFRESH**
- No sha → weak proxy; if unsure, **REFRESH**

Honesty beats a false KEEP.

### 4. Trigger, overlap, side flags

Description is the auto-load trigger: concrete? over-broad? Two skills same sources → **MERGE**.

Optional side flags (never primary labels) — details in
[references/labels.md](references/labels.md):

| Flag | Meaning |
|------|---------|
| `prime?` | Technique body is priming-dominated → distill prune-to-prime |
| `untested-gate?` | Discipline skill lacks `behavior_tested.green` |
| `never-loaded` / `hot-but-flagged` | Only if a usage log exists — **never invent counts** |

### 5. Classify (exactly one)

| Label | Next step |
|-------|-----------|
| **KEEP** | None |
| **REFRESH** | `distill-skill <name>` |
| **MERGE** | User picks owner |
| **PRUNE** | Confirm delete dir + ledger entry |

### 6. Report, then optional `--fix`

Table format: [references/report-format.md](references/report-format.md).

Priority: `hot-but-flagged` (if usage data) → other REFRESH → PRUNE → MERGE → side flags.

`--fix` rules:

- Mechanical lint + tighter descriptions only
- PRUNE needs explicit user confirm; without UI, list candidates instead of deleting
- REFRESH: do not edit — print the distill command
- Never edit globals; never rewrite skill bodies
- After allowed changes, refresh ledger entries

Gate refusal on a delegated rewrite → action **needs manual revision**, not KEEP.

## Deliverable

1. Classification table  
2. `distill-skill <name>` follow-ups  
3. PRUNE done/proposed  
4. MERGE calls  
5. **needs manual revision** list  

Distill learns; audit forgets what is no longer true.
