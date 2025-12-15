# タスクリスト

## 環境構築

- [x] requirements.md を更新（決定事項を反映）
- [x] pyproject.toml を作成
- [x] .python-version を作成
- [x] .gitignore を作成
- [x] .pre-commit-config.yaml を作成
- [x] .env.example を作成
- [x] src/automation/ ディレクトリ構造を作成
- [x] tests/ ディレクトリを作成
- [x] README.md を作成
- [x] uv sync で依存関係をインストール
- [x] git init でリポジトリ初期化
- [x] pre-commit install でフックを有効化

## 完了
環境構築が完了しました。

## Slack ニュース自動配信（ai チャンネル）

### Phase 1: 基盤（設定・ロギング）
- [ ] src/automation/config.py - pydantic-settings による設定管理
- [ ] src/automation/logging.py - structlog 設定
- [ ] .env.example 更新 - Slack Webhook URL 追加

### Phase 2: データモデル
- [ ] src/automation/news/models.py - Article モデル定義

### Phase 3: スクレイパー
- [ ] src/automation/news/scraper.py - 基底スクレイパークラス
- [ ] src/automation/news/sources/__init__.py - ソースパッケージ
- [ ] src/automation/news/sources/anthropic.py - Anthropic ニューススクレイパー

### Phase 4: ストレージ
- [ ] src/automation/storage/__init__.py - ストレージパッケージ
- [ ] src/automation/storage/json_store.py - 既読記事の JSON 管理

### Phase 5: Slack 連携
- [ ] src/automation/slack/__init__.py - Slack パッケージ
- [ ] src/automation/slack/client.py - Slack Webhook クライアント

### Phase 6: CLI・統合
- [ ] src/automation/cli.py - typer CLI
- [ ] src/automation/__main__.py - モジュール実行対応

### Phase 7: テスト
- [ ] tests/test_models.py - モデルのテスト
- [ ] tests/test_scraper.py - スクレイパーのテスト
- [ ] tests/test_slack.py - Slack クライアントのテスト

### Phase 8: ユーザー作業
- [ ] Slack App 作成 & Incoming Webhook 設定
- [ ] .env に SLACK_WEBHOOK_URL を設定
- [ ] 動作確認（uv run python -m automation fetch --dry-run）
- [ ] 本番実行（uv run python -m automation fetch --send）
