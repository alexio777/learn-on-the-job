# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**언어:**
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
[Malti](README.mt.md) ·
[모든 번역](README.md)

---

**프로젝트 메모리를 큐레이션된 자동 로드 스킬로** 바꾸고, 그 스킬이 썩지 않게 하는 에이전트 스킬입니다.

대부분의 메모리 시스템은 **쌓기만** 합니다. 막다른 길, 임시 해킹, 낡은 결론까지 전부 기억합니다. 이 패키지는 서로 보완하는 두 스킬로 루프를 닫습니다.

| 스킬 | 역할 |
|------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | 메모리 → 검증된 `SKILL.md` + 출처 원장 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | 드리프트 / 중복 / 비대화 → **KEEP · REFRESH · MERGE · PRUNE** |

[Agent Skills](https://agentskills.io) 호환 호스트에서 동작합니다: Claude Code, Codex, Cursor, Kimi Code, Grok Build, OpenCode, Copilot 등. [`npx skills`](https://github.com/vercel-labs/skills)로 한 번 설치; [skills.sh](https://skills.sh)에서 발견하세요.

## 왜 존재하는가

코딩 에이전트는 **당신의 저장소에서** 배운 것을 재사용할 수 있을 때 더 강해집니다. 세션 메모리(mem0, claude-mem, 메모)는 축적에 좋지만, 날것의 메모리는 자동 로드 트리거로는 부적합합니다.

- 지속 사실과 일회성 디버깅이 섞입니다
- 코드가 바뀌면 낡아집니다
- 에이전트에게 지식을 *언제* 로드할지 가르치지 않습니다

**Agent Skills**는 발견과 점진적 로드를 해결합니다. **Learn on the Job**은 빠진 다리입니다. 검증된 패턴을 스킬로 결정화하고 감사하여, 낡은 지도가 다음 작업을 오염하지 않게 합니다.

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 대상

- 장기 저장소에서 코딩 에이전트를 **매일** 돌리는 팀
- 에이전트가 이미 프로젝트 메모리를 두지만 재사용 스킬로 바꾸지 않는 사람
- 위키식 복붙이 아니라 **살아있는 파일을 가리키는** 스킬을 원하는 유지관리자
- 다중 에이전트 구성(`.agents/skills` / `.claude/skills`)에 스킬을 배포하는 사람

## 기능

- **두 스킬 루프** — 배우기(`distill-skill`)와 잘못된 것 잊기(`skill-audit`)
- **실파일 검증** — 핵심 주장은 모두 현재 트리와 대조됩니다
- **출처 원장** — 저렴한 드리프트 신호(`source_of_truth` + `last_verified_git`)
- **백엔드 비종속 메모리** — mem0, claude-mem 또는 일반 메모; 없으면 깨끗이 중단
- **이식 가능** — 호스트 전용 도구 ID 없음; Agent Skills 클라이언트 전반에서 동작
- **기본 안전** — 감사는 `--fix`를 주지 않으면 보고만; 조용한 삭제 없음
- **배치 하드 실패** — 스킬을 만들기보다 코드/설정/테스트 우선
- **점진적 공개** — 얇은 `SKILL.md` 본문; 세부 사항은 `references/`

## 설치

### 권장

```bash
npx skills add alexio777/learn-on-the-job
```

### 특정 스킬만

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### 전역 설치(모든 프로젝트)

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 특정 에이전트 지정

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### 패키지 내용 목록(설치 없음)

```bash
npx skills add alexio777/learn-on-the-job --list
```

### 설치 없이 한 번 사용

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### 로컬 체크아웃에서

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### 나중에 업데이트

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## 사전 요구 사항

| 요구 사항 | 이유 |
|-----------|------|
| **Git 저장소** | 원장이 짧은 SHA를 저장; 드리프트는 `git log` 사용 |
| **프로젝트 메모리** | distill이 읽을 대상(아래 참조) |
| **Agent Skills 호스트** | Claude Code, Codex, Cursor, Kimi, Grok, OpenCode, … |

### 메모리 백엔드(사용 가능한 첫 번째가 승리)

1. **mem0**(또는 유사 프로젝트 메모리 MCP/API) — 이 저장소로 필터
2. **claude-mem** / 로컬 관찰 저장소
3. **파일시스템 메모** — `MEMORY.md`, `docs/memory/`, 가리키는 세션 기록

프로젝트 범위 메모리가 없으면 `distill-skill`은 **깨끗이 중단**하고 무엇을 찾았는지 보고합니다. 메모리를 지어내지 않습니다.

## 빠른 시작

1. 메모리를 켠 채 저장소에서 몇 세션 작업합니다(또는 세션 메모를 붙여 넣습니다).
2. 에이전트에게 **distill-skill** 실행을 요청합니다:

   > 이 앱을 배포하는 방법에 대한 스킬을 증류해 줘.

   또는 배치 모드(주제 없음):

   > 밀집 메모리 클러스터마다 배치 모드로 distill-skill을 실행해 줘.

3. 제안된 `.agents/skills/<name>/SKILL.md`와 원장 항목을 검토합니다. 만족하면 커밋합니다.
4. 더 작업한 뒤 **skill-audit**을 실행합니다:

   > 저장소 스킬의 부패를 감사해 줘.

5. 기계적 lint만:

   > skill-audit --fix

6. 내용 갱신은 출력된 후속 명령을 실행합니다:

   > distill-skill deploy-wrangler

## 루프 동작 방식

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

### 하드 규칙(두 스킬 모두)

1. **메모리는 날것; 스킬은 큐레이션됨.** 메모리를 그대로 덤프하지 마세요.
2. **살아있는 파일에 대해 검증하세요.** 미검증 주장은 단정이 아니라 유보가 됩니다.
3. **감사는 감지; distill이 재검증.** 감사는 스킬 본문을 조용히 다시 쓰지 않습니다.
4. **배치 하드 실패.** 스킬을 만들기보다 코드/설정/테스트 우선.
5. **사람 리뷰 게이트.** 증류된 스킬을 조용히 커밋하지 마세요.

## 스킬 참조

### distill-skill

**사용 시점:** 메모리를 자동 로드 스킬로 결정화; learn-on-the-job 패스; 반복 패턴을 `SKILL.md`로.

| 모드 | 입력 | 동작 |
|------|------|------|
| 단일 | 주제 또는 스킬 이름 | 스킬 하나 증류 |
| 배치 | 빈 주제 | 밀집 클러스터마다(상한: 5개 초과 시 먼저 계획) |

**파이프라인:** 메모리 찾기 → 클러스터 → 중복 제거/라벨(NEW/UPDATE/SKIP/PRUNE) → 가져오기·태그 → 라이브 검증 → 쓰기 → 원장 → keep-iff-improves 게이트 → 보고.

**라벨:**

| 라벨 | 동작 |
|------|------|
| NEW | `SKILL.md` 생성 |
| UPDATE | 압축 재작성(추가 금지 / 「Recent updates」 금지) |
| SKIP | 그대로 둠 |
| PRUNE | 삭제 제안(조용한 `rm` 없음) |

**기록 대상:**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

저장소가 이미 `.claude/skills/`를 쓰면 그 트리와 대응 원장 경로를 사용합니다. **저장소당 한 트리 — 이중 쓰기 없음.**

세부 사항: [skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) 및 `references/`.

### skill-audit

**사용 시점:** 스킬 감사/갱신/정리; 부패 점검; KEEP/REFRESH/MERGE/PRUNE 분류.

| 플래그 | 의미 |
|--------|------|
| `--report-only` | 절대 쓰지 않음(다중 스킬 실행 기본값) |
| `--fix` | 기계적 lint + description 다듬기 + 확인된 PRUNE만 |
| `--changed-since <ref>` | 소스가 `<ref>` 이후 바뀐 스킬만 |

**주 라벨:**

| 라벨 | 의미 | 내용 재작성 |
|------|------|-------------|
| KEEP | 소스 깨끗, 트리거 선명 | — |
| REFRESH | 드리프트 또는 낡은 주장 | `distill-skill <name>` 실행 |
| MERGE | 같은 소스 중복 | 사용자가 소유자 선택 |
| PRUNE | 대상 소멸 | 삭제 확인 + 원장 제거 |

**부 플래그**(주 라벨을 대체하지 않음): `prime?`, `untested-gate?`, 선택적 사용 플래그 `never-loaded` / `hot-but-flagged`.

세부 사항: [skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md).

## 출처 원장

사이드카(`skills/` 아래에 두지 않음 — 자동 로드되지 않도록):

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| 필드 | 목적 |
|------|------|
| `source_of_truth` | 스킬이 매핑하는 실파일 — 저렴한 드리프트 신호 |
| `last_verified_git` | 주장이 마지막으로 확인된 짧은 SHA |
| `source_memory_ids` | 메모리로 돌아가는 출처 |
| `behavior_tested` | 규율 스킬용 선택적 RED/GREEN 결과 |

전체 스키마: [skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md).  
예제: [examples/sample-ledger.json](../../examples/sample-ledger.json).

## 좋은 증류 스킬의 모습

- **Description** = 정확한 자동 로드 트리거(작업, 파일, 동사) — 워크플로 덤프 아님
- **본문** = 지도 + 단계 + 함정; 복사 내용보다 실파일 링크 우선
- **줄 수 예산** = 목표 40–90줄; 120 초과 경고; ~160 초과 시 분할
- **지도 vs 규율** = 사실 지도는 라이브 검증 필요; 게이트 규칙은 선택적 RED/GREEN 사용 가능

템플릿: [skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md).  
샘플: [examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md).

## 패키지 구조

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
docs/i18n/
  README.<lang>.md          # translations of this document
```

## 호스트 호환성

| 호스트 예 | 일반 프로젝트 스킬 경로 |
|-----------|-------------------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| 전역 사용자 스킬 | `~/.agents/skills/`, `~/.claude/skills/`, … |

`npx skills add`는 선택한 에이전트에 설치합니다. Distill은 커밋해 팀과 공유할 수 있도록 **프로젝트 로컬** 스킬을 씁니다.

## 안전과 개인정보

- **기본 비파괴** — skill-audit은 `--fix` 없이는 보고만
- **사용자 전역 스킬은 편집하지 않음** — 중복만 보고
- **확인 없이 스킬 디렉터리를 삭제하지 않음**
- **조용한 커밋 없음** — distill 출력에 사람 리뷰 게이트
- **메모리는 당신의 것** — 이 패키지는 지침만 제공; 외부로 연락하지 않음
- **행동 RED/GREEN**은 호스트에 서브에이전트가 없으면 선택(`untested-gate?` 플래그)

증류 스킬에 비밀을 넣지 마세요. 값이 아니라 환경 변수 *이름*에 대한 포인터를 우선하세요.

## 자주 묻는 질문

**mem0이 필요한가요?**  
아니요. 붙여 넣은 메모를 포함한 어떤 메모리 면도 됩니다. 메모리 원천이 없으면 distill은 명확한 메시지로 중단합니다.

**기존 스킬을 덮어쓰나요?**  
distill 중 UPDATE로 고른 스킬만입니다. 감사는 본문을 다시 쓰지 않으며; REFRESH는 항상 distill로 돌아갑니다.

**스킬은 어디에 두어야 하나요?**  
다중 에이전트 저장소에서는 `.agents/skills/`를 선호하세요. 팀이 이미 쓰는 트리와 일관되게 유지하세요.

**왜 낡은 스킬이 없는 것보다 나쁜가요?**  
자동 로드는 일치 작업에서 잘못된 지도를 에이전트 컨텍스트에 주입합니다. skill-audit은 이를 잡기 위해 존재합니다.

**두 스킬 중 하나만 쓸 수 있나요?**  
예, 다만 루프가 약해집니다. 감사 없는 distill은 부패를 쌓고; distill 없는 감사는 유지할 고품질 내용이 없습니다.

**Anthropic / Vercel / OpenAI와 제휴인가요?**  
아니요. 개방형 [Agent Skills](https://agentskills.io) 형식을 따르며 커뮤니티 `npx skills` CLI로 설치합니다.

## 개발

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

기여자 메모: [AGENTS.md](../../AGENTS.md). 변경 이력: [CHANGELOG.md](../../CHANGELOG.md).

### 편집 지침

1. 각 `skills/*/SKILL.md`를 얇게 유지; 깊이는 `references/`에.
2. description은 **트리거만** — frontmatter에 워크플로 덤프 금지.
3. 이식성 유지: 호스트 전용 도구 ID, 절대 홈 경로 없음.
4. frontmatter의 `name`은 부모 디렉터리 이름과 같아야 함.
5. 사용자에게 보이는 변경 시 `metadata.version`과 `CHANGELOG.md`를 올리세요.
6. 데모는 `examples/` 아래, `skills/`에는 두지 마세요(두면 설치됩니다).

### 번역 갱신

영어(`README.md`)가 진실의 원천입니다. 번역은 `docs/i18n/README.<lang>.md`에 있습니다. 사용자 문서를 바꿀 때 먼저 영어를 갱신한 뒤 번역을 새로고침하세요.

## 라이선스

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 관련

- [Agent Skills 사양](https://agentskills.io)
- [skills.sh](https://skills.sh) — 스킬 발견 및 설치
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [이 패키지(GitHub)](https://github.com/alexio777/learn-on-the-job)
