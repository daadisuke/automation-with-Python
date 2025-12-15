# Python自動化 環境構築 要件定義

## 目的・スコープ
- **自動化対象**: ニュース収集（Webスクレイピング）
- **対象OS/端末**: macOS Sonoma on Apple Silicon
- **実行形態**: ローカル手動実行（将来的に launchd でスケジュール化）

## 開発・実行環境
- **Python**: 3.13（pyenv で管理）
- **パッケージ管理**: uv（ロックファイル前提、`.venv` をプロジェクト配下に作成）
- **グローバルCLI**: pipx で uv, ruff, pre-commit を導入
- **シェル**: zsh（`~/.zshrc` に各ツールの初期化を追記）

## プロジェクト構成
```
pythonautomation/
├── .python-version          # pyenv用（3.13）
├── pyproject.toml           # uv用プロジェクト定義
├── uv.lock                  # 依存関係ロックファイル
├── .gitignore
├── .env                     # 環境変数（gitignore対象）
├── .env.example             # 環境変数テンプレート
├── .pre-commit-config.yaml
├── src/
│   └── automation/
│       ├── __init__.py
│       └── news/            # ニュース収集モジュール
│           └── __init__.py
├── scripts/                 # CLIエントリーポイント
└── tests/
```
- **src/ レイアウト**: import の明確化のため採用
- **エントリーポイント**: `scripts/` または typer による CLI
- **設定**: `.env` + `pydantic-settings`
- **ロギング**: `structlog`（JSON出力対応）

## 依存パッケージ

### 本番用
| パッケージ | 用途 |
|-----------|------|
| `httpx` | 非同期対応HTTPクライアント |
| `beautifulsoup4` | HTML解析 |
| `lxml` | 高速HTMLパーサー |
| `pydantic` | データバリデーション |
| `pydantic-settings` | 環境変数管理 |
| `typer` | CLI作成 |
| `structlog` | 構造化ロギング |

### 開発用
| パッケージ | 用途 |
|-----------|------|
| `ruff` | フォーマット + Lint |
| `mypy` | 型チェック |
| `pytest` | テスト |
| `pytest-cov` | カバレッジ計測 |
| `pre-commit` | コミットフック |

## コーディング規約・静的解析
- **フォーマッタ**: `ruff format`（Black互換スタイル）
- **Lint**: `ruff`（基本ルール + import順自動整形）
- **型チェック**: `mypy`（`strict = false` から段階的に引き上げ）
- **コミットフック**: `pre-commit` でフォーマット・lint・型チェックを自動実行

## テスト・品質
- **テスト**: `pytest` + `pytest-cov`（最小限でもスモークテストを用意）
- **CI**: GitHub Actions で lint + test（必要に応じて追加）

## 運用・配布
- **スケジューラ**: `launchd`（macOS）を想定
- **パッケージ化**: `uv pip install -e .` でインストール可能
- **ログ・成果物**: ローカル保存（将来的にクラウド連携も検討）

## セキュリティ・秘密情報
- APIキーやパスワードは `.env` を利用（`.gitignore` 対象）
- 必要に応じて macOS Keychain/1Password CLI を検討
- スクレイピング対象サイトの robots.txt / 利用規約を確認

## セットアップ手順
```bash
# 1. Python 3.13 をインストール（pyenv）
pyenv install 3.13
pyenv local 3.13

# 2. 依存関係をインストール（uv）
uv sync

# 3. pre-commit フックを有効化
uv run pre-commit install
```
