# Agent notes for this repository

This repo **is** a skills package. When editing:

1. Keep each `skills/*/SKILL.md` lean (target under 120 lines). Put detail in `references/`.
2. Descriptions are **triggers only** — no workflow dumps in frontmatter.
3. Stay portable: no host-specific tool IDs (`mcp__…`), no `$ARGUMENTS`, no absolute home paths.
4. `name` in frontmatter must equal the parent directory name.
5. Bump `metadata.version` and `CHANGELOG.md` on user-visible changes.
6. Do not put example skills under `skills/` (they would be installed). Keep demos in `examples/`.
