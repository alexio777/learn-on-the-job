# Memory backends

`distill-skill` is backend-agnostic. Pick the first surface that exists in the session
and has project-scoped hits.

## 1. mem0 (or similar project-memory MCP)

Typical tools: search / list / get-by-id.

- Scope to **this repo**. If the store is user-global, filter on metadata such as
  `metadata.repo = <repo-basename>` (exact key names vary by install).
- Prefer search across deploy, build, core domain, recurring failures.
- Pull full text for selected memory IDs before tagging.

mem0 example filter shape (adapt to your tool schema):

```json
{
  "AND": [
    { "user_id": "mem0-mcp" },
    { "metadata": { "repo": "my-app" } }
  ]
}
```

`repo` is often nested under `metadata`, not a top-level filter key.

## 2. claude-mem / local observation DB

If MCP search tools exist, prefer them.

Otherwise a local SQLite store is common at `~/.claude-mem/claude-mem.db` (path may
differ). Useful operations conceptually:

- Search observations for this project
- Pull by observation IDs for a cluster

Use the host's SQL/CLI tools only when safe and available. Do not require a specific
schema version in the skill body — probe what exists.

## 3. Filesystem / session notes

When no memory product is installed:

- `MEMORY.md`, `docs/memory/`, `.cursor/memory/`, agent transcripts the user points at
- User-pasted session summaries

Treat these as the raw corpus. The same distill rules apply: verify live, drop noise.

## Fail closed

If nothing yields project-scoped memories:

1. Say which backends you looked for
2. Stop
3. Suggest enabling mem0/claude-mem or pasting notes

Never synthesize "memories" from model prior alone and call it distill.

## Meta-noise to ignore as domain evidence

Regardless of backend, drop as skill content:

- "Ran distill-skill / skill-audit"
- PR numbers and merge chatter as the only signal
- Skill-feedback process notes (useful for audit usage, not for skill body)

## Provenance IDs in the ledger

Record whatever stable IDs the backend gives:

- mem0 UUIDs → `source_memory_ids`
- claude-mem observation ids → same field (or `source_observation_ids` alias)
- filesystem notes → path + section anchor strings
