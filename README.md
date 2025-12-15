# Python自動化プロジェクト

ニュース収集などの日常タスクを自動化するPythonプロジェクト。

## セットアップ

```bash
# Python 3.13 をインストール（pyenv）
pyenv install 3.13
pyenv local 3.13

# 依存関係をインストール
uv sync

# pre-commit フックを有効化
uv run pre-commit install
```

## 使い方

```bash
# 開発モードで実行
uv run python -m automation
```

## 開発

```bash
# フォーマット
uv run ruff format .

# Lint
uv run ruff check .

# 型チェック
uv run mypy src

# テスト
uv run pytest
```
