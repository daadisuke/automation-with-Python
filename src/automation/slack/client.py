"""Slack Webhook クライアント."""

import httpx

from automation.config import settings
from automation.logging import get_logger
from automation.news.models import Article

logger = get_logger(__name__)


class SlackClient:
    """Slack Incoming Webhook クライアント."""

    def __init__(self, webhook_url: str | None = None) -> None:
        """クライアントを初期化.

        Args:
            webhook_url: Webhook URL（省略時は設定から取得）
        """
        self._webhook_url = webhook_url or (
            str(settings.slack_webhook_url) if settings.slack_webhook_url else None
        )
        self._client = httpx.Client(timeout=30)

    def __enter__(self) -> "SlackClient":
        """コンテキストマネージャー開始."""
        return self

    def __exit__(self, *args: object) -> None:
        """コンテキストマネージャー終了."""
        self._client.close()

    def send_articles(self, articles: list[Article], source_label: str) -> bool:
        """記事一覧を Slack に送信.

        Args:
            articles: 送信する記事リスト
            source_label: ソースの表示名（例: "Anthropic"）

        Returns:
            送信成功時 True
        """
        if not self._webhook_url:
            logger.error("slack_webhook_url_not_configured")
            return False

        if not articles:
            logger.info("no_articles_to_send")
            return True

        message = self._format_message(articles, source_label)
        return self._send(message)

    def _format_message(self, articles: list[Article], source_label: str) -> dict:
        """Slack メッセージをフォーマット."""
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f":newspaper: 新着ニュース - {source_label}",
                    "emoji": True,
                },
            },
            {"type": "divider"},
        ]

        for article in articles:
            # タイトルと URL
            article_block = {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*<{article.url}|{article.title}>*",
                },
            }
            blocks.append(article_block)

            # サマリーがあれば追加
            if article.summary:
                context_block = {
                    "type": "context",
                    "elements": [
                        {
                            "type": "mrkdwn",
                            "text": f">{article.summary[:150]}...",
                        }
                    ],
                }
                blocks.append(context_block)

        return {"blocks": blocks}

    def _send(self, message: dict) -> bool:
        """メッセージを送信."""
        if not self._webhook_url:
            return False
        try:
            response = self._client.post(self._webhook_url, json=message)
            response.raise_for_status()
            logger.info("slack_message_sent")
            return True
        except httpx.HTTPError as e:
            logger.error("slack_send_failed", error=str(e))
            return False
