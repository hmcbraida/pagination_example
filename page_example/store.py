from collections.abc import Callable
from typing import Protocol

import sqlalchemy as sa
import sqlalchemy.orm as sa_orm

from page_example.models import Quote
from page_example.schema import DBQuote

# =====================================================
# General purpose methods which could be used anywhere:
# =====================================================


class Paginator[T](Protocol):
    def paginate(
        self,
        page_size: int,
        page_number: int,
    ) -> list[T]: ...


class SAQueryPaginator[T, U](Paginator[U]):
    def __init__(
        self,
        query: sa.Select[tuple[T]],
        sa_session: sa_orm.Session,
        model_mapper: Callable[[T], U],
    ):
        self.query = query
        self.sa_session = sa_session
        self.model_mapper = model_mapper

    def paginate(self, page_size: int, page_number: int) -> list[U]:
        subquery = self.query.offset(page_size * page_number).limit(page_size)

        results = self.sa_session.execute(subquery)

        return [self.model_mapper(db_object) for db_object in results.scalars()]


# =============================================================
# How this setup can be concretely used (note simple interface)
# =============================================================


class QuotationStore:
    def __init__(self, sa_session: sa_orm.Session) -> None:
        self.sa_session = sa_session

    def get_quotes(self) -> Paginator[Quote]:
        query = sa.select(DBQuote)

        return SAQueryPaginator(
            query=query,
            sa_session=self.sa_session,
            model_mapper=lambda d: Quote(content=d.content, author=d.author),
        )
