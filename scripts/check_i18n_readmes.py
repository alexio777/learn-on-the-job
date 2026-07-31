#!/usr/bin/env python3
"""Gate: i18n README translations must be native prose, not English stubs.

Run from repo root:
  python3 scripts/check_i18n_readmes.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I18N = ROOT / "docs" / "i18n"
EN_README = ROOT / "README.md"

# Forbidden exact English ## headings (stub failure mode)
FORBIDDEN_H2 = re.compile(
    r"^## ("
    r"Why this exists|Who it is for|Features|Install|Prerequisites|Quickstart|"
    r"How the loop works|Skill reference|Provenance ledger|Package layout|"
    r"Host compatibility|Safety and privacy|FAQ|Development|License|Related"
    r")\s*$",
    re.M,
)
FORBIDDEN_H3 = re.compile(r"^### Guidelines\s*$", re.M)

REQUIRED_TOKENS = (
    "npx skills add alexio777/learn-on-the-job",
    "distill-skill",
    "skill-audit",
    "--fix",
    "--report-only",
)

ENGLISH_BODY_PHRASES = (
    "Coding agents get smarter",
    "Most memory systems only **accumulate**",
    "raw memory is a poor auto-load",
    "Anyone whose agent already keeps",
    "When to use: crystallize",
    "Never dump memory verbatim",
    "Will this overwrite my existing skills",
    "Backend-agnostic memory",
)


def linked_langs_from_root() -> list[str]:
    text = EN_README.read_text(encoding="utf-8")
    return sorted(set(re.findall(r"docs/i18n/README\.([a-z]{2})\.md", text)))


def strip_fences(text: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", text)


def main() -> int:
    errors: list[str] = []
    langs = linked_langs_from_root()
    if len(langs) < 20:
        errors.append(f"expected many language links in root README, got {langs}")

    for code in langs:
        path = I18N / f"README.{code}.md"
        if not path.is_file():
            errors.append(f"missing {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        if lines < 250:
            errors.append(f"{path.name}: too short ({lines} lines)")

        for m in FORBIDDEN_H2.finditer(text):
            errors.append(f"{path.name}: forbidden English H2: {m.group(0)!r}")
        if FORBIDDEN_H3.search(text):
            errors.append(f"{path.name}: forbidden English H3 Guidelines")

        for tok in REQUIRED_TOKENS:
            if tok not in text:
                errors.append(f"{path.name}: missing CLI token {tok!r}")

        body = strip_fences(text)
        for ph in ENGLISH_BODY_PHRASES:
            if ph in body:
                errors.append(f"{path.name}: English body phrase {ph!r}")

        # Relative link prefix for skills from docs/i18n/
        if "../../skills/distill-skill/SKILL.md" not in text:
            errors.append(f"{path.name}: missing relative skill link")

    index = I18N / "README.md"
    if not index.is_file():
        errors.append("missing docs/i18n/README.md index")
    else:
        idx = index.read_text(encoding="utf-8")
        for code in langs:
            if f"README.{code}.md" not in idx:
                errors.append(f"index missing README.{code}.md")

    if errors:
        print("FAIL:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK: {len(langs)} linked languages fully checked")
    for code in langs:
        n = len((I18N / f"README.{code}.md").read_text(encoding="utf-8").splitlines())
        print(f"  {code}: {n} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
