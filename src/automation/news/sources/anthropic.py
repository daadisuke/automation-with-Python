"""Anthropic ニューススクレイパー."""

import json
import re
from datetime import datetime

from bs4 import BeautifulSoup

from automation.logging import get_logger
from automation.news.models import Article
from automation.news.scraper import BaseScraper

logger = get_logger(__name__)


class AnthropicScraper(BaseScraper):
    """Anthropic ニュースページのスクレイパー."""

    source_name = "anthropic"
    _base_url = "https://www.anthropic.com"
    _news_url = f"{_base_url}/news"

    def fetch_articles(self) -> list[Article]:
        """Anthropic のニュース記事を取得する."""
        logger.info("fetching_articles", url=self._news_url)

        response = self._client.get(self._news_url)
        response.raise_for_status()

        articles = self._parse_articles(response.text)
        logger.info("fetched_articles", count=len(articles))

        return articles

    def _parse_articles(self, html: str) -> list[Article]:
        """HTML から記事を抽出する."""
        soup = BeautifulSoup(html, "lxml")

        # Next.js の __NEXT_DATA__ から JSON データを抽出
        script_tag = soup.find("script", id="__NEXT_DATA__")
        if script_tag and script_tag.string:
            return self._parse_from_next_data(script_tag.string)

        # フォールバック: HTML から直接パース
        return self._parse_from_html(soup)

    def _parse_from_next_data(self, json_str: str) -> list[Article]:
        """Next.js の JSON データから記事を抽出."""
        try:
            data = json.loads(json_str)
            posts = data.get("props", {}).get("pageProps", {}).get("posts", [])

            articles = []
            for post in posts:
                article = self._post_to_article(post)
                if article:
                    articles.append(article)

            return sorted(articles, key=lambda a: a.published_at, reverse=True)
        except (json.JSONDecodeError, KeyError) as e:
            logger.warning("failed_to_parse_next_data", error=str(e))
            return []

    def _post_to_article(self, post: dict) -> Article | None:
        """post オブジェクトを Article に変換."""
        try:
            slug = post.get("slug", "")
            title = post.get("title", "")
            published_str = post.get("publishedAt", "")
            summary = post.get("metaDescription") or post.get("excerpt", "")

            if not slug or not title:
                return None

            # ISO 8601 形式の日付をパース
            published_at = datetime.fromisoformat(published_str.replace("Z", "+00:00"))

            url_str = f"{self._base_url}/news/{slug}"
            return Article(
                id=f"anthropic-{slug}",
                title=title,
                url=url_str,  # type: ignore[arg-type]
                published_at=published_at,
                summary=summary[:200] if summary else None,
                source=self.source_name,
            )
        except (ValueError, TypeError) as e:
            logger.debug("failed_to_parse_post", error=str(e), post=post)
            return None

    def _parse_from_html(self, soup: BeautifulSoup) -> list[Article]:
        """HTML から直接記事を抽出（フォールバック）."""
        articles = []

        # リンクから記事を探す
        for link in soup.find_all("a", href=re.compile(r"^/news/[^/]+$")):
            href_attr = link.get("href", "")
            # href属性はstr | AttributeValueList | Noneの可能性があるため、strに変換
            if isinstance(href_attr, str):
                href = href_attr
            elif href_attr is not None:
                href = str(href_attr)
            else:
                href = ""
            slug = href.replace("/news/", "")

            # タイトルを探す
            title_elem = link.find(["h2", "h3", "span"])
            title = title_elem.get_text(strip=True) if title_elem else slug

            if slug and title:
                url_str = f"{self._base_url}{href}"
                articles.append(
                    Article(
                        id=f"anthropic-{slug}",
                        title=title,
                        url=url_str,  # type: ignore[arg-type]
                        published_at=datetime.now(),
                        summary=None,
                        source=self.source_name,
                    )
                )

        # 重複を除去
        seen = set()
        unique_articles = []
        for article in articles:
            if article.id not in seen:
                seen.add(article.id)
                unique_articles.append(article)

        return unique_articles
