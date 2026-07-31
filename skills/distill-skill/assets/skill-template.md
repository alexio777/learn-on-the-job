---
name: example-topic
description: >-
  Use when changing deploy scripts, running production deploys, or verifying
  what URL/branch a deploy targets in this repository.
---

# Example Topic

One or two sentences: what this skill maps and why the agent should load it.

## Procedure

1. First load-bearing step
2. Second step
3. Verification step

## File / command facts

| Path or command | Fact |
|-----------------|------|
| `scripts/deploy.sh` | Requires `--branch=main` for production |
| `package.json` → `deploy` | Calls the script above |

## Gotchas

| What bit | Why | What to do |
|----------|-----|------------|
| Preview-only deploys | Old memory; script now pins main | Read `scripts/deploy.sh` before advising |

## Checklist

- [ ] Live files confirm every claim above
- [ ] Description still matches the tasks that should load this skill
