# Labels and side flags

## Primary labels (exactly one)

| Label | Meaning | Who rewrites content |
|-------|---------|----------------------|
| **KEEP** | Sources unchanged since `last_verified_git`, trigger crisp, no harmful overlap | Nobody |
| **REFRESH** | Sources moved or a claim looks stale | `distill-skill <name>` (UPDATE path) |
| **MERGE** | Two skills claim the same source-of-truth | User picks owner; distill rewrites |
| **PRUNE** | Subject removed/renamed; skill maps nothing real | Delete dir + ledger entry (confirm first) |

## Side flags (optional, never a primary label)

### `prime?`

Skill is KEEP-able on drift, but the **body may be priming-dominated**:

- **Map / repo-fact skills** — almost never flag (content *is* the knowledge gap)
- **Technique skills** — flag when a one-line "enumerate edge cases / read the spec
  literally" note would capture most of the benefit

Action: follow-up `distill-skill <name>` prune-to-prime. Audit does not shrink the body.

### `untested-gate?`

Skill is a **discipline/gate** rule ("never X", "always Y first") and ledger lacks
`behavior_tested` with `green: true`.

Map/reference skills never get this flag.

Action: follow-up `distill-skill <name>` to run the behavioral gate when the host can.

### Usage flags (only if a usage log exists)

If a session skill-usage log is available (example path some Claude setups use:
`~/.claude/skill-usage.jsonl` — one JSON object per session with `ts`, `skills[]`),
compute over a window (default 30 days):

| Flag | Meaning | Priority |
|------|---------|----------|
| `never-loaded` | `load_count == 0` despite a live trigger | Suspect dead subject or broken trigger |
| `hot-but-flagged` | High load_count **and** drift REFRESH | **Highest fix priority** — stale map in active use |

**Missing log → skip this section entirely. Never invent load counts.**

## Fix priority

1. `hot-but-flagged` (if usage data exists)
2. Other drift-based **REFRESH**
3. **PRUNE** candidates
4. **MERGE**
5. `prime?` / `untested-gate?` / `never-loaded`

## needs manual revision

When a delegated distill rewrite fails its keep-iff-improves gate, the file stays as-is
and the audit action is **needs manual revision** — not KEEP, not REFRESH-done.
