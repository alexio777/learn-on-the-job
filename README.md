# Learn on the Job

[![skills.sh](https://skills.sh/b/alexio777/learn-on-the-job)](https://skills.sh/alexio777/learn-on-the-job)

Agent skills that turn **project memory into curated, auto-loading skills** — and keep
those skills from rotting.

Most memory systems only **accumulate**. These two skills close the loop:

| Skill | Role |
|-------|------|
| **distill-skill** | Memory → verified `SKILL.md` + provenance ledger |
| **skill-audit** | Drift / overlap / bloat → KEEP · REFRESH · MERGE · PRUNE |

Works with any Agent Skills–compatible host (Claude Code, Codex, Cursor, Kimi Code,
Grok Build, OpenCode, and peers).

## Install

```bash
npx skills add alexio777/learn-on-the-job
```

Specific skills only:

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

Global install (all your projects):

```bash
npx skills add alexio777/learn-on-the-job -g
```

List what the package exposes (no install):

```bash
npx skills add alexio777/learn-on-the-job --list
```

One-shot use without installing:

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
```

## Prerequisites

- A **git repository** (ledger uses short SHAs; drift checks use `git log`)
- Some form of **project memory**:
  - [mem0](https://mem0.ai) MCP / tools, or
  - claude-mem / local observation store, or
  - notes / transcripts you point the agent at
- An agent that loads [Agent Skills](https://agentskills.io)

Without a memory source, `distill-skill` stops cleanly and tells you what it looked for.
It never invents memories.

## Quickstart

1. Work in a repo for a few sessions with memory on (or paste session notes).
2. Ask the agent to run **distill-skill** on a topic (or batch with no topic):

   > Distill a skill for how we deploy this app.

3. Review the proposed `SKILL.md` + ledger entry. Commit when happy.
4. Later, run **skill-audit**:

   > Audit our repo skills for rot.

5. Apply only safe fixes with `--fix`; send REFRESH items back through distill-skill.

## How the loop works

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

### Hard rules (both skills)

1. **Memory is raw; skills are curated.** Never dump memory verbatim.
2. **Verify against live files.** Unverified claims become hedges, not assertions.
3. **Audit detects; distill re-verifies.** Audit does not silently rewrite skill bodies.
4. **Placement hard-fail.** Prefer code/config/tests over manufacturing a skill.
5. **Human review gate.** Do not silent-commit distilled skills.

## What gets written

Default project skill tree (cross-agent friendly):

```text
.agents/skills/<name>/SKILL.md
.agents/distill-skill-ledger.json
```

If the repo already standardizes on `.claude/skills/`, distill uses that tree and a
matching ledger path. One tree per repo — no dual-write.

Ledger schema and skill shape live under each skill's `references/` directory.

## Package layout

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
```

## Safety

- Non-destructive by default (`skill-audit` is report-only unless `--fix`)
- Never edits user-global skills
- Never deletes a skill directory without confirmation
- Behavioral RED/GREEN for discipline skills is optional when the host lacks subagents
  (marked `untested-gate?` for a later pass)

## Development

```bash
# From a checkout of this repo:
npx skills add ./ --list
npx skills add ./ --skill distill-skill -g -y   # local smoke install
```

Validate frontmatter names match directories and descriptions are non-empty before release.

## License

[MIT](./LICENSE) © alexio777

## Related

- [Agent Skills specification](https://agentskills.io)
- [skills.sh](https://skills.sh) — discover and install skills
- [npx skills CLI](https://github.com/vercel-labs/skills)
