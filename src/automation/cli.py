"""CLI エントリーポイント."""

import typer

from automation.logging import get_logger, setup_logging
from automation.news.sources import AnthropicScraper
from automation.slack import SlackClient
from automation.storage import ArticleStore

app = typer.Typer(help="ニュース自動配信ツール")
logger = get_logger(__name__)


@app.command()
def fetch(
    dry_run: bool = typer.Option(
        False, "--dry-run", "-n", help="Slack に送信せずに取得のみ行う"
    ),
    send: bool = typer.Option(False, "--send", "-s", help="Slack に送信する"),
) -> None:
    """ニュースを取得して Slack に送信する."""
    setup_logging()

    if not dry_run and not send:
        typer.echo("--dry-run または --send を指定してください")
        raise typer.Exit(1)

    # Anthropic ニュースを取得
    with AnthropicScraper() as scraper:
        articles = scraper.fetch_articles()

    # 新着のみフィルタリング
    store = ArticleStore(source="anthropic")
    new_articles = store.filter_new(articles)

    if not new_articles:
        typer.echo("新着記事はありません")
        return

    typer.echo(f"新着記事: {len(new_articles)} 件")
    for article in new_articles:
        typer.echo(f"  - {article.title}")
        typer.echo(f"    {article.url}")

    if dry_run:
        typer.echo("\n[dry-run] Slack への送信はスキップしました")
        return

    # Slack に送信
    with SlackClient() as client:
        success = client.send_articles(new_articles, source_label="Anthropic")

    if success:
        store.mark_seen(new_articles)
        typer.echo("Slack に送信しました")
    else:
        typer.echo("Slack への送信に失敗しました", err=True)
        raise typer.Exit(1)


@app.command()
def reset(
    source: str = typer.Option(
        "anthropic", "--source", "-s", help="リセットするソース"
    ),
) -> None:
    """既読履歴をリセットする."""
    setup_logging()

    store = ArticleStore(source=source)
    store.reset()
    typer.echo(f"{source} の既読履歴をリセットしました")


if __name__ == "__main__":
    app()
