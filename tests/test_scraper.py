"""スクレイパーのテスト."""

from automation.news.sources import AnthropicScraper


class TestAnthropicScraper:
    """AnthropicScraper のテスト."""

    def test_source_name(self) -> None:
        """ソース名が正しい."""
        scraper = AnthropicScraper()
        assert scraper.source_name == "anthropic"

    def test_fetch_articles_returns_list(self) -> None:
        """fetch_articles がリストを返す."""
        with AnthropicScraper() as scraper:
            articles = scraper.fetch_articles()

        assert isinstance(articles, list)
        # 実際の記事が取得できることを確認
        assert len(articles) > 0

    def test_article_has_required_fields(self) -> None:
        """取得した記事が必須フィールドを持つ."""
        with AnthropicScraper() as scraper:
            articles = scraper.fetch_articles()

        if articles:
            article = articles[0]
            assert article.id.startswith("anthropic-")
            assert article.title
            assert "anthropic.com" in str(article.url)
            assert article.source == "anthropic"
