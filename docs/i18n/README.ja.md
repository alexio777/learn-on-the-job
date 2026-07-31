# Learn on the Job（仕事から学ぶ）

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**Languages:**
[English](../../README.md) ·
[中文](README.zh.md) ·
**日本語** ·
[한국어](README.ko.md) ·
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

**プロジェクトメモリ**をキュレーションされた自動ロード用スキルに変え、腐敗を防ぎます。

多くのメモリは**蓄積するだけ**です。このパッケージは2つのスキルでループを閉じます。

| スキル | 役割 |
|-------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | メモリ → 検証済み `SKILL.md` + 由来台帳 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | ドリフト / 重複 / 肥大 → **KEEP · REFRESH · MERGE · PRUNE** |

任意の [Agent Skills](https://agentskills.io) ホスト対応。[`npx skills`](https://github.com/vercel-labs/skills) でインストール。[skills.sh](https://skills.sh) で発見。

## なぜ必要か

コーディングエージェントは**このリポジトリ**で学んだことを再利用できると強くなります。生のメモリは自動ロードのトリガーに向きません。**Agent Skills** は発見を、**Learn on the Job** はメモリからスキルへの橋渡しを担います。

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 対象

- 長期リポジトリで毎日エージェントを使うチーム
- メモリはあるが再利用スキルがない人
- ライブファイルを指すスキルが欲しいメンテナ
- マルチエージェント配置

## 機能

- 二スキルループ（distill / audit）
- ライブファイル検証
- 由来台帳
- バックエンド非依存メモリ
- 移植性・安全デフォルト・progressive disclosure

## インストール

### 推奨

```bash
npx skills add alexio777/learn-on-the-job
```

### 特定スキルのみ

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### グローバル

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 特定エージェント

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### 一覧のみ

```bash
npx skills add alexio777/learn-on-the-job --list
```

### インストールなしで使用

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### ローカル clone

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### 更新

```bash
npx skills update distill-skill skill-audit
```

## 前提条件

| Requirement | Why |
|-------------|-----|
| **Git repo** | short SHAs; `git log` |
| **Project memory** | distill input |
| **Agent Skills host** | Claude Code, Codex, Cursor, … |

**メモリ:** 1) mem0 2) claude-mem 3) メモ。無ければ `distill-skill` は潔く停止。

## クイックスタート

1. メモリありで数セッション作業（またはメモを貼る）。
2. **distill-skill**: 「デプロイ方法をスキルに蒸留して」。
3. `.agents/skills/<name>/SKILL.md` と台帳をレビューして commit。
4. **skill-audit**: 「リポジトリスキルの腐敗を監査して」。
5. `skill-audit --fix` · 6. `distill-skill <name>`

## ループの仕組み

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

### 厳守ルール

1. メモリは生、スキルはキュレーション。
2. ライブファイルで検証。
3. audit は検知、distill が再検証。
4. まずコード/設定/テスト。
5. 静かな commit 禁止。

## スキル参照

### distill-skill

**いつ: メモリを自動ロードスキルへ結晶化。**

| Mode | Input | Behavior |
|------|-------|----------|
| Single | topic / name | one skill |
| Batch | empty topic | every dense cluster (>5 → plan first) |

**Pipeline:** memory → cluster → dedup → verify → write → ledger → gate → report.

Writes `.agents/skills/` (or `.claude/skills/`). **One tree per repo.**

[SKILL.md](../../skills/distill-skill/SKILL.md).

### skill-audit

**いつ: 腐敗監査; KEEP/REFRESH/MERGE/PRUNE。**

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

## 由来台帳

`skills/` 配下ではない sidecar:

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

## 良い蒸留スキル

- description = 精密なトリガー
- 本文 = 地図 + 手順 + 落とし穴
- 目安 40–90 行

[template](../../skills/distill-skill/assets/skill-template.md)

## パッケージ構成

```text
skills/
  distill-skill/   SKILL.md + assets/ + references/
  skill-audit/     SKILL.md + references/
examples/
docs/i18n/         README.<lang>.md
```

## ホスト互換

| Host examples | Typical path |
|---------------|--------------|
| Amp, Cursor, Codex, Gemini CLI, Kimi, Cline, … | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Global | `~/.agents/skills/`, `~/.claude/skills/` |

## 安全とプライバシー

- デフォルトは非破壊
- グローバルスキルは編集しない
- 削除は確認必須
- 静かな commit なし
- 秘密情報をスキルに書かない

## FAQ

**mem0 required?** いいえ。

**Overwrite skills?** UPDATE に選んだものだけ。

**Where to put skills?** できれば `.agents/skills/`。

**Why is stale worse?** 誤った地図が自動注入されるから。

**Only one skill?** 可能だがループが弱い。

**Official affiliation?** なし — オープンな Agent Skills 形式。

## 開発

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job
npx skills add ./ --list
npx skills add ./ --skill distill-skill --skill skill-audit -g -y
```

### Guidelines

1. SKILL.md は短く 2. description はトリガーのみ 3. 移植可能 4. name=ディレクトリ 5. version/CHANGELOG 6. demos は examples/

English (`README.md`) is the source of truth for translations.

## ライセンス

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 関連

- [Agent Skills](https://agentskills.io)
- [skills.sh](https://skills.sh)
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [GitHub](https://github.com/alexio777/learn-on-the-job)
