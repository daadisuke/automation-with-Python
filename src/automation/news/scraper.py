"""スクレイパー基底クラス."""

from abc import ABC, abstractmethod

import httpx

from automation.config import settings
from automation.news.models import Article


class BaseScraper(ABC):
    """ニューススクレイパーの基底クラス."""

    source_name: str = "unknown"

    def __init__(self) -> None:
        """HTTP クライアントを初期化."""
        self._client = httpx.Client(
            timeout=settings.request_timeout,
            headers={"User-Agent": settings.user_agent},
            follow_redirects=True,
        )

    def __enter__(self) -> "BaseScraper":
        """コンテキストマネージャー開始."""
        return self

    def __exit__(self, *args: object) -> None:
        """コンテキストマネージャー終了時にクライアントをクローズ."""
        self._client.close()

    @abstractmethod
    def fetch_articles(self) -> list[Article]:
        """記事一覧を取得する.

        Returns:
            記事のリスト（新しい順）
        """
        ...
