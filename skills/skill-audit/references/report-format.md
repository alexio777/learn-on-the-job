# Report format

## Classification table

Always include:

```text
| skill | label | source-of-truth | drift | trigger | overlap | prime? | untested-gate? | lines | action |
```

| Column | Content |
|--------|---------|
| skill | Directory / frontmatter name |
| label | KEEP / REFRESH / MERGE / PRUNE |
| source-of-truth | Paths (from ledger or inferred) |
| drift | Commits since `last_verified_git`, or "no sha" / "missing file" |
| trigger | ok / over-broad / too-narrow / generic |
| overlap | none / names of overlapping skills |
| prime? | yes / — |
| untested-gate? | yes / — (map skills always —) |
| lines | Body line count |
| action | none / `distill-skill <name>` / confirm PRUNE / needs manual revision / lint-fix |

## Usage columns (conditional)

**Only when a usage log was actually read**, append:

```text
| load_count | last_loaded | usage flag |
```

If the log is absent, **omit these columns completely** — do not print a column of dashes.

## Follow-up list

After the table, always list:

1. `distill-skill <name>` commands for REFRESH / prime? / untested-gate?
2. PRUNE candidates (done with `--fix` + confirm, or proposed)
3. MERGE decisions left to the user
4. Skills at **needs manual revision**

## Example (report-only)

```text
| skill | label | source-of-truth | drift | trigger | overlap | prime? | untested-gate? | lines | action |
|-------|-------|-----------------|-------|---------|---------|--------|----------------|-------|--------|
| deploy-wrangler | REFRESH | scripts/deploy.sh | 3 commits | ok | — | — | — | 72 | distill-skill deploy-wrangler |
| ci-matrix | KEEP | .github/workflows/ci.yml | clean | ok | — | — | — | 48 | none |
| old-billing | PRUNE | src/billing/* (gone) | missing | ok | — | — | — | 55 | confirm delete |
```

Follow-ups:

- `distill-skill deploy-wrangler`
- PRUNE proposed: `old-billing` (sources removed)
