"""ストレージのテスト."""

import tempfile
from collections.abc import Generator
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch

import pytest

from automation.news.models import Article
from automation.storage import ArticleStore


@pytest.fixture
def temp_data_dir() -> Generator[Path]:
    """一時データディレクトリを作成."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)  # type: ignore[misc]


@pytest.fixture
def sample_article() -> Article:
    """サンプル記事を作成."""
    return Article(
        id="test-article-1",
        title="Test Article",
        url="https://example.com/test",  # type: ignore[arg-type]
        published_at=datetime.now(UTC),
        source="test",
    )


class TestArticleStore:
    """ArticleStore のテスト."""

    def test_new_article_is_not_seen(
        self, temp_data_dir: Path, sample_article: Article
    ) -> None:
        """新しい記事は未読."""
        with patch("automation.storage.json_store.settings") as mock_settings:
            mock_settings.data_dir = temp_data_dir
            store = ArticleStore(source="test")

            assert not store.is_seen(sample_article)

    def test_mark_seen(self, temp_data_dir: Path, sample_article: Article) -> None:
        """既読マークできる."""
        with patch("automation.storage.json_store.settings") as mock_settings:
            mock_settings.data_dir = temp_data_dir
            store = ArticleStore(source="test")

            store.mark_seen([sample_article])

            assert store.is_seen(sample_article)

    def test_filter_new(self, temp_data_dir: Path) -> None:
        """新着記事をフィルタリングできる."""
        with patch("automation.storage.json_store.settings") as mock_settings:
            mock_settings.data_dir = temp_data_dir
            store = ArticleStore(source="test")

            articles = [
                Article(
                    id=f"article-{i}",
                    title=f"Article {i}",
                    url=f"https://example.com/{i}",  # type: ignore[arg-type]
                    published_at=datetime.now(UTC),
                    source="test",
                )
                for i in range(5)
            ]

            # 最初の2件を既読にする
            store.mark_seen(articles[:2])

            # 残り3件が新着
            new_articles = store.filter_new(articles)
            assert len(new_articles) == 3

    def test_reset(self, temp_data_dir: Path, sample_article: Article) -> None:
        """既読履歴をリセットできる."""
        with patch("automation.storage.json_store.settings") as mock_settings:
            mock_settings.data_dir = temp_data_dir
            store = ArticleStore(source="test")

            store.mark_seen([sample_article])
            assert store.is_seen(sample_article)

            store.reset()
            assert not store.is_seen(sample_article)

    def test_persistence(self, temp_data_dir: Path, sample_article: Article) -> None:
        """データが永続化される."""
        with patch("automation.storage.json_store.settings") as mock_settings:
            mock_settings.data_dir = temp_data_dir

            # 1つ目のインスタンスで既読にする
            store1 = ArticleStore(source="test")
            store1.mark_seen([sample_article])

            # 2つ目のインスタンスでも既読
            store2 = ArticleStore(source="test")
            assert store2.is_seen(sample_article)
