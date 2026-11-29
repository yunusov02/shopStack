# Slice 1 — fix checklist

First review 2026-11-28 · last verified 2026-11-29.
Resolved items are removed from this list; what is left is what still has to be done.

Legend: 🔴 blocking / domain-rule violation · 🟡 architecture or convention · ⚪️ cleanup

---

## Done so far

- Every module imports; schemas are Pydantic and money is `Decimal`.
- `timestamptz` everywhere, `Mapped[Decimal]`, money `numeric(14,2)`, quantity `numeric(12,3)`.
- All five CHECK constraints reached the database.
- `sales.completed_at` is nullable in the model and in the database.
- Table and class names: `sale_lines`, `BarCode`.
- `updated_at` / `deleted_at` out of the model and out of the database.
- Alembic "Can't locate revision" conflict resolved; `current` equals `head`.
- Repositories take the session in `__init__`; the Unit of Work builds them in `__aenter__`.
- Repository methods that belong to later slices are gone; no more swallowed exceptions.
- `main.py` awaits `engine.dispose()`; `echo` comes from settings; `SessionDep` is `AsyncSession`.
- `scripts/seed.py` generates prices with `pydecimal`.

---

## 🔴 Blocking

- [ ] `modules/sales/service.py:51` — `await self.sales.add(sale_id: uuid.UUID, product: Product)`
      is a **SyntaxError**: type annotations inside a call. The module does not parse.
- [ ] No `relationship()` anywhere, so `Sale.lines` does not exist, yet
      `modules/sales/repository.py:21,32` uses `sale.lines.append(...)` and
      `selectinload(Sale.lines)`. Proof: `selectinload(Sale.lines)` → `AttributeError`.
      A `ForeignKey` only tells the database about the link; the Python attribute needs
      `relationship()` (with `back_populates`). Choose `lazy` deliberately — the default
      lazy load raises `MissingGreenlet` under async; `python.md` suggests `lazy="raise"`.
      This needs no migration: relationships exist only in Python.
- [ ] `modules/catalog/repository.py:20` — the signature now says `Product | None` but the
      body still returns `self.session.scalars(stmt)`, a result set. The annotation lies.
      Use `scalar()`.
- [ ] `modules/sales/repository.py:17` — `add(sale_id, product)` is really "append a line",
      while the spec's `SaleRepository.add` adds a **sale**. It also builds `SaleLine`
      without `name_snapshot`, `unit_price`, `quantity`, `line_total`, which are `NOT NULL`,
      and ignores that `session.get` can return `None`.
      Snapshotting the price and recomputing the total are domain rules: they belong in
      `SaleService`, not in the repository.
- [ ] `modules/sales/models.py:31` — `default=0.00` is a Python **float** → `Decimal("0.00")`.
      Measured: SQLAlchemy's asyncpg bind processor passes the value through as a float.
      Build `Decimal` from a **string**, never from a float literal.
- [ ] `Sale.status` is a plain `str` with no transition function. `draft → completed` must
      go through `SaleService.complete()`, never `obj.status = ...`.
- [ ] Set `completed_at` with `datetime.now(UTC)` in `complete()`; `datetime.utcnow()` is forbidden.

## 🟡 Architecture

- [ ] `db/main.py:10-19` still creates a module-level engine and sessionmaker at import time,
      while `main.py` creates another one in the lifespan. Keep exactly one engine, owned by
      the lifespan, reached through `request.app.state`. `get_session` / `SessionDep` then
      disappear — the session comes from the Unit of Work.
- [ ] `modules/sales/service.py:18-23` — the service builds its own repositories from a raw
      session, which bypasses the Unit of Work that already builds them. The service should
      take the `UnitOfWork` and call `uow.products` / `uow.sales`, then `uow.commit()` once.
      That single commit is what makes the operation atomic.
- [ ] `core/uow.py:15` — `self.session` is not initialised in `__init__`. `__aexit__` sets it
      to `None` and `commit()` checks for `None`, so the case is foreseen but the starting
      value is missing: calling `commit()` before `__aenter__` raises `AttributeError`,
      not the intended `RuntimeError`.
- [ ] `main.py:14,24` — `print()` in the lifespan; `python.md` forbids `print`, use `logging`.
- [ ] `core/settings.py:22` — `get_database_url` has no return type (mypy strict).

## ⚪️ Prepared too early or left over

- [ ] `core/settings.py:15-18` — `REDIS_*` are required fields; Redis arrives in slice 8.
      The app will not start without Redis settings in `.env`.
- [ ] `db/base.py:24-30` — `updated_at` / `deleted_at` are commented out instead of deleted.
      Git history keeps them.
- [ ] `modules/catalog/repository.py:3`, `modules/sales/repository.py:4` —
      `from sqlalchemy import Sequence` is the SQL `Sequence` object, unused. Delete.
- [ ] `modules/sales/repository.py:6` — `from sqlalchemy.future import select` is a
      deprecated alias for `from sqlalchemy import select`.
