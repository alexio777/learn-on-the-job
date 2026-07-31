# Provenance ledger schema

Path (pick the tree you write skills into):

```
<repo>/.agents/distill-skill-ledger.json
# or
<repo>/.claude/distill-skill-ledger.json
```

**Not** under `skills/` — sidecars must never auto-load as skills.

## Shape

```json
{
  "<skill-name>": {
    "source_of_truth": ["path/to/file.py", "docs/api.yaml"],
    "last_verified_git": "18e62c4",
    "source_memory_ids": ["uuid-or-obs-id"],
    "behavior_tested": {
      "scenario": "one-line pressure scenario",
      "red": "violation + rationalization gist",
      "green": true,
      "sha": "18e62c4"
    }
  }
}
```

| Field | Required | Purpose |
|-------|----------|---------|
| `source_of_truth` | yes | Live files the skill maps — cheap drift signal for skill-audit |
| `last_verified_git` | yes | Short HEAD sha when claims were last confirmed (`git rev-parse --short HEAD`) |
| `source_memory_ids` | recommended | Provenance back to memory (UUIDs, obs ids, note anchors) |
| `behavior_tested` | optional | Only for discipline/gate skills that ran the behavioral gate |

Aliases accepted by audit if you already have them: `source_observation_ids` for
`source_memory_ids`.

## Rules

- Minimal — do not grow into a second copy of skill bodies
- On PRUNE: delete the skill's ledger entry
- On UPDATE: overwrite fields in place
- Best-effort: missing ledger is OK; audit falls back to cited paths
- Never trust ledger over a live file

## Example

See [../../../examples/sample-ledger.json](../../../examples/sample-ledger.json).
