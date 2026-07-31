# Skill shape (what distill writes)

## Frontmatter

Required:

```yaml
---
name: kebab-case-name
description: Precise trigger — concrete tasks, files, verbs that should auto-load this skill
---
```

The `description` is the **only** thing many agents see when deciding to load the skill.
Make it earn the load. Prefer "Use when…" triggers over a workflow summary (summaries
tempt agents to skip the body).

## Body structure

1. Short overview (what / why)
2. Numbered procedure or checklist
3. Table of file/command facts (paths, not pasted file dumps)
4. **Gotchas** — each: what bit · why · what to do
5. Tight end checklist

Prefer **pointing at live source-of-truth files** over copying their content. A skill is
a map, not a second copy (copies drift the moment the source moves).

## Line budget

| Lines | Action |
|------:|--------|
| 40–90 | Target |
| >120 | Warn; cut non-load-bearing prose |
| >160 | Split skill or push detail to `references/` / `resources/` |

## Map vs discipline

| Kind | Content | Depth rule |
|------|---------|------------|
| **Map / reference** | Repo facts, contracts, procedures the model cannot know a priori | Specific content **is** the value — write it precisely |
| **Discipline / gate** | "Never X", "always Y first", stop-protocols | Close real rationalizations; optional RED/GREEN gate |

### Benefit-ROI lens (before writing a long body)

- **Knowledge-gap** (non-obvious flag, API contract, boundary rule) → write the specific fact.
- **Soft carelessness** (model knows how but skips a case) → a short vigilance line often
  beats a paragraph of procedure.
- **Structural carelessness** (systematic wrong approach) → category-naming note + specific
  counterexample; still keep it lean.

Do not write a paragraph where a one-line note does the same work.

## UPDATE rewrites

Read the whole existing skill. Classify each line:

- still-verified
- stale → fix
- stale → remove
- now-redundant
- should point at source-of-truth instead of restating

Emit **one clean file**. Never append. Never add "Recent updates" / changelog sections —
that is how skills rot into wikis.

## Placement hard-fail

Before creating NEW:

| Belongs in | Examples |
|------------|----------|
| Code / config / script | Default flags, required env, invariant checks |
| Test | Regression that enforces the rule |
| Repo docs / AGENTS.md | Broad project conventions |
| Skill | Non-obvious multi-step procedure, gotchas, maps of many files |

If the right home is not a skill, say so and drop the candidate.
