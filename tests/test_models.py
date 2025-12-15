"""モデルのテスト."""

from datetime import UTC, datetime

from automation.news.models import Article


class TestArticle:
    """Article モデルのテスト."""

    def test_create_article(self) -> None:
        """記事を作成できる."""
        article = Article(
            id="test-123",
            title="Test Article",
            url="https://example.com/article",  # type: ignore[arg-type]
            published_at=datetime(2024, 1, 1, tzinfo=UTC),
            summary="Test summary",
            source="test",
        )

        assert article.id == "test-123"
        assert article.title == "Test Article"
        assert str(article.url) == "https://example.com/article"
        assert article.source == "test"

    def test_article_equality(self) -> None:
        """同じ ID の記事は等しい."""
        article1 = Article(
            id="same-id",
            title="Title 1",
            url="https://example.com/1",  # type: ignore[arg-type]
            published_at=datetime.now(UTC),
            source="test",
        )
        article2 = Article(
            id="same-id",
            title="Title 2",
            url="https://example.com/2",  # type: ignore[arg-type]
            published_at=datetime.now(UTC),
            source="test",
        )

        assert article1 == article2

    def test_article_hash(self) -> None:
        """記事をセットに追加できる."""
        article1 = Article(
            id="id-1",
            title="Title",
            url="https://example.com/1",  # type: ignore[arg-type]
            published_at=datetime.now(UTC),
            source="test",
        )
        article2 = Article(
            id="id-1",
            title="Title",
            url="https://example.com/1",  # type: ignore[arg-type]
            published_at=datetime.now(UTC),
            source="test",
        )

        articles = {article1, article2}
        assert len(articles) == 1

    def test_summary_optional(self) -> None:
        """summary は省略可能."""
        article = Article(
            id="test",
            title="Test",
            url="https://example.com",  # type: ignore[arg-type]
            published_at=datetime.now(UTC),
            source="test",
        )

        assert article.summary is None
