# Behavioral gate (keep-iff-improves)

A skill revision is kept only on **measured** improvement (or confirmed live accuracy),
never on the model's opinion that it "reads better."

## Classify the skill first

| Kind | Gate |
|------|------|
| **Map / reference** | Live-file drift-check on the whole rewritten file |
| **Discipline / gate** | Pressure scenario + RED/GREEN when the host can run an isolated agent pass |

## Map / reference (always)

After writing, re-confirm:

1. Every load-bearing claim against **current** files (not the memory snapshot)
2. Every path in `source_of_truth` still exists and matches what the skill says

Skip RED/GREEN — a fact map has no rule to pressure-test.

## Discipline / gate — NEW skill

Order matters: a clean baseline exists only **before** the file is written.

1. Write **one** pressure scenario: realistic task + genuine temptation to break the rule
   (deadline, "obvious" shortcut, edge the rule forecloses).
2. **RED** — run the scenario on a fresh subagent / second session **without** the skill.
   Record the violation + verbatim rationalizations.
3. Write the skill so **gotchas** close those rationalizations (recommended: rationalization
   table, excuse → reality).
4. **GREEN** — same scenario, skill present → confirm compliance.
5. One **REFACTOR** round on leftover loopholes, then one more GREEN.
6. Still failing → report "doesn't work as a gate yet"; do not soften the scenario to force a pass.

If the host has **no** subagent / second-pass capability: write the skill from verified
facts + anticipated rationalizations, mark `behavior_tested` absent, and note
`untested-gate?` for later skill-audit. Do not fake GREEN.

## Discipline / gate — UPDATE to existing skill

Baseline is the **current version** (a no-skill baseline is impossible if the skill
auto-loads).

1. **Baseline** — re-run the skill's pressure scenario (ledger `behavior_tested.scenario`
   if present) with the **current unrevised** skill. Record protected GREEN cases and the
   remaining rationalization gap (that gap is this revision's "RED").
2. Draft to close that gap without breaking protected GREEN wording.
3. Write the revision.
4. **GREEN re-run** — gap closed **and** no regression on previous GREEN cases.
5. One REFACTOR + one more GREEN (bounded).
6. Still failing → **do not write**; keep last-good; report **needs manual revision**.

## Ledger

Overwrite `behavior_tested` in place:

```json
{
  "scenario": "...",
  "red": "...",
  "green": true,
  "sha": "<short HEAD>"
}
```

## Rationalization table (recommended form)

```markdown
| Excuse | Reality |
|--------|---------|
| "Too simple to bother" | Simple code breaks; the check is 30 seconds |
| "I'll fix it later" | Later never runs under the same pressure |
```
