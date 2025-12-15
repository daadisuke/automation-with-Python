"""既読記事の JSON ストレージ."""

import json

from automation.config import settings
from automation.logging import get_logger
from automation.news.models import Article

logger = get_logger(__name__)


class ArticleStore:
    """既読記事を JSON ファイルで管理."""

    def __init__(self, source: str) -> None:
        """ストアを初期化.

        Args:
            source: ニュースソース名（ファイル名に使用）
        """
        self._source = source
        self._data_dir = settings.data_dir
        self._file_path = self._data_dir / f"{source}_seen.json"
        self._seen_ids: set[str] = set()
        self._load()

    def _load(self) -> None:
        """既読 ID をファイルから読み込む."""
        if self._file_path.exists():
            try:
                with self._file_path.open() as f:
                    data = json.load(f)
                    self._seen_ids = set(data.get("seen_ids", []))
                logger.debug("loaded_seen_ids", count=len(self._seen_ids))
            except (json.JSONDecodeError, OSError) as e:
                logger.warning("failed_to_load_store", error=str(e))
                self._seen_ids = set()
        else:
            self._seen_ids = set()

    def _save(self) -> None:
        """既読 ID をファイルに保存."""
        self._data_dir.mkdir(parents=True, exist_ok=True)
        with self._file_path.open("w") as f:
            json.dump({"seen_ids": list(self._seen_ids)}, f, indent=2)
        logger.debug("saved_seen_ids", count=len(self._seen_ids))

    def is_seen(self, article: Article) -> bool:
        """記事が既読かどうか."""
        return article.id in self._seen_ids

    def mark_seen(self, articles: list[Article]) -> None:
        """記事を既読としてマーク."""
        for article in articles:
            self._seen_ids.add(article.id)
        self._save()

    def filter_new(self, articles: list[Article]) -> list[Article]:
        """未読の記事のみをフィルタリング."""
        new_articles = [a for a in articles if not self.is_seen(a)]
        logger.info(
            "filtered_articles",
            total=len(articles),
            new=len(new_articles),
        )
        return new_articles

    def reset(self) -> None:
        """既読履歴をリセット."""
        self._seen_ids = set()
        if self._file_path.exists():
            self._file_path.unlink()
        logger.info("reset_store", source=self._source)
