"""ニュース記事のデータモデル."""

from datetime import datetime

from pydantic import BaseModel, HttpUrl


class Article(BaseModel):
    """ニュース記事."""

    id: str
    title: str
    url: HttpUrl
    published_at: datetime
    summary: str | None = None
    source: str

    def __hash__(self) -> int:
        """ID でハッシュ化."""
        return hash(self.id)

    def __eq__(self, other: object) -> bool:
        """ID で等価比較."""
        if not isinstance(other, Article):
            return NotImplemented
        return self.id == other.id
