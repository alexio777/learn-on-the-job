# Learn on the Job（일하며 배우기）

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
[中文](README.zh.md) ·
[日本語](README.ja.md) ·
**한국어** ·
[العربية](README.ar.md) ·
[Русский](README.ru.md) ·
[Deutsch](README.de.md) ·
[Français](README.fr.md) ·
[Español](README.es.md) ·
[Italiano](README.it.md) ·
[Português](README.pt.md) ·
[Nederlands](README.nl.md) ·
[Polski](README.pl.md) ·
[Čeština](README.cs.md) ·
[Slovenčina](README.sk.md) ·
[Slovenščina](README.sl.md) ·
[Magyar](README.hu.md) ·
[Română](README.ro.md) ·
[Български](README.bg.md) ·
[Hrvatski](README.hr.md) ·
[Ελληνικά](README.el.md) ·
[Dansk](README.da.md) ·
[Svenska](README.sv.md) ·
[Suomi](README.fi.md) ·
[Eesti](README.et.md) ·
[Latviešu](README.lv.md) ·
[Lietuvių](README.lt.md) ·
[Gaeilge](README.ga.md) ·
[Malti](README.mt.md)

---

**프로젝트 메모리**를 자동 로드되는 큐레이션 스킬로 바꾸고 부패를 막습니다.

대부분 메모리는 **축적만** 합니다. 이 패키지는 두 스킬로 루프를 닫습니다:

| 스킬 | 역할 |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | 메모리 → 검증된 `SKILL.md` + 출처 원장 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | 드리프트 / 중복 / 비대화 → **KEEP · REFRESH · MERGE · PRUNE** |

모든 [Agent Skills](https://agentskills.io) 호스트. [`npx skills`](https://github.com/vercel-labs/skills) 설치, [skills.sh](https://skills.sh) 검색.

## 왜 필요한가

코딩 에이전트는 **이 저장소**에서 배운 것을 재사용할 때 더 강합니다. 날 메모리는 자동 로드 트리거로 부적합합니다. **Learn on the Job**은 검증된 패턴을 스킬로 굳히고 감사합니다.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 대상

- 장기 저장소에서 매일 에이전트를 쓰는 팀
- 메모리는 있으나 재사용 스킬이 없는 경우
- 라이브 파일을 가리키는 스킬이 필요한 유지보수자
- 멀티 에이전트 배치

## 기능

- 이중 스킬 루프
- 라이브 파일 검증
- 출처 원장
- 백엔드 비의존 메모리
- 이식성·안전 기본값

## 설치

### 권장

```bash
npx skills add alexio777/learn-on-the-job
```

### 특정 스킬만

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### 전역

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 특정 에이전트

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### 목록만

```bash
npx skills add alexio777/learn-on-the-job --list
```

### 설치 없이 사용

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### 로컬 clone

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### 업데이트

```bash
npx skills update distill-skill skill-audit
```

## 사전 요구사항

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**메모리:** 1) mem0 2) claude-mem 3) 메모. 없으면 clean stop.

## 빠른 시작

1. 메모리를 켠 채 몇 세션 작업.
2. **distill-skill**: 「배포 방법을 스킬로 증류해」.
3. `.agents/skills/<name>/SKILL.md` 검토 후 커밋.
4. **skill-audit**: 「저장소 스킬 부패를 감사해」.
5. `skill-audit --fix` · 6. `distill-skill <name>`

## 루프 동작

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

### 하드 규칙

1. 메모리는 날것, 스킬은 큐레이션.
2. 라이브 파일로 검증.
3. audit는 탐지, distill이 재검증.
4. 코드/설정/테스트 우선.
5. 조용한 커밋 금지.

## 스킬 참조

### distill-skill

**언제: 메모리를 자동 로드 스킬로.**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**언제: 부패 감사 KEEP/REFRESH/MERGE/PRUNE.**

| Flag | Meaning |
|------|---------|
| `--report-only` | never write (default multi) |
| `--fix` | mechanical lint + confirmed PRUNEs only |
| `--changed-since <ref>` | only skills whose sources changed since `<ref>` |

| Label | Meaning | Next |
|-------|---------|------|
| KEEP | sources clean | — |
| REFRESH | drift / stale | `distill-skill <name>` |
| MERGE | overlap | user picks owner |
| PRUNE | subject gone | confirm delete + ledger |

[SKILL.md](../../skills/skill-audit/SKILL.md).

## 출처 원장

`skills/` 밖 sidecar:

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

Fields: `source_of_truth`, `last_verified_git`, `source_memory_ids`, optional `behavior_tested`.

[schema](../../skills/distill-skill/references/ledger-schema.md) · [example](../../examples/sample-ledger.json)

## 좋은 증류 스킬

- description = 정확한 트리거
- 본문 = 지도 + 단계 + 함정
- 40–90줄 목표

[template](../../skills/distill-skill/assets/skill-template.md)

## 패키지 구조

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## 호스트 호환

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## 안전과 개인정보

- 기본 비파괴
- 전역 스킬 편집 안 함
- 삭제는 확인 후
- 조용한 커밋 없음
- 시크릿을 스킬에 넣지 말 것

## FAQ

**mem0 required?** 아니요.

**Overwrite skills?** 선택한 UPDATE만.

**Where to put skills?** 가능하면 `.agents/skills/`.

**Why is stale worse?** 잘못된 지도가 자동 주입됨.

**Only one skill?** 가능하지만 루프가 약해짐.

**Official affiliation?** 없음.

## 개발

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md 간결 2. description=트리거 3. 이식성 4. name=디렉터리 5. version/CHANGELOG 6. examples/

English (`README.md`) is the source of truth for translations.

## 라이선스

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 관련

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