- [ ] `modules/sales/repository.py:12` — class `SalesRepository`; the spec and
      `service.py` both say `SaleRepository` (singular, like the model).

## ❌ Not written yet

- [ ] `modules/sales/service.py` — the heart of the slice:
      - [ ] `create_draft` — empty sale, `total = Decimal("0.00")`, status `draft`
      - [ ] `add_line(sale_id, barcode, quantity)` — barcode → product (404 if missing),
            snapshot name and price, compute `line_total` in `Decimal`, recompute the sale
            total, 409 if the sale is not `draft`.
            Note: the spec's endpoint takes a **barcode string**, not a `barcode_id`.
      - [ ] `complete(sale_id)` — only from `draft`, at least one line (else 409),
            set `completed_at`
- [ ] `modules/sales/routes.py` — empty. Four endpoints:
      `POST /api/v1/sales`, `POST /api/v1/sales/{id}/lines`,
      `POST /api/v1/sales/{id}/complete`, `GET /api/v1/sales/{id}`.
      Routers stay thin: parse → one service call → return.
- [ ] `GET /health` is missing. `main.py:42` has `/` instead, attached to the global `app`
      outside `create_app()`, which defeats the factory.
- [ ] `core/errors.py` — two imports and no body. Needs domain exceptions
      (`ProductNotFound`, `SaleNotDraft`, …) plus handlers producing
      `{"error": {"code", "message", "details"}}`. Services raise domain exceptions,
      never `HTTPException` — `service.py:49` currently raises a bare `ValueError`.

## 🟡 Infrastructure and conventions

- [ ] `docker-compose.yml` is missing — `postgres:16` with a healthcheck.
      The host already runs Postgres; `.env` points at port 15432.
- [ ] `tests/` does not exist. Add `[tool.pytest.ini_options]` with `asyncio_mode`,
      then `tests/integration/test_s01_sell_by_barcode.py`:
      - [ ] `test_sell_two_products_by_barcode_total_is_sum`
      - [ ] `test_unknown_barcode_returns_404_and_sale_unchanged`
      - [ ] `test_complete_empty_sale_returns_409`
      - [ ] `test_add_line_to_completed_sale_returns_409`
      - [ ] `test_price_change_after_sale_keeps_snapshot`
      - [ ] `test_line_total_decimal_rounding` (unit test)
- [ ] `pyproject.toml` has no ruff or mypy configuration; mypy must run in **strict** mode.
- [ ] No `tenants` / `locations` tables: `Sale.location_id` points at nothing and
      `scripts/seed.py:19-20` generates a fresh `uuid4()` tenant on every run.
      The spec wants one tenant and one location, and the seed must be idempotent.
- [ ] `scripts/seed.py:35,43` — nested random loops give up to 15 barcodes per product;
      the outer loop looks accidental.
- [ ] `scripts/seed.py` lives under `src/` but imports `faker`, a dev dependency —
      it breaks in a production install.
- [ ] `docs/adr/` does not exist. ADR 0001 modular monolith, ADR 0002 repository + Unit of Work.
      Each states: why, what the alternative was, what it costs.
- [ ] `docs/slices/01-sell-by-barcode.md` — slice notes from the template in `00 Roadmap.md`.
- [ ] `README.md` is empty — how to run the project after the slice.
- [ ] Branch `chore/01-slice-roadmap` → git rules ask for `feat/01-sell-by-barcode`.
- [ ] **Final step:** two migrations exist for one slice
      (`719b88604ab9_init_commit_remove_old_ones`, `6021f2b11391_migration_fixes`).
      One migration per slice, `0001_catalog_sales.py`. When the models are final:
      `alembic downgrade base` → delete both files → one `alembic revision --autogenerate
      -m "catalog and sales"` → `alembic upgrade head` → re-run the seed.
      Set `file_template` in `alembic.ini` so files are numbered, not hashed.

**Habit learned the hard way:** never delete a migration file that has been applied to a
database. `alembic downgrade` first, then delete. Otherwise `alembic_version` points at a
revision whose file is gone and every command fails with "Can't locate revision".

---

## Order of work

1. Fix the SyntaxError in `service.py`.
2. Add the relationships, fix `scalar()`, return `SaleRepository.add` to "add a sale".
3. One engine, owned by the lifespan; the service takes the Unit of Work.
4. Cleanups: `REDIS_*`, commented code, unused imports, `print`.
5. `core/errors.py`, then the service, then the routers.
6. Tenant / location tables plus an idempotent seed.
7. `docker-compose.yml`, then the tests.
8. Ruff and mypy strict, until both are green.
9. Collapse the migrations into one; ADRs, slice notes, README.

## Definition of done

- [ ] `uv run ruff check .`
- [ ] `uv run ruff format --check .`
- [ ] `uv run mypy src`
- [ ] `uv run pytest`
- [ ] The whole flow works by hand: seed → create draft → add two lines by barcode →
      complete → `GET` returns the completed sale with its snapshot prices.
- [ ] Every checklist box of slice 1 in `docs/roadmap/00 Roadmap.md` ticked.
