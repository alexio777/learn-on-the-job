# Learn on the Job

[![skills.sh](https://img.shields.io/badge/skills.sh-alexio777%2Flearn--on--the--job-0a0a0a?logo=vercel&logoColor=white)](https://skills.sh/alexio777/learn-on-the-job)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](../../LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-brightgreen)](https://agentskills.io)

**言語:**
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
[Malti](README.mt.md) ·
[すべての翻訳](README.md)

---

**プロジェクトメモリをキュレーションされた自動読み込みスキルへ**変え、そのスキルが腐るのを防ぐエージェントスキルです。

多くのメモリシステムは**蓄積するだけ**です。行き止まり、一時的なハック、古い結論まで全部覚えます。このパッケージは、相補的な 2 つのスキルでループを閉じます。

| スキル | 役割 |
|--------|------|
| **[distill-skill](../../skills/distill-skill/SKILL.md)** | メモリ → 検証済み `SKILL.md` + 由来台帳 |
| **[skill-audit](../../skills/skill-audit/SKILL.md)** | ドリフト / 重複 / 肥大 → **KEEP · REFRESH · MERGE · PRUNE** |

[Agent Skills](https://agentskills.io) 対応の任意のホストで動作します：Claude Code、Codex、Cursor、Kimi Code、Grok Build、OpenCode、Copilot など。[`npx skills`](https://github.com/vercel-labs/skills) で一度インストール；[skills.sh](https://skills.sh) で発見できます。

## なぜ存在するのか

コーディングエージェントは、**あなたのリポジトリで**学んだことを再利用できると強くなります。セッションメモリ（mem0、claude-mem、メモ）は蓄積には優れていますが、生のメモリは自動読み込みのトリガーとしては不向きです。

- 永続的な事実と一度きりのデバッグが混ざる
- コードが動くと陳腐化する
- エージェントに知識を*いつ*読み込むべきか教えない

**Agent Skills** は発見と段階的読み込みを解決します。**Learn on the Job** は欠けている橋です。検証済みのパターンをスキルに結晶化し、古い地図が次のタスクを汚染しないよう監査します。

```text
session work → memory → distill → SKILL.md (+ ledger)
                                    ↑              │
                                    └── audit ←────┘
                                         (KEEP / REFRESH / MERGE / PRUNE)
```

## 対象者

- 長寿命リポジトリでコーディングエージェントを**毎日**動かすチーム
- エージェントがプロジェクトメモリを持っているのに再利用可能なスキルに変えていない人
- ウィキ風のコピペではなく、**生きたファイルを指す**スキルが欲しいメンテナー
- マルチエージェント構成（`.agents/skills` / `.claude/skills`）にスキルを配布する人

## 機能

- **2 スキルのループ** — 学ぶ（`distill-skill`）と誤ったものを忘れる（`skill-audit`）
- **生きたファイルでの検証** — 荷重のある主張はすべて現在のツリーと照合される
- **由来台帳** — 安価なドリフト信号（`source_of_truth` + `last_verified_git`）
- **バックエンド非依存のメモリ** — mem0、claude-mem、または素のメモ；何もなければクリーンに停止
- **移植可能** — ホスト固有のツール ID なし；Agent Skills クライアント横断で動作
- **デフォルトで安全** — 監査は `--fix` を渡さない限りレポートのみ；黙って削除しない
- **配置のハードフェイル** — スキルを捏造するよりコード／設定／テストを優先
- **段階的開示** — 薄い `SKILL.md` 本体；詳細は `references/` に

## インストール

### 推奨

```bash
npx skills add alexio777/learn-on-the-job
```

### 特定のスキルのみ

```bash
npx skills add alexio777/learn-on-the-job --skill distill-skill --skill skill-audit
```

### グローバルインストール（全プロジェクト）

```bash
npx skills add alexio777/learn-on-the-job -g
```

### 特定のエージェントを対象にする

```bash
npx skills add alexio777/learn-on-the-job -a claude-code -a codex -a cursor
```

### パッケージ内容の一覧（インストールなし）

```bash
npx skills add alexio777/learn-on-the-job --list
```

### インストールせずに一度だけ使う

```bash
npx skills use alexio777/learn-on-the-job@distill-skill
npx skills use alexio777/learn-on-the-job@skill-audit
```

### ローカルチェックアウトから

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
npx skills add ./learn-on-the-job --list
npx skills add ./learn-on-the-job -g -y
```

### あとから更新

```bash
npx skills update distill-skill skill-audit
# or
npx skills update
```

## 前提条件

| 要件 | 理由 |
|------|------|
| **Git リポジトリ** | 台帳が短い SHA を保存；ドリフトは `git log` を使う |
| **プロジェクトメモリ** | distill が読む対象（下記参照） |
| **Agent Skills ホスト** | Claude Code、Codex、Cursor、Kimi、Grok、OpenCode、… |

### メモリバックエンド（利用可能な最初のものが勝つ）

1. **mem0**（または類似のプロジェクトメモリ MCP/API） — このリポジトリにフィルタ
2. **claude-mem** / ローカル観測ストア
3. **ファイルシステムのメモ** — `MEMORY.md`、`docs/memory/`、指し示すセッション記録

プロジェクトスコープのメモリが何も得られない場合、`distill-skill` は**クリーンに停止**し、何を探したかを報告します。メモリを捏造することはありません。

## クイックスタート

1. メモリをオンにした状態で数セッション作業する（またはセッションメモを貼る）。
2. エージェントに **distill-skill** の実行を依頼する：

   > このアプリのデプロイ方法についてスキルを蒸留して。

   またはバッチモード（トピックなし）：

   > 密なメモリクラスタごとにバッチモードで distill-skill を実行して。

3. 提案された `.agents/skills/<name>/SKILL.md` と台帳エントリをレビュー。満足したらコミット。
4. さらに作業したあと **skill-audit** を実行：

   > リポジトリのスキルを腐敗について監査して。

5. 機械的な lint のみ：

   > skill-audit --fix

6. 内容の刷新は、表示されたフォローアップを実行：

   > distill-skill deploy-wrangler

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

### ハードルール（両スキル）

1. **メモリは生；スキルはキュレーション済み。** メモリをそのまま吐き出さない。
2. **生きたファイルに対して検証する。** 未検証の主張はアサーションではなく留保になる。
3. **監査は検出；distill が再検証。** 監査はスキル本体を黙って書き換えない。
4. **配置のハードフェイル。** スキルを捏造するよりコード／設定／テストを優先。
5. **人間のレビューゲート。** 蒸留スキルを黙ってコミットしない。

## スキルリファレンス

### distill-skill

**使うとき：** メモリを自動読み込みスキルに結晶化；learn-on-the-job パス；繰り返しパターンを `SKILL.md` にする。

| モード | 入力 | 動作 |
|--------|------|------|
| 単一 | トピックまたはスキル名 | 1 スキルを蒸留 |
| バッチ | 空のトピック | 密なクラスタごと（上限：5 スキル超なら先に計画） |

**パイプライン：** メモリを探す → クラスタ化 → 重複排除／ラベル付け（NEW/UPDATE/SKIP/PRUNE）→ 取得とタグ → ライブ検証 → 書き込み → 台帳 → keep-iff-improves ゲート → レポート。

**ラベル：**

| ラベル | 動作 |
|--------|------|
| NEW | `SKILL.md` を作成 |
| UPDATE | コンパクトな書き換え（追記なし／「Recent updates」なし） |
| SKIP | 触らない |
| PRUNE | 削除を提案（黙った `rm` なし） |

**書き込み先：**

```text
.agents/skills/<name>/SKILL.md          # preferred cross-agent default
.agents/distill-skill-ledger.json
```

リポジトリがすでに `.claude/skills/` を使っている場合は、そのツリーと対応する台帳パスが使われます。**リポジトリあたり 1 ツリー — 二重書き込みなし。**

詳細：[skills/distill-skill/SKILL.md](../../skills/distill-skill/SKILL.md) とその `references/`。

### skill-audit

**使うとき：** スキルの監査／刷新／剪定；腐敗チェック；KEEP/REFRESH/MERGE/PRUNE の分類。

| フラグ | 意味 |
|--------|------|
| `--report-only` | 一切書かない（複数スキル実行時のデフォルト） |
| `--fix` | 機械的 lint ＋ description の引き締め ＋ 確認済み PRUNE のみ |
| `--changed-since <ref>` | ソースが `<ref>` 以降に変わったスキルのみ |

**主ラベル：**

| ラベル | 意味 | 内容の書き換え |
|--------|------|----------------|
| KEEP | ソースは健全、トリガーは明確 | — |
| REFRESH | ドリフトまたは古い主張 | `distill-skill <name>` を実行 |
| MERGE | 同じソースでの重複 | ユーザーが所有者を選ぶ |
| PRUNE | 対象が消えた | 削除確認 ＋ 台帳から削除 |

**副フラグ**（主ラベルを置き換えない）：`prime?`、`untested-gate?`、任意の利用フラグ `never-loaded` / `hot-but-flagged`。

詳細：[skills/skill-audit/SKILL.md](../../skills/skill-audit/SKILL.md)。

## 由来台帳

サイドカー（`skills/` の下には置かない — 自動読み込みされないように）：

```json
{
  "deploy-wrangler": {
    "source_of_truth": ["scripts/deploy.sh", "package.json"],
    "last_verified_git": "a1b2c3d",
    "source_memory_ids": ["uuid-…"]
  }
}
```

| フィールド | 目的 |
|------------|------|
| `source_of_truth` | スキルがマップする生きたファイル — 安価なドリフト信号 |
| `last_verified_git` | 主張が最後に確認された短い SHA |
| `source_memory_ids` | メモリへの由来 |
| `behavior_tested` | 規律スキル向けの任意の RED/GREEN 結果 |

完全なスキーマ：[skills/distill-skill/references/ledger-schema.md](../../skills/distill-skill/references/ledger-schema.md)。  
例：[examples/sample-ledger.json](../../examples/sample-ledger.json)。

## 良い蒸留スキルの姿

- **Description** = 正確な自動読み込みトリガー（タスク、ファイル、動詞）— ワークフローのダンプではない
- **本体** = 地図 ＋ 手順 ＋ 落とし穴；コピーした内容より生きたファイルへのリンクを優先
- **行数予算** = 目標 40–90 行；120 超で警告；約 160 超で分割
- **地図 vs 規律** = 事実の地図はライブ検証が必要；ゲート規則は任意の RED/GREEN を使ってよい

テンプレート：[skills/distill-skill/assets/skill-template.md](../../skills/distill-skill/assets/skill-template.md)。  
サンプル：[examples/sample-skill/SKILL.md](../../examples/sample-skill/SKILL.md)。

## パッケージ構成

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

## ホスト互換性

| ホストの例 | 典型的なプロジェクトスキルパス |
|------------|--------------------------------|
| Amp、Cursor、Codex、Gemini CLI、Kimi、Cline、… | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| グローバルユーザースキル | `~/.agents/skills/`、`~/.claude/skills/`、… |

`npx skills add` は選択したエージェントにインストールします。Distill はコミットしてチームと共有できるよう、**プロジェクトローカル**のスキルを書き込みます。

## 安全とプライバシー

- **デフォルトで非破壊** — skill-audit は `--fix` を渡さない限りレポートのみ
- **ユーザーグローバルスキルは編集しない** — 重複を報告するのみ
- **確認なしにスキルディレクトリを削除しない**
- **黙ったコミットなし** — distill 出力に人間のレビューゲート
- **メモリはあなたのまま** — このパッケージは指示のみを出荷；外部へ電話しない
- **行動 RED/GREEN** はホストにサブエージェントがない場合は任意（`untested-gate?` フラグ）

蒸留スキルに秘密を入れないでください。値ではなく環境変数の*名前*へのポインタを優先してください。

## よくある質問

**mem0 は必要ですか？**  
いいえ。貼り付けたメモを含む任意のメモリ面が使えます。メモリ源がなければ、distill は明確なメッセージで停止します。

**既存のスキルを上書きしますか？**  
distill 中に UPDATE に選んだスキルだけです。監査は本体を書き換えません；REFRESH は常に distill に戻します。

**スキルはどこに置くべきですか？**  
マルチエージェントのリポジトリでは `.agents/skills/` を推奨。チームがすでに使うツリーに合わせて一貫させます。

**なぜ古いスキルはスキルなしより悪いのですか？**  
自動読み込みは一致するタスクで誤った地図をエージェントのコンテキストに注入します。skill-audit はそれを捕まえるために存在します。

**2 つのうち 1 つだけ使えますか？**  
はい、ただしループは弱くなります。監査なしの distill は腐敗を蓄積し；distill なしの監査は維持する高品質なものがありません。

**Anthropic / Vercel / OpenAI と提携していますか？**  
いいえ。オープンな [Agent Skills](https://agentskills.io) 形式に従い、コミュニティの `npx skills` CLI 経由でインストールします。

## 開発

```bash
git clone https://github.com/alexio777/learn-on-the-job.git
cd learn-on-the-job

# Discover skills in this package
npx skills add ./ --list

# Local smoke install
npx skills add ./ --skill distill-skill --skill skill-audit -g -y

# CI-style frontmatter checks run on push (see .github/workflows/)
```

コントリビューター向けメモ：[AGENTS.md](../../AGENTS.md)。変更履歴：[CHANGELOG.md](../../CHANGELOG.md)。

### 編集ガイドライン

1. 各 `skills/*/SKILL.md` を薄く保ち；深みは `references/` に。
2. description は**トリガーのみ** — frontmatter にワークフローのダンプを入れない。
3. 移植性を保つ：ホスト固有のツール ID、絶対ホームパスなし。
4. frontmatter の `name` は親ディレクトリ名と一致させる。
5. ユーザー向けの変更では `metadata.version` と `CHANGELOG.md` を上げる。
6. デモは `examples/` の下に置き、`skills/` には置かない（置いたらインストールされる）。

### 翻訳の更新

英語（`README.md`）が真実の源です。翻訳は `docs/i18n/README.<lang>.md` にあります。ユーザー向けドキュメントを変えるときは、まず英語を更新し、その後翻訳を刷新してください。

## ライセンス

[MIT](../../LICENSE) © [alexio777](https://github.com/alexio777)

## 関連

- [Agent Skills 仕様](https://agentskills.io)
- [skills.sh](https://skills.sh) — スキルの発見とインストール
- [npx skills CLI](https://github.com/vercel-labs/skills)
- [このパッケージ（GitHub）](https://github.com/alexio777/learn-on-the-job)
