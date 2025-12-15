"""アプリケーション設定モジュール."""

from pathlib import Path

from pydantic import HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """アプリケーション設定."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ログ設定
    log_level: str = "INFO"

    # データ保存ディレクトリ
    data_dir: Path = Path("./data")

    # HTTP クライアント設定
    request_timeout: int = 30
    user_agent: str = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    )

    # Slack 設定
    slack_webhook_url: HttpUrl | None = None


settings = Settings()
