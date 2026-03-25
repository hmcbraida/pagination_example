import os
from collections.abc import Generator

from fastapi import Depends, FastAPI, Query
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from page_example.models import Quote
from page_example.store import QuotationStore

# ===========================
# Setup, not very interesting
# ===========================

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///quotes.db")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

app = FastAPI()


def get_session() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session


def get_store(session: Session = Depends(get_session)) -> QuotationStore:
    return QuotationStore(session)


# ===================
# The actual endpoint
# ===================


@app.get("/quotes", response_model=list[Quote])
def list_quotes(
    page_size: int = Query(default=10, ge=1, le=100),
    page_number: int = Query(default=0, ge=0),
    store: QuotationStore = Depends(get_store),
) -> list[Quote]:
    return store.get_quotes().paginate(
        page_size=page_size, page_number=page_number
    )
