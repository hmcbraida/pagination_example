# Pagination Example

This is an example project showing how to use pagination with a store class.

It is a FastAPI application exposing a single endpoint, `/quotes`, which returns
a list of motivational quotations.

## Seed the SQLite database

This project uses SQLite by default (`quotes.db` in the project root).

Run:

```sh
uv run python -m page_example.populate_quotes
```

This creates the table (if needed) and inserts 50 sample quotations.

## Run the API

```sh
uv run fastapi dev api.py
```

The API runs on `http://127.0.0.1:8000`. Swagger at <http://localhost:8000/docs>

## Pagination usage

Use query parameters on `/quotes`:

- `page_size` (default: `10`, min: `1`, max: `100`)
- `page_number` (default: `0`)

Example:

```bash
curl http://localhost:8000/quotes?page_size=10&page_number=0
```
