# Retail SaaS: slice-based roadmap

Nov 11, 2026 · updated Dec 2, 2026 · @Asilbek Yunusov

## How this roadmap works

The destination is the same system as the original v7 roadmap; only the order changes. Instead of stages, the project grows in **slices**: one small user flow that works end to end. A slice adds only the models, tables and technology its flow needs. A new technology arrives only after its **trigger**, a problem you have measured or reproduced.

Every slice runs the same loop:

1. **Flow.** Who does what, and what the result is, in one sentence.
2. **Simplest solution.** The minimum code for this flow. Nothing is prepared for later slices.
3. **Break it or measure it.** A failing test, parallel requests, Locust or `EXPLAIN` makes the problem visible.
4. **Fix.** The smallest change that solves the measured problem.
5. **Write it down.** A short ADR (problem, decision, alternative, cost); before/after numbers in the README.

Each slice lists:

- **Trigger:** the observable situation that justifies the work. If it hasn't happened yet, the work waits.
- **Builds:** what gets added, in the original roadmap's stack and module names.
- **Learn:** the concepts this slice teaches naturally.
- **Done when:** the test or measurement that proves the slice is finished.
- `[later]`: optional depth inside the slice, picked up after the main flow works.

Under each slice heading, **Know first** lists what to understand before you start, with a specific chapter, doc page, article or talk. Short names: **DDIA** = *Designing Data-Intensive Applications*, 1st ed. (Kleppmann); **Cosmic Python** = *Architecture Patterns with Python*, free at [cosmicpython.com](https://www.cosmicpython.com/).

Full specs for every slice (files, models, endpoints, steps, tests) are in the Slice specs files (`01` conventions, `02`–`11` one file per phase).

The original roadmap is not thrown away. It becomes the **concept backlog**: after every slice, check it for concepts that now arrive naturally. The mapping table at the end shows where each original stage landed.

## Rules fixed from day one

These rules don't wait for a trigger: fixing them later means a data migration, and that lesson isn't worth its price. Everything else (CI, cache, brokers, Docker artifacts, Kubernetes) is a two-way door and arrives when it hurts.

| Rule                                                                         | Why from the start                                | Cost of fixing it later                               |
|------------------------------------------------------------------------------|---------------------------------------------------|-------------------------------------------------------|
| Money is `Decimal` or an integer amount in tiyin                             | `float` rounding errors leak into every report    | Migrating every money column and historical amount    |
| Times are UTC and timezone-aware                                             | Naive times mix with each tenant's time zone      | Re-interpreting every timestamp                       |
| Every business table has `tenant_id`                                         | The column is free while there is one tenant      | Adding the column to every table and backfilling rows |
| A sale and its stock change share one ACID transaction                       | Asynchronous stock is how overselling starts      | Rewriting the sale path                               |
| Completed documents are never edited, only corrected                         | The accounting history stays trustworthy          | Deleted history can't be recovered                    |
| Every balance comes from a ledger                                            | Each change leaves an immutable entry             | Creating opening entries for existing balances        |
| A sale line snapshots price, cost and tax                                    | Later price changes never break old sales         | The real historical prices are lost                   |
| Modules keep the target layout: router, schemas, service, repository, models | Matches the modular monolith you will split later | Moving code between folders across the whole project  |

The `tenant_id` column exists from day one, but filtering on it and RLS arrive only when the second tenant appears (slice 7).

## Target architecture

The final system is unchanged from the original roadmap: a FastAPI modular monolith owns everything that must be strongly consistent, RabbitMQ carries work, Kafka carries facts, and services own their own databases. Only the arrival order changes. Every frontend is a React + TypeScript app that talks to the backends only through their APIs: back-office, POS terminal, staff admin for Platform and Audit, storefront, courier app and supplier portal.

![Final architecture: clients, edge, core, async, 8 services, external](assets/architecture.png)

Editable version: `11 Architecture diagram.excalidraw` (open at https://excalidraw.com).

The core writes domain events to its outbox in the same transaction and the relay publishes them to Kafka; RabbitMQ carries Celery tasks and notification commands. The data and ML platform (Phase I) reads the same Kafka events plus CDC and is not drawn here. The table below says which slice brings each part.

| Component                    | Stack                                                | Arrives in slice |
|------------------------------|------------------------------------------------------|------------------|
| Core monolith                | FastAPI, SQLAlchemy 2.0 async, Pydantic v2, Alembic  | 1                |
| PostgreSQL                   | RLS 7, partitions 16, PgBouncer 19                   | 1                |
| Back-office UI               | React + TypeScript SPA (Vite)                        | 8                |
| Redis                        | sessions 8, rate limits 13, cache 17                 | 8                |
| Logs, correlation ID, Sentry | structlog                                            | 14               |
| RabbitMQ + Celery            | workers, beat                                        | 18               |
| POS terminal                 | React + TypeScript PWA, IndexedDB                    | 25               |
| Outbox + Kafka               | relay with `SKIP LOCKED`, partitioned by `tenant_id` | 27               |
| Integration adapters         | payment, fiscal, SMS, printer, outbound webhooks     | 28               |
| Notification service         | worker + FastAPI, own Postgres                       | 29               |
| Platform and Billing         | Django + DRF, Celery                                 | 30               |
| Analytics service            | FastAPI, Postgres, ClickHouse `[later]`              | 31               |
| Storefront API               | inside the monolith                                  | 32               |
| Delivery service             | FastAPI, PostGIS, Redis GEO, WebSocket               | 33               |
| Tracing, metrics, dashboards | OpenTelemetry, Prometheus, Grafana, Loki             | 34               |
| Kubernetes, ingress, CD      | Helm, cert-manager, GitHub Actions                   | 35               |
| Audit service                | Django + DRF                                         | 36               |
| Media service                | FastAPI + worker, MinIO                              | 37               |
| Supplier portal              | Django + DRF API, React UI                           | 38               |
| Marketplace sync             | FastAPI + worker                                     | 39               |
| Data platform                | Debezium, Iceberg on MinIO, Airflow, dbt, Spark      | 48a–51           |
| ML serving                   | FastAPI, MLflow                                      | 53               |
| Assistant                    | FastAPI, text-to-SQL over Gold, tenant-safe RAG      | 55               |
| AI features                  | LLM adapter, MCP server, evals, pgvector, agent      | 56–63            |
| Shop simulator               | Python, NumPy; bulk history and live traffic         | 15a              |
| Cloud infrastructure         | Terraform or OpenTofu, one cloud provider            | 35a              |

## Paths through the roadmap

The goal is a middle+ engineer who can work across **backend, data engineering, ML and AI engineering**. Slice numbers are names, not a strict order: only the prerequisites are binding. Worked 1 → 63 in a row, data, ML and AI would start only after twelve services and eight ERP slices that they don't need. The **fast path** below reaches all four tracks first; the remaining slices are depth to come back to.

| Step | Track | Slices | What you have afterwards |
|------|-------|--------|--------------------------|
| 1 | Backend core | 1–19, with 15a before 16 | A deployed, measured, multi-tenant POS. **Checkpoint: job-ready backend engineer** |
| 2 | First AI features | 57, 58, 59, 56 | LLM calls with structured output, evals in CI, hybrid search, an MCP server |
| 3 | Business domain the models need | 20, 21, 22, 23 | Cost, promotions, customers and profit: the signals that forecasting and churn learn from |
| 4 | Events and first services | 26, 27, 28, 31, 34 | Outbox and Kafka, resilient adapters, the Analytics read model, tracing and metrics |
| 5 | Forecast baseline | 43 | The number every model must beat |
| 6 | Data engineering | 48a, 48b, 48c, 49, 51, 50 | Lakehouse, CDC, warehouse with dbt, quality gates, a Spark lab. **Checkpoint: data engineer** |
| 7 | Machine learning | 52a, 52b, 52c, 54a, 54b, 54c | Three models measured against baselines, recommendations, experiments, anomaly scores. **Checkpoint: ML engineer** |
| 8 | MLOps | 53, 35, 35a | Registry and serving, drift and retraining, Kubernetes, one real cloud. **Checkpoint: MLOps engineer** |
| 9 | AI engineering | 55, 60, 61, 62, 63 | Text-to-SQL and RAG, streaming chat, an agent behind approvals, cost and tracing. **Checkpoint: AI engineer** |
| 10 | Depth | 24, 25, 29, 30, 32, 33, 36–42, 44–47 | Offline POS, the remaining services, the full ERP |

`Daily learning list.md` turns this path into a day-by-day plan: every day names its Theory, Build, SQL and DSA.

Three slices on the fast path lean on something from step 10. Each has a stand-in, so nothing blocks:

| Slice | Wants | Stand-in on the fast path |
|-------|-------|---------------------------|
| 49 | The general ledger (40) to reconcile to | The slice 23 profit report and payment ledger; switch to the GL when 40 exists |
| 53 | Kubernetes (35) for the serving deploy | Production Compose from slice 12; slice 35 follows directly and moves it to Helm |
| 61 | The workflow engine (44) for approvals | The slice 9 approval token and the PO approval from slice 20 |

Why this order, the alternative and the cost: the alternative is strict numeric order, which gives the deepest backend but postpones three of the four target tracks for a very long time, and concepts learned that late have no time to settle before interviews. The cost of the fast path is that slices 25, 30, 32 and 33, the strongest distributed-systems pieces, come later; if a backend job is the near goal, do step 10's 25 and 30 right after step 4.

### Beyond the slices

These don't fit a slice, and middle+ interviews test all of them.

- **One PR per checklist group, reviewed before merge.** A solo project gives no code-review practice unless you create it: every PR description names the happy path, the edge cases and the blast radius, and gets a `/review-code` pass with `nit:` and `blocker:` comments that you resolve.
- **A design doc at every checkpoint:** "How does this work with 100× the tenants?" for the part you just built. Mock system design interviews start at step 1's checkpoint; the daily plan spreads system design practice through the first stages.
- **Theory tracks.** Python internals, PostgreSQL internals, networking and Linux, statistics and ML foundations live in the concept backlog and are scheduled day by day in `Daily learning list.md`.
- **Outside the repo:** three open-source PRs (reading unfamiliar code is its own skill) and one article per checkpoint, starting with deadlocks or RLS.

## Phase A: one store, one till

One seeded tenant and location, no auth yet. The goal is a correct sale before anything else.

| \#  | Slice                                | Trigger                               | Builds                                                                                                               | Stage   |
|-----|--------------------------------------|---------------------------------------|----------------------------------------------------------------------------------------------------------------------|---------|
| 1   | Cashier sells a product by barcode   | First flow                            | App factory, lifespan, settings, async session, Alembic, `Product`, `Barcode`, `Sale`, pytest, Compose with Postgres | 0, 2, 5 |
| 2   | Stock goes down and never below zero | Two parallel sales oversell in a test | Stock ledger, `StockLevel`, `CHECK`, reconciliation, row lock ordered by `variant_id`                                | 3, 5    |
| 3   | A retried request doesn't sell twice | Double click writes two sales         | `Idempotency-Key`, stored response, `409` on a changed payload                                                       | 5       |
| 4   | Pay, get change, print a receipt     | Real checkout                         | Cash, card, split payment, VAT snapshot, gapless receipt number                                                      | 5       |
| 5   | Open and close a shift               | Cash in the drawer doesn't match      | Shift, cash in/out, X and Z reports                                                                                  | 5       |
| 6   | Refund, void, exchange               | Customer brings an item back          | Refund against receipt, parallel refund test, void, exchange                                                         | 5       |

### 1 · Cashier sells a product by barcode

**Know first**

- App lifecycle and dependency injection: FastAPI [Lifespan events](https://fastapi.tiangolo.com/advanced/events/), [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/), [Bigger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- Async sessions and transactions: SQLAlchemy 2.0 [Asyncio](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html), [Transactions](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html)
- Repository, service layer, Unit of Work: Cosmic Python [ch. 2](https://www.cosmicpython.com/book/chapter_02_repository.html), [ch. 4](https://www.cosmicpython.com/book/chapter_04_service_layer.html), [ch. 6](https://www.cosmicpython.com/book/chapter_06_uow.html)
- Money as `Decimal`: [Python `decimal`](https://docs.python.org/3/library/decimal.html); fixtures and scopes: [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)

**Checklist**

- [ ] Repo, branch protection, conventional commits
- [ ] `uv`, `pyproject.toml`, lock file
- [ ] Pydantic Settings, UTC timezone-aware times
- [ ] Async SQLAlchemy engine and session, Alembic, Unit of Work foundation
- [ ] Application factory and lifespan that opens and closes the engine
- [ ] Module layout `modules/catalog`, `modules/sales`: router, schemas, service, repository, models
- [ ] `Product` (name, `Decimal` price, `tenant_id`) and `Barcode` table, unique per tenant
- [ ] `Sale` + `SaleLine` with a price snapshot; states `draft → completed`; `tenant_id` on both (child tables are not exempt)
- [ ] Endpoints: create draft, add line by barcode, complete; the sale service commits through the Unit of Work
- [ ] Compose with Postgres; pytest async + httpx; one integration test of the whole flow
- [ ] ADR: modular monolith; repository and Unit of Work

### 2 · Stock goes down and never below zero

**Know first**

- Lost updates and `SELECT ... FOR UPDATE`: DDIA ch. 7, "Preventing lost updates"
- Row locks and deadlocks: [PostgreSQL: Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html)
- Balance as a sum of immutable entries: DDIA ch. 11, "State, streams, and immutability"
- [PostgreSQL: Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) (`CHECK`)

**Checklist**

- [ ] `StockMovement` ledger (immutable): `receive`, `sale`, `adjustment`
- [ ] `StockLevel` (location × variant) with `CHECK (on_hand >= 0)`
- [ ] Initial stock enters through a `receive` movement (procurement comes later)
- [ ] Completion in one transaction: lock stock rows ordered by `variant_id` → decrement → movements → `completed`
- [ ] Test: two parallel sales of the last item, first without a lock (it oversells), then with `with_for_update`
- [ ] Reconciliation check: `on_hand` equals the sum of movements
- [ ] ADR: row lock vs atomic `UPDATE ... WHERE on_hand >= :qty`

### 3 · A retried request doesn't sell twice

**Know first**

- [Brandur: Implementing Stripe-like idempotency keys in Postgres](https://brandur.org/idempotency-keys)
- [AWS Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
- Unique constraints as the race-proof check: `ON CONFLICT` in [PostgreSQL: INSERT](https://www.postgresql.org/docs/current/sql-insert.html)

**Checklist**

- [ ] `Idempotency-Key` header on sale completion
- [ ] Stored response with a TTL (a Postgres table first)
- [ ] Same key and payload → stored response; same key, different payload → `409`
- [ ] Test: the same request sent twice in parallel writes one sale

### 4 · Pay, get change, print a receipt

**Know first**

- Rounding modes (`ROUND_HALF_UP` vs banker's rounding): [Python `decimal`](https://docs.python.org/3/library/decimal.html)
- Why sequences have gaps: [PostgreSQL: CREATE SEQUENCE](https://www.postgresql.org/docs/current/sql-createsequence.html), Notes section
- VAT included vs added, and line vs receipt rounding: the VAT chapter of the current Tax Code of Uzbekistan
- QR codes in Python: [`qrcode`](https://pypi.org/project/qrcode/)

**Checklist**

- [ ] Cash (tendered, change) and card (terminal reference)
- [ ] Split payment; completion requires `sum(payments) == total`
- [ ] VAT included or added, rate per product, rounding rule (ADR), snapshot on the line
- [ ] Manual discount with a maximum percent (manager approval comes in slice 9)
- [ ] Gapless receipt number per location: counter row with `with_for_update`; measure the cost
- [ ] Receipt as printer text, plus a link with a QR code
- [ ] Hold and resume a draft sale; hold expiry

### 5 · Open and close a shift

**Know first**

- Documents as aggregates with a state machine: Cosmic Python [ch. 7](https://www.cosmicpython.com/book/chapter_07_aggregate.html)
- Shift domain (opening float, cash in/out, X vs Z report): the shift and cash management pages in any POS vendor's help center (Loyverse, Square)
- Report queries: `GROUP BY` and `FILTER` in [PostgreSQL: Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html)

**Checklist**

- [ ] `Shift`: open with opening cash, close with counted cash
- [ ] Cash in and cash out
- [ ] Expected vs counted difference; X report (mid-shift) and Z report (close)
- [ ] A sale requires an open shift

### 6 · Refund, void, exchange

**Know first**

- Correcting with new documents instead of edits: [Square: Books, an immutable double-entry accounting database](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/)
- "Never more than sold" under concurrency: DDIA ch. 7, "Write skew and phantoms"
- Splitting money without losing tiyin: [Largest remainder method](https://en.wikipedia.org/wiki/Largest_remainder_method)

**Checklist**

- [ ] Refund against the original receipt: partial lines and quantities
- [ ] Never more than sold minus earlier refunds; parallel refund test
- [ ] Refund to the original payment method; back to stock or written off as damaged
- [ ] Void: cancel a draft, or reverse a completed sale within the same shift
- [ ] Exchange = a linked refund + a new sale; the difference is paid or refunded
- [ ] Receipt duplicate marked "DUPLICATE"

## Phase B: tenants, staff and catalog

| \#  | Slice                        | Trigger                                | Builds                                                                                                             | Stage |
|-----|------------------------------|----------------------------------------|--------------------------------------------------------------------------------------------------------------------|-------|
| 7   | A second shop joins          | A leak test shows shop B's sales       | `Tenant`, `Domain`, tenant middleware, `contextvars`, global filter, RLS `FORCE`                                   | 1     |
| 8   | Staff log in                 | Anyone can call any endpoint           | `User`, `Membership`, Argon2, Redis session + React back-office, JWT for the POS                                   | 1     |
| 9   | A cashier can't refund alone | Cashier refunds without a manager      | Permission codes (only existing ones), roles as data, permission dependency, location access, manager PIN approval | 1, 5  |
| 10  | The catalog grows            | 5,000 seeded products, search is slow  | Categories, variants, price lists, location prices, price history, barcode → SKU → trigram search, scale barcodes  | 2     |
| 11  | Stock moves between places   | A second location and a physical count | Adjustments, stock counts, transfers with in-transit stock, holds as reservations                                  | 3     |

### 7 · A second shop joins

**Know first**

- Tenancy models and RLS in practice: [AWS: Multi-tenant data isolation with PostgreSQL Row Level Security](https://aws.amazon.com/blogs/database/multi-tenant-data-isolation-with-postgresql-row-level-security/)
- [PostgreSQL: Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) (`ENABLE` vs `FORCE`)
- Global filter: SQLAlchemy [Session events](https://docs.sqlalchemy.org/en/20/orm/session_events.html), section "Adding global WHERE / ON criteria"
- Request-scoped state in async code: [Python `contextvars`](https://docs.python.org/3/library/contextvars.html)

**Checklist**

- [ ] `Tenant`, `Domain`, subdomain validation
- [ ] Tenant-resolving middleware; the tenant lives in `contextvars`
- [ ] Leak test first: shop B reads shop A's sales (it fails)
- [ ] SQLAlchemy global filter that fails closed when no tenant is set
- [ ] DB roles; RLS `ENABLE` + `FORCE`; RLS coverage test for every table
- [ ] `Location` (store or warehouse); tenant settings: currency, time zone, tax regime, receipt format
- [ ] Internal CLI to create a tenant as an idempotent command, run with a separate RLS-bypass role
- [ ] `404` for another tenant's or location's objects

### 8 · Staff log in

**Know first**

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) (Argon2id)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- JWT: [RFC 7519](https://datatracker.ietf.org/doc/html/rfc7519); [Auth0: Refresh token rotation](https://auth0.com/docs/secure/tokens/refresh-tokens/refresh-token-rotation)
- [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/); [react.dev: Learn](https://react.dev/learn); [TanStack Query](https://tanstack.com/query/latest); cookie sessions from a SPA: [OWASP CSRF Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

**Checklist**

- [ ] Global `User` (phone in E.164) + `Membership` per tenant
- [ ] Argon2 password hashing; auth written by hand, no library
- [ ] Back-office: Redis server-side session in an HttpOnly cookie; React + TypeScript app (Vite) with login and sale list pages, API client generated from OpenAPI
- [ ] POS: JWT access + refresh, rotation, reuse detection, tenant claim check
- [ ] API standards: one error format, `/api/v1/`, OpenAPI docs
- [ ] Middleware order: correlation ID → tenant → auth → error handler
- [ ] ADR: session vs JWT; access vs refresh token lifetimes; ASGI and blocking calls
- [ ] Invites; append-only audit log

### 9 · A cashier can't refund alone

**Know first**

- Deny by default, object-level checks, RBAC vs ABAC: [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- Step-up (re)authentication: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- A permission as an endpoint dependency: [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)

**Checklist**

- [ ] Permission codes in code, only for existing features: `sale.create`, `sale.refund`, `sale.void`, `sale.discount.manual`, `product.update_price`
- [ ] `Role` as tenant data; default roles seeded for every tenant
- [ ] Permission dependency per endpoint; location-level access
- [ ] Manager approval: request → manager PIN on the same terminal → single-use token bound to the operation and amount, valid 2 minutes
- [ ] PIN hashed with an attempt limit; audit of who requested, who approved and why
- [ ] Role × permission × endpoint matrix test
- [ ] `[later]` tenant-made roles with privilege escalation protection; ADR RBAC vs ABAC

### 10 · The catalog grows

**Know first**

- How B-tree indexes work: [Use The Index, Luke](https://use-the-index-luke.com/), chapters 1–2; trigram search: [pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html)
- Data models (relational vs document, EAV vs JSONB): DDIA ch. 2; [PostgreSQL: JSON types](https://www.postgresql.org/docs/current/datatype-json.html)
- Trees in SQL: [ltree](https://www.postgresql.org/docs/current/ltree.html)
- Barcodes: [GS1: How to calculate a check digit](https://www.gs1.org/services/how-calculate-check-digit-manually)

**Checklist**

- [ ] Seed 5,000 products and measure search before changing anything
- [ ] `Category` tree (ADR: adjacency list, materialized path, `ltree`), `Brand`
- [ ] `Product` + `ProductVariant` as the sellable SKU; attributes (ADR: EAV, JSONB, separate tables)
- [ ] Several barcodes per variant with a type; units; weighted quantity `Decimal(12, 3)`
- [ ] Scale barcode parsing and EAN-13 check digit; QR scans routed to barcode search
- [ ] `PriceList` + items: retail, wholesale, location prices, price history; price changes audited
- [ ] Search order: barcode → SKU → name (`pg_trgm`); barcode lookup under 10 ms
- [ ] Archiving: a sold product is never hard-deleted
- [ ] `[later]` bundles, kits, serial and batch tracking

### 11 · Stock moves between places

**Know first**

- Document state machines and approvals: Cosmic Python [ch. 7](https://www.cosmicpython.com/book/chapter_07_aggregate.html)
- Reservations as a race condition: DDIA ch. 7, "Write skew and phantoms" (materializing conflicts)
- Stock counting practice: [Cycle count](https://en.wikipedia.org/wiki/Cycle_count)

**Checklist**

- [ ] Adjustments with reasons; above a set amount they need approval
- [ ] Stock count session (full and cycle count), snapshot + deltas while selling, variance → approval → adjustments
- [ ] Transfer: request → approval → picking → shipped (in transit) → received; partial receipt and discrepancies
- [ ] `reserved` and `available`; held sales reserve stock with an expiry (the release job arrives in slice 18)
- [ ] Parallel reservations never exceed `available`
- [ ] Minimum stock and low-stock flag; movement history with filters
- [ ] `[later]` bins, put-away, picking routes, FEFO

## Phase C: production

This is where CI, Docker images and security stop being theory: something real is online.

| \#  | Slice                           | Trigger                      | Builds                                                                                                                                                  | Stage  |
|-----|---------------------------------|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| 12  | The app runs on a VPS           | Nothing is deployed anywhere | Multi-stage Dockerfile, Compose in prod, liveness/readiness; CI (lint, mypy, tests, migration check, image tagged by SHA) after the first broken deploy | 0, 21  |
| 13  | The app is safe on the internet | It is public                 | Rate limiting, CSRF, security headers, CSP, phone OTP, TOTP for owners                                                                                  | 1      |
| 14  | A production bug can be traced  | A bug you can't reproduce    | Structured logs, correlation ID, Sentry                                                                                                                 | 13, 20 |

### 12 · The app runs on a VPS

**Know first**

- [Docker: Multi-stage builds](https://docs.docker.com/build/building/multi-stage/); [FastAPI in containers](https://fastapi.tiangolo.com/deployment/docker/)
- Config, processes, dev/prod parity: [The Twelve-Factor App](https://12factor.net/)
- CI: [GitHub Actions docs](https://docs.github.com/en/actions); [Testcontainers for Python](https://testcontainers-python.readthedocs.io/)
- [Martin Fowler: The practical test pyramid](https://martinfowler.com/articles/practical-test-pyramid.html); TLS reverse proxy: [Caddy docs](https://caddyserver.com/docs/)

**Checklist**

- [ ] Multi-stage Dockerfile, non-root user, the app built as a wheel
- [ ] Production Compose: app, Postgres, Redis, reverse proxy with TLS
- [ ] Liveness and readiness endpoints; Compose healthchecks
- [ ] Migrations run as a separate step before the app starts
- [ ] Postgres backups and one tested restore
- [ ] CI after the first broken deploy: ruff, mypy, pytest with Testcontainers, Alembic migration check
- [ ] Docker image tagged by commit SHA; the deploy pulls that tag
- [ ] pre-commit hooks; `tests/README.md` with the test pyramid

### 13 · The app is safe on the internet

**Know first**

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- OWASP cheat sheets: [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [CSP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), [HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html), [MFA](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- TOTP: [RFC 6238](https://datatracker.ietf.org/doc/html/rfc6238)
- Rate limiter algorithms: Alex Xu, *System Design Interview* vol. 1, ch. 4 "Design a rate limiter"

**Checklist**

- [ ] Sliding-window rate limiting in Redis on login and OTP
- [ ] CSRF for cookie sessions; security headers; `Content-Security-Policy`; CORS with an explicit origin list
- [ ] SQL injection test with hostile input; parametrised queries only
- [ ] Phone OTP: hashed, TTL, attempt limit, cooldown, atomic check, enumeration protection
- [ ] TOTP 2FA for owners and managers
- [ ] Least privilege for DB roles and token scopes

### 14 · A production bug can be traced

**Know first**

- [structlog docs](https://www.structlog.org/); [Sentry for Python](https://docs.sentry.io/platforms/python/)
- Logs vs metrics vs traces: Sam Newman, *Building Microservices* 2nd ed., ch. 10 "From monitoring to observability"

**Checklist**

- [ ] structlog JSON logs with correlation ID, tenant and user; no personal data
- [ ] Correlation ID returned in a response header and shown on error pages
- [ ] Sentry for exceptions, release = commit SHA
- [ ] Runbook: from a user's report to the request's logs

## Phase D: load, performance and background work

Measure first, then fix. Cache and Celery come after the numbers that justify them. This phase comes before the business domain because the goal is a middle+ job: after slice 19, the original "job-ready" level is covered. Update your resume and start applying.

| \#  | Slice                                  | Trigger                                          | Builds                                                                                                            | Stage |
|-----|----------------------------------------|--------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------|
| 15  | 50 cashiers sell at once               | Locust shows errors or deadlocks                 | Deadlock fix with retries, pessimistic vs optimistic locking, isolation level lab, ACID walkthrough               | 5     |
| 15a | Seed data behaves like a real shop     | Random seed data has no patterns to measure or learn | Deterministic shop simulator: long-tail demand, seasonality, cashier behaviour, bulk history and live traffic | new   |
| 16  | Reports stay fast on 10M lines         | Seeded reports take seconds                      | `EXPLAIN ANALYZE`, indexes, N+1 counter, cursor pagination, monthly partitions, summary tables, `py-spy`/`memray` | 10    |
| 17  | Hot reads stop hitting Postgres        | Profiling shows repeated price and catalog reads | Redis cache-aside, invalidation, stampede protection, hit ratio metric                                            | 9     |
| 18  | Slow work leaves the request           | A 100,000-row import times out                   | RabbitMQ + Celery, after-commit dispatch, retries, DLQ, upsert import, beat for expiries                          | 9     |
| 19  | The database survives many connections | Pool exhaustion under load                       | PgBouncer, pool settings, full-text search in Latin, Cyrillic and Russian                                         | 10    |

### 15 · 50 cashiers sell at once

**Know first**

- Isolation levels and anomalies: DDIA ch. 7; [PostgreSQL: Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html); [Kleppmann: Hermitage](https://martin.kleppmann.com/2014/11/25/hermitage-testing-the-i-in-acid.html)
- MVCC and locks inside Postgres: Rogov, [PostgreSQL 14 Internals](https://postgrespro.com/community/books/internals) (free), Part I "Isolation and MVCC" and Part III "Locks"
- Talk: [Kleppmann, "Transactions: myths, surprises and opportunities"](https://martin.kleppmann.com/2015/09/26/transactions-at-strange-loop.html) (Strange Loop 2015, video on the page)
- [Locust quickstart](https://docs.locust.io/en/stable/quickstart.html)

**Checklist**

- [ ] Locust scenario: 50 cashiers selling overlapping products
- [ ] Cause a deadlock on purpose; fix with lock ordering and retry on deadlock
- [ ] Pessimistic (`with_for_update`) vs optimistic (version column): implement both, measure, keep one (ADR)
- [ ] Isolation lab: lost update, non-repeatable read and phantom at `READ COMMITTED` and `REPEATABLE READ`; the sale under `SERIALIZABLE` with retry
- [ ] ACID on the sale: savepoint when a payment adapter fails, constraints, what `COMMIT` waits for (WAL)
- [ ] Results in the README

### 15a · Seed data behaves like a real shop

Do this before slice 16. Every later measurement, report, forecast and experiment runs on what it produces.

**Know first**

- Time series patterns (trend, weekly and yearly seasonality): [Forecasting: Principles and Practice](https://otexts.com/fpp3/), ch. 2
- Counts and popularity: [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution), [Zipf's law](https://en.wikipedia.org/wiki/Zipf%27s_law)
- Reproducible randomness: [NumPy: Random Generator](https://numpy.org/doc/stable/reference/random/generator.html)
- Bulk loading: [PostgreSQL: Populating a database](https://www.postgresql.org/docs/current/populate.html)

**Checklist**

- [ ] Show the problem first: plot daily sales from the uniform random seed; there is no weekday pattern, no best-seller, nothing to forecast
- [ ] `sim/`: a generator driven by one seed, so the same seed gives the same shop
- [ ] Product popularity follows a long tail (a few fast movers, many slow ones); demand per product and day is a count, not a uniform number
- [ ] Weekday and hour-of-day profiles, a yearly season, a slow trend, a few holidays
- [ ] One very large tenant and several small ones
- [ ] Cashiers with behaviour: most are ordinary, one refunds and voids far too often (the planted case slice 54c must find)
- [ ] Two outputs from the same model: bulk history written with `COPY`, and live traffic sent through the API (the Locust scenario from slice 15 reuses it)
- [ ] A `sim/truth.json` that records what was planted, so later slices can check they found it
- [ ] ADR: synthetic generator vs mapping a public retail dataset (M5, Favorita) into the schema
- [ ] Grows with the domain: promotion lift at slice 21, returning customers and churn at slice 22, stock-outs and lead times at slice 20, an A/B effect at slice 54b

### 16 · Reports stay fast on 10M lines

**Know first**

- Storage engines and indexes: DDIA ch. 3; [Use The Index, Luke](https://use-the-index-luke.com/)
- [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [Indexes](https://www.postgresql.org/docs/current/indexes.html), [Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html), [Window functions](https://www.postgresql.org/docs/current/tutorial-window.html)
- N+1 and eager loading: [SQLAlchemy: Relationship loading techniques](https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html)
- Profilers: [py-spy](https://github.com/benfred/py-spy), [memray](https://github.com/bloomberg/memray)

**Checklist**

- [ ] Seed 10M+ sale lines with the slice 15a simulator, one very large tenant
- [ ] `EXPLAIN (ANALYZE, BUFFERS)` and `pg_stat_statements`; composite, partial, covering, BRIN and GIN indexes
- [ ] SQL lab: joins, `EXISTS`, window functions, `FILTER`; one report written three ways
- [ ] Query counter in tests for N+1; `selectinload` / `joinedload`; lazy loading set to `raise`
- [ ] Offset vs cursor pagination measured at page 10,000; filter and sort whitelist
- [ ] Monthly partitions for sales; summary tables or materialized views (ADR on denormalization)
- [ ] `py-spy` and `memray`: find one planted bottleneck and one leak
- [ ] `[later]` read replica and replication lag

### 17 · Hot reads stop hitting Postgres

**Know first**

- [AWS Builders' Library: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/)
- Cache-aside vs write-through, stampede, eviction (LRU, LFU): the Redis docs on caching and key eviction

**Checklist**

- [ ] Measure first: which reads repeat (catalog, prices, domains)
- [ ] Redis cache-aside with TTL and tenant prefix; invalidation on write (ADR vs write-through)
- [ ] Hit/miss ratio metric
- [ ] Stampede protection, eviction policy, warm-up after deploy, one tenant's hot price list
- [ ] Before/after numbers in the README

### 18 · Slow work leaves the request

**Know first**

- Message queues vs logs, at-least-once delivery: DDIA ch. 11, "Transmitting event streams"
- Celery [Tasks](https://docs.celeryq.dev/en/stable/userguide/tasks.html) (retries, `acks_late`) and [Periodic tasks](https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html); RabbitMQ [Acknowledgements](https://www.rabbitmq.com/docs/confirms) and [Dead letter exchanges](https://www.rabbitmq.com/docs/dlx)
- [AWS: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- Enqueue after commit: [Brandur: Transactionally staged job drains](https://brandur.org/job-drain); locks: [Kleppmann: How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)

**Checklist**

- [ ] RabbitMQ + Celery worker and beat in Compose; sync SQLAlchemy session for workers (ADR vs arq, taskiq)
- [ ] Tasks carry `tenant_id` and are sent only after commit by the Unit of Work
- [ ] Retries with backoff and jitter, `acks_late`, idempotent tasks, separate queues, prefetch as backpressure, DLQ for poison messages
- [ ] Async product import (CSV/Excel) with progress, error report and upsert (`ON CONFLICT`)
- [ ] Bulk price update
- [ ] Beat jobs: release expired reservations, low-stock check
- [ ] OTP and invite sending moved into tasks
- [ ] Redis distributed lock for single-run jobs (ADR: why stock uses DB locks)
- [ ] `[later]` import progress over SSE; remote approval over WebSocket

### 19 · The database survives many connections

**Know first**

- [PgBouncer: Features and pooling modes](https://www.pgbouncer.org/features.html)
- [SQLAlchemy: Connection pooling](https://docs.sqlalchemy.org/en/20/core/pooling.html)
- [PostgreSQL: Full text search](https://www.postgresql.org/docs/current/textsearch.html)

**Checklist**

- [ ] Load until the pool runs out and record what breaks
- [ ] SQLAlchemy pool size, overflow and timeout tuned
- [ ] PgBouncer in transaction mode; `SET LOCAL` for the tenant; asyncpg prepared statement fix
- [ ] Full-text search: `tsvector` + `pg_trgm`, Uzbek Latin and Cyrillic, Russian, transliteration
- [ ] ADR: one very large tenant as a hotspot

## Phase E: business domain

| \#  | Slice                          | Trigger                                                      | Builds                                                                                                                    | Stage |
|-----|--------------------------------|--------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|-------|
| 20  | Goods arrive from suppliers    | Stock only enters through adjustments; cost is typed by hand | Suppliers, PO state machine, amount-based approval, goods receipt, WAC, supplier returns, payables ledger                 | 4     |
| 21  | Promotions apply automatically | Discount `if`s pile up in the sale service                   | Pure pricing engine, price resolution order, Buy X Get Y, happy hour, stacking, coupons, promo limits, `hypothesis` tests | 6     |
| 22  | Regular customers earn and owe | Customers ask for points and credit                          | `Customer`, groups, points ledger, store credit, credit limit with account lock                                           | 7     |
| 23  | The owner sees profit          | "How much did we earn?" has no answer                        | Payment ledger, expenses, COGS from snapshots, gross profit, AR/AP aging                                                  | 8     |
| 24  | A new cashier is hired         | Memberships are created by hand                              | `Employee`, hiring flow that creates a membership                                                                         | 11    |

### 20 · Goods arrive from suppliers

**Know first**

- Inventory costing (WAC vs FIFO), COGS: [AccountingCoach: Inventory and cost of goods sold](https://www.accountingcoach.com/inventory-and-cost-of-goods-sold/explanation)
- Payables as a ledger: [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i)
- Procure-to-pay flow and three-way matching (PO, receipt, invoice): any ERP procurement guide

**Checklist**

- [ ] `Supplier` with contacts and payment terms
- [ ] PO states `draft → pending_approval → approved → sent → partially_received → received → closed / cancelled`
- [ ] Approval by amount (`purchase.approve`)
- [ ] Goods receipt: partial, short and excess goods, batches and expiry dates, stock movements
- [ ] Weighted average cost recalculated on receipt with a lock for parallel receipts (ADR: WAC vs FIFO); sales now snapshot real cost
- [ ] Returns to supplier
- [ ] Payables ledger: invoice from receipt, partial payments, balance
- [ ] `[later]` purchase requests from reorder level, supplier performance, landed cost

### 21 · Promotions apply automatically

**Know first**

- [Refactoring.Guru: Strategy pattern](https://refactoring.guru/design-patterns/strategy)
- Pure core, effects at the edges: Gary Bernhardt, ["Boundaries" talk](https://www.destroyallsoftware.com/talks/boundaries)
- Property-based testing: [Hypothesis docs](https://hypothesis.readthedocs.io/)
- [Largest remainder method](https://en.wikipedia.org/wiki/Largest_remainder_method)

**Checklist**

- [ ] Pricing engine as a pure function: cart + rules in, prices out, no DB queries inside
- [ ] Price resolution order (ADR): customer price → location → customer group → retail
- [ ] `Promotion` conditions (products, category, brand, location, group, minimum, dates, weekdays, time) and benefits (percent, fixed, fixed price, free item)
- [ ] Buy X Get Y; happy hour in the tenant's time zone
- [ ] Stacking rules with a deterministic result
- [ ] Coupons and promo codes; limits with atomic `UPDATE ... WHERE used < limit`, returned on void
- [ ] Receipt discount allocated across lines (largest remainder)
- [ ] Applied promotions snapshotted on lines; `hypothesis` property tests

### 22 · Regular customers earn and owe

**Know first**

- Credit limit as write skew: DDIA ch. 7, "Write skew and phantoms"
- Points and store credit as liabilities in a ledger: [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i)

**Checklist**

- [ ] `Customer` (phone unique per tenant), groups, purchase history; attach to a sale
- [ ] Points ledger: earn, spend, expire, reversed on refund
- [ ] Store credit ledger: top-up, POS payment method, refunds to balance
- [ ] Customer credit with a limit; the account row is locked so two terminals can't exceed it
- [ ] Debt repayment; customer statement
- [ ] `[later]` cashback, birthday promotions, automatic points expiry

### 23 · The owner sees profit

**Know first**

- Debits, credits, AR and AP: [AccountingCoach: Debits and credits](https://www.accountingcoach.com/debits-and-credits/explanation)
- [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i)
- [PostgreSQL: Window functions](https://www.postgresql.org/docs/current/tutorial-window.html) for aging buckets

**Checklist**

- [ ] Payment transaction ledger: sales, refunds, supplier and customer payments, expenses
- [ ] Cash balance per location and shift
- [ ] Expenses with categories
- [ ] Revenue, COGS from sale snapshots, gross profit by period and location
- [ ] AR and AP aging: 0–30, 31–60, 61–90, 90+ days
- [ ] `[later]` cash flow report

### 24 · A new cashier is hired

**Know first**

- Side effects across modules (hired → membership): Cosmic Python [ch. 8](https://www.cosmicpython.com/book/chapter_08_events_and_message_bus.html)

**Checklist**

- [ ] `Employee` linked to `User` and `Membership`, with position and location
- [ ] Hiring state machine `candidate → interview → offer → hired`; on `hired`, a membership and role are created
- [ ] `[later]` schedules, attendance, cashier KPIs

## Phase F: offline POS and events

| \#  | Slice                                    | Trigger                                            | Builds                                                                                                         | Stage |
|-----|------------------------------------------|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------|-------|
| 25  | A store keeps selling without internet   | The connection drops in a store                    | React + TS PWA, device registration, catalog snapshot and incremental sync, client UUID sales, conflict report | 12    |
| 26  | Modules stop reaching into each other    | Cross-module imports and JOINs block a clean split | `import-linter`, removing cross-module JOINs and FKs                                                           | 13    |
| 27  | Side effects after a sale are never lost | Receipts and notifications fail or slow the sale   | Transactional outbox, relay, event envelope and versions, inbox pattern, Kafka (RFC: Kafka vs RabbitMQ)        | 13    |

### 25 · A store keeps selling without internet

**Know first**

- [Ink & Switch: Local-first software](https://www.inkandswitch.com/local-first/)
- MDN: [Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps), [IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)
- [react.dev: Learn](https://react.dev/learn); [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- Clocks and conflicts: DDIA ch. 8 "Unreliable clocks"; DDIA ch. 5 "Handling write conflicts"

**Checklist**

- [ ] ADR: PWA + IndexedDB vs a small desktop app with SQLite
- [ ] React + TypeScript PWA with a service worker in `pos-terminal/`
- [ ] Device registration bound to a location, with device credentials
- [ ] Snapshot of catalog, prices, promotions and customers; incremental sync with `updated_since` and tombstones
- [ ] Offline sales with a client UUID; receipt numbers with a device prefix
- [ ] Pricing on the client: rules shared as data (ADR); offline policy for duration, amount, refunds and credit
- [ ] Client outbox, batch upload, retries; server idempotency and out-of-order batches in `modules/sync`
- [ ] Conflicts: negative stock, changed price, promo and credit limits, deleted product → conflict report
- [ ] Device time and server time stored separately; tests for network loss and duplicates

### 26 · Modules stop reaching into each other

**Know first**

- Coupling and abstractions: Cosmic Python [ch. 3](https://www.cosmicpython.com/book/chapter_03_abstractions.html)
- Bounded contexts: Vlad Khononov, *Learning Domain-Driven Design*, ch. 3
- [import-linter docs](https://import-linter.readthedocs.io/)

**Checklist**

- [ ] `import-linter` contracts for every module
- [ ] Modules call each other only through service interfaces
- [ ] Cross-module JOINs and FKs removed toward parts that will be extracted

### 27 · Side effects after a sale are never lost

**Know first**

- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html), [Idempotent consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html); Chris Richardson, *Microservices Patterns*, ch. 3
- [Jay Kreps: The Log](https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying); DDIA ch. 11
- Event versioning and compatibility: DDIA ch. 4 "Encoding and evolution"
- Events between services in Python: Cosmic Python [ch. 11](https://www.cosmicpython.com/book/chapter_11_external_events.html)

**Checklist**

- [ ] RFC: Kafka vs RabbitMQ for domain events
- [ ] Outbox table written in the sale transaction; relay with `FOR UPDATE SKIP LOCKED`
- [ ] Envelope: `event_id`, `type`, `version`, `tenant_id`, `occurred_at`, `correlation_id`, `payload`
- [ ] Events: `sale.completed.v1`, `sale.refunded.v1`, `stock.changed.v1`, `stock.low.v1`, `customer.created.v1`
- [ ] Kafka (KRaft) in Compose, partitioned by `tenant_id`
- [ ] Inbox pattern for consumers; ADR on delivery semantics and the sync vs async boundary
- [ ] Versioning rules: optional fields vs a new version with parallel consumers
- [ ] CI builds several images

## Phase G: services

Each extraction needs its reason written in an ADR and the original "Conditions for extracting a microservice" met.

| \#  | Slice                                     | Trigger                                              | Builds                                                                                                                        | Stage |
|-----|-------------------------------------------|------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-------|
| 28  | A failing provider doesn't stop sales     | A fake payment provider times out and blocks the POS | Adapters with fakes, timeouts, circuit breaker, bulkhead, outbound webhooks                                                   | 19    |
| 29  | Messages go out reliably                  | SMS outages and channel logic crowd the core         | Notification service: templates, message states, delay retries, DLQ replay, preferences                                       | 14    |
| 30  | New tenants sign up without a developer   | Tenants are created with a CLI                       | Platform and Billing (Django + DRF): tenant registry, provisioning saga, plans, entitlements, Payme/Click, JWKS impersonation | 15    |
| 31  | Dashboards don't slow sales               | Reports compete with sales on one database           | Analytics service: Kafka consumer, idempotent projections, replay, Pact tests                                                 | 16    |
| 32  | Customers order online                    | A tenant wants a web shop                            | Storefront API, server cart, checkout, reservation TTL, payment webhook, order state machine, oversell test                   | 17    |
| 33  | Orders are delivered with live tracking   | Orders exist, couriers don't                         | Delivery service: zones, quotes, dispatch, atomic acceptance, WebSocket tracking, failure saga                                | 18    |
| 34  | One sale is followed across services      | Debugging a saga across logs is guesswork            | OpenTelemetry, Prometheus, Grafana, Loki, SLOs, alerts with runbooks, chaos and postmortems                                   | 20    |
| 35  | Deploys stop being manual                 | Compose deploy of many services by hand              | Kubernetes, Helm, ingress, secrets, HPA/KEDA, zero-downtime migrations, CD staging → prod, restore test                       | 21    |
| 35a | The platform runs in a real cloud account | The environment can't be recreated from scratch; everything is self-hosted | Terraform or OpenTofu, network, IAM, managed Postgres, object storage, OIDC from CI, budget alert | 21    |
| 36  | Audit records can't be tampered with      | The monolith can edit its own audit log              | Audit service (Django + DRF): append-only, hash chain, read-only React admin                                                  | 22    |
| 37  | Large files skip the monolith             | Product images go through the API                    | Media service: presigned uploads to MinIO, thumbnails, orphan cleanup                                                         | 23    |
| 38  | Suppliers confirm POs themselves          | POs are confirmed by phone                           | Supplier portal (Django + DRF API, React UI): cross-tenant identity, ASN, commands to the core                                | 24    |
| 39  | Marketplace stock and prices stay in sync | Manual updates on the marketplace oversell           | Marketplace sync: stock and price push, order import, rate limits, conflict report                                            | 25    |

### 28 · A failing provider doesn't stop sales

**Know first**

- Michael Nygard, *Release It!* 2nd ed., ch. 4 "Stability antipatterns" and ch. 5 "Stability patterns"
- [Martin Fowler: CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html); ports and adapters: Cosmic Python [ch. 3](https://www.cosmicpython.com/book/chapter_03_abstractions.html)
- [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)

**Checklist**

- [ ] Ports `PaymentProvider`, `FiscalProvider`, `SmsProvider`, `ReceiptPrinter` in `modules/integrations`, each with a fake
- [ ] Timeouts, retries with jitter, circuit breaker, bulkhead per provider
- [ ] Graceful degradation: card shows as unavailable, cash still works
- [ ] Outbound webhooks to tenants: signature, retries, delivery log, SSRF check
- [ ] `[later]` card and QR terminals, fiscal adapter, ESC/POS printer, scales, 1C export

### 29 · Messages go out reliably

**Know first**

- Commands vs events: Cosmic Python [ch. 10](https://www.cosmicpython.com/book/chapter_10_commands.html)
- [RabbitMQ: Reliability guide](https://www.rabbitmq.com/docs/reliability), [Dead letter exchanges](https://www.rabbitmq.com/docs/dlx)
- When and how to split a service: Sam Newman, *Building Microservices* 2nd ed., ch. 3 "Splitting the monolith"

**Checklist**

- [ ] `services/notification`: RabbitMQ worker + FastAPI for health and status; own Postgres
- [ ] Command `notification.send.v1` with `message_id` as the idempotency key
- [ ] SMS, Telegram and email adapters with fakes
- [ ] Templates per tenant, locales uz-Latn, uz-Cyrl, ru; rendered text stored as a snapshot
- [ ] Message state machine `queued → sending → sent → delivered / failed`; provider callbacks
- [ ] Delayed retries through TTL + dead-letter exchange; DLQ with a replay tool
- [ ] Priority queues; per-provider rate limits
- [ ] Recipient preferences and opt-out; masked phones in logs
- [ ] OTP, invites and e-receipts moved out of the core

### 30 · New tenants sign up without a developer

**Know first**

- [Django tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/), [Django admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/), [DRF quickstart](https://www.django-rest-framework.org/tutorial/quickstart/)
- Moving data ownership: [Martin Fowler: Strangler fig](https://martinfowler.com/bliki/StranglerFigApplication.html); Sam Newman, *Monolith to Microservices*, ch. 3–4
- Sagas: [microservices.io: Saga](https://microservices.io/patterns/data/saga.html); *Microservices Patterns* ch. 4
- JWKS: [RFC 7517](https://datatracker.ietf.org/doc/html/rfc7517)

**Checklist**

- [ ] `services/platform`: Django, DRF, own Postgres, pytest-django, factory_boy, Celery
- [ ] Staff admin API in DRF and a React staff-admin app on its own host; staff groups and permissions; mandatory TOTP
- [ ] Tenant, Domain and plans owned here; the monolith keeps a replica fed by `tenant.*` events (strangler fig)
- [ ] Idempotent replica consumer with a version check; `provisioning` page
- [ ] Provisioning saga with timeouts and compensation; `tenant.provisioned.v1`
- [ ] Plans, subscriptions, invoices, payments; tenant states `trial → active → past_due → suspended → cancelled`
- [ ] Entitlements sent by event and checked locally in the monolith
- [ ] Payme/Click webhooks; beat for invoices, reminders and suspension; reconciliation
- [ ] Impersonation tokens verified through JWKS; service tokens
- [ ] ADR: DRF vs FastAPI, Django ORM vs SQLAlchemy

### 31 · Dashboards don't slow sales

**Know first**

- [Martin Fowler: CQRS](https://martinfowler.com/bliki/CQRS.html); Cosmic Python [ch. 12](https://www.cosmicpython.com/book/chapter_12_cqrs.html)
- Consumers, offsets, replay: [Kafka documentation: Design](https://kafka.apache.org/documentation/#design)
- Column-oriented storage: DDIA ch. 3
- Contract tests: [Pact docs](https://docs.pact.io/)

**Checklist**

- [ ] `services/analytics`: FastAPI, own Postgres, Alembic
- [ ] Kafka consumer, offset committed after the write, replay from the start
- [ ] Idempotent projections by `event_id`; late events; refunds correcting figures
- [ ] JWT through JWKS; Pact contract tests
- [ ] Dashboard: today's revenue, profit, receipts, average receipt, share of returns
- [ ] Sales by location, cashier, category and hour; top customers; dead stock; turnover; ABC
- [ ] Runs beside the monolith's reports until the numbers match, then takes over
- [ ] `[later]` ClickHouse

### 32 · Customers order online

**Know first**

- Public API design and versioning: [Microsoft REST API guidelines](https://github.com/microsoft/api-guidelines)
- MDN: [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching), [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS)
- Webhook signatures and replay protection: [Stripe webhooks docs](https://docs.stripe.com/webhooks) as a model; then the official Payme and Click docs

**Checklist**

- [ ] Storefront API `/api/storefront/v1/`: published products, selling price, availability bands
- [ ] `is_online` flag, online price list, visible locations
- [ ] Facets, full-text search, cursor pagination, `ETag` and Redis caching
- [ ] Customer OTP login linked to `Customer`; guest checkout; address book
- [ ] Server cart merged on login; prices recalculated by the pricing engine
- [ ] Checkout re-confirms changed prices; order with `Idempotency-Key`, reservation with TTL, snapshots
- [ ] Payme/Click payment and webhook; unpaid orders expire
- [ ] Order state machine, fulfilling location, picking and packing, pick up in store
- [ ] POS + online last-item oversell test
- [ ] Cancellation and online returns; `order.ready_for_delivery.v1`

### 33 · Orders are delivered with live tracking

**Know first**

- [PostGIS workshop](https://postgis.net/workshops/postgis-intro/)
- [FastAPI: WebSockets](https://fastapi.tiangolo.com/advanced/websockets/); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- Choreography vs orchestration: *Building Microservices* 2nd ed., ch. 6 "Workflow"
- [Playwright for Python](https://playwright.dev/python/docs/intro)

**Checklist**

- [ ] `services/delivery`: FastAPI, PostGIS, Redis; courier React PWA with OTP and device binding
- [ ] Zones as polygons; quote with an ID, TTL and snapshot
- [ ] Delivery created from `order.ready_for_delivery.v1`; nearest courier; offer with timeout
- [ ] Atomic acceptance test: two couriers, one winner
- [ ] Delivery state machine; positions in Redis GEO; WebSocket tracking with pub/sub
- [ ] Courier goes offline → reassignment
- [ ] Handover OTP; courier cash ledger; `courier_cash.handed_over.v1`
- [ ] Failure saga by choreography: refund and stock return; ADR vs orchestration
- [ ] Pact tests; Playwright end-to-end test

### 34 · One sale is followed across services

**Know first**

- Google SRE book: [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/), [Service level objectives](https://sre.google/sre-book/service-level-objectives/), [Postmortem culture](https://sre.google/sre-book/postmortem-culture/)
- [SRE workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- OpenTelemetry: [Concepts](https://opentelemetry.io/docs/concepts/), [Python](https://opentelemetry.io/docs/languages/python/)

**Checklist**

- [ ] OpenTelemetry across FastAPI, Django, SQLAlchemy, httpx, Celery, Kafka, RabbitMQ
- [ ] Prometheus RED and business metrics, outbox backlog, consumer lag, DLQ size
- [ ] Loki for logs; Grafana dashboard per service
- [ ] SLIs and SLOs for sale completion; error budget
- [ ] Symptom-based alerts with runbooks; synthetic checks
- [ ] Chaos experiments with postmortems

### 35 · Deploys stop being manual

**Know first**

- [Kubernetes concepts](https://kubernetes.io/docs/concepts/); [Helm quickstart](https://helm.sh/docs/intro/quickstart/); book: *Kubernetes: Up and Running*, 3rd ed.
- Martin Fowler: [Blue-green deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html), [Canary release](https://martinfowler.com/bliki/CanaryRelease.html), [Parallel change](https://martinfowler.com/bliki/ParallelChange.html) (expand/contract)

**Checklist**

- [ ] k3d/kind; one Helm chart per service on a shared library chart
- [ ] ADR: stateful dependencies with operators or managed services
- [ ] Wildcard ingress, cert-manager, host routing; network policies
- [ ] Secrets and their rotation; resource limits; probes; migration Jobs
- [ ] ADR: rolling, blue-green, canary; a rehearsed rollback; expand/contract migrations
- [ ] HPA and KEDA; leader election for beat and the outbox relay
- [ ] CD: build only changed services, staging → approval → production
- [ ] Backup and restore proven on a fresh cluster
- [ ] List every single point of failure (Postgres, Redis, RabbitMQ, Kafka, ingress) and what happens when each dies
- [ ] `[later]` ArgoCD; a rehearsed Postgres failover (infrastructure as code is slice 35a)

### 35a · The platform runs in a real cloud account

Can be done any time after slice 12 with the Compose deploy; repeat the compute part for Kubernetes after slice 35.

**Know first**

- [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) or [OpenTofu docs](https://opentofu.org/docs/): providers, state, plan and apply
- Identity and least privilege in the cloud you choose: its IAM overview and "best practices" page
- Networks: public vs private subnets, security groups, NAT; the provider's VPC getting-started guide
- Short-lived credentials from CI: OpenID Connect in the [GitHub Actions docs](https://docs.github.com/en/actions)

**Checklist**

- [ ] ADR: which cloud (AWS or GCP) and why; what stays self-hosted
- [ ] A budget alert before anything else; a monthly cost line in the README
- [ ] Infrastructure as code: network, a VM or cluster, managed Postgres, object storage, container registry; remote state with locking
- [ ] Postgres moves to the managed service: private network only, automated backups, one point-in-time restore
- [ ] MinIO is replaced by the provider's object storage through the same S3 API; only configuration changes
- [ ] IAM: one role per workload, no wildcard permissions, no long-lived keys in CI (OIDC)
- [ ] `apply` from an empty account brings staging up; `destroy` removes everything
- [ ] A mapping table in `docs/notes/cloud.md`: every self-hosted part and its managed equivalent on AWS, GCP and Azure
- [ ] `[later]` a second environment from the same modules; a read replica and a failover drill

### 36 · Audit records can't be tampered with

**Know first**

- [Hash chain](https://en.wikipedia.org/wiki/Hash_chain); paper: Crosby and Wallach, "Efficient Data Structures for Tamper-Evident Logging" (USENIX Security 2009)
- [PostgreSQL: Privileges](https://www.postgresql.org/docs/current/ddl-priv.html)

**Checklist**

- [ ] `services/audit`: Django + DRF, own Postgres, consumes `audit.recorded.v1`
- [ ] Append-only storage: a DB role without `UPDATE` or `DELETE`
- [ ] Per-tenant hash chain and a verification job
- [ ] Search API with django-filter; read-only screens in the React staff-admin app
- [ ] Core, Platform and Delivery publish audit events through their outbox

### 37 · Large files skip the monolith

**Know first**

- [AWS S3: Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) (MinIO uses the same API)
- [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html)
- [Pillow docs](https://pillow.readthedocs.io/); CPU work off the event loop: *Fluent Python* 2nd ed., ch. 19 "Concurrency models in Python"

**Checklist**

- [ ] `services/media`: FastAPI + worker, own Postgres, MinIO
- [ ] Presigned upload → confirm → `media.asset.ready.v1`
- [ ] Content sniffing rejects fake extensions; size limits
- [ ] Thumbnails, WebP, EXIF stripping in a process pool
- [ ] Orphan cleanup job; quotas from entitlements

### 38 · Suppliers confirm POs themselves

**Know first**

- [Django: User authentication](https://docs.djangoproject.com/en/stable/topics/auth/)
- Sending commands to another service: Cosmic Python [ch. 10](https://www.cosmicpython.com/book/chapter_10_commands.html) and [ch. 11](https://www.cosmicpython.com/book/chapter_11_external_events.html)

**Checklist**

- [ ] `services/supplier-portal`: Django + DRF API with a React UI, own Postgres, own identity
- [ ] Supplier users linked to several tenants
- [ ] PO replica from `purchase_order.*` events
- [ ] PO confirmation, ASN and invoices sent as commands to the core with `Idempotency-Key`
- [ ] ERP API for suppliers
- [ ] Cross-tenant isolation matrix tests

### 39 · Marketplace stock and prices stay in sync

**Know first**

- Working against flaky, rate-limited APIs: *Release It!* ch. 5; [AWS: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- Eventual consistency and reconciliation: DDIA ch. 12, "Aiming for correctness"
- The marketplace's official seller API docs (e.g. Uzum Market)

**Checklist**

- [ ] `services/marketplace-sync`: FastAPI + worker, own Postgres, Redis
- [ ] Connections with encrypted credentials; SKU mapping
- [ ] Stock and price push from `stock.changed` and `price_list.changed`
- [ ] Order import as commands to the core, without duplicates
- [ ] Rate limits and circuit breaker; a fake marketplace with 30% errors
- [ ] Conflict report for oversells

## Phase H: ERP

All of it lives in the monolith, because every journal entry must share a transaction with the document that created it.

| \#  | Slice                               | Trigger                                               | Builds                                                                             | Stage |
|-----|-------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------------|-------|
| 40  | The accountant closes a month       | Profit is computed from documents, not a ledger       | Chart of accounts, posting rules, periods, trial balance, P&L, bank reconciliation | 26    |
| 41  | Customers pay in installments       | Big-ticket items need payment plans                   | Installment contracts, schedules, penalties, gift cards, liability ledgers         | 27    |
| 42  | The shop assembles its own products | Kits are assembled outside the system                 | BOM, work orders, WIP, product cost                                                | 28    |
| 43  | The system suggests what to buy     | Stock-outs on fast movers                             | Baseline forecast, reorder point, suggested POs and transfers                      | 29    |
| 44  | Approvals become configurable       | The third document type copies the same approval code | Generic state machines, configurable approvals, numbering; old modules migrated    | 30    |
| 45  | Salaries are calculated             | Payroll is done in a spreadsheet                      | Attendance, compensation, payroll runs, payslips, payroll entries                  | 31    |
| 46  | Documents render from templates     | Invoices and statements are hand-made                 | Templates, PDF, report engine, scheduled reports, three locales                    | 32    |
| 47  | One tenant runs several companies   | A tenant has two legal entities                       | Companies, intercompany transfers, consolidation                                   | 33    |

### 40 · The accountant closes a month

**Know first**

- [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i); [Square: Books](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/)
- [AccountingCoach: Debits and credits](https://www.accountingcoach.com/debits-and-credits/explanation), then its sections on the trial balance and financial statements
- Constraint triggers for debit = credit: [PostgreSQL: CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html)

**Checklist**

- [ ] `modules/accounting`: chart of accounts per tenant
- [ ] Posting rules: every document writes balanced journal entries in its own transaction
- [ ] Debit = credit enforced by a deferred constraint trigger; mistakes fixed by reversing entries
- [ ] Periods and closing; a closed period rejects writes even from raw SQL
- [ ] Trial balance, P&L, balance sheet; P&L matches the slice 23 gross profit
- [ ] Multi-currency; bank reconciliation
- [ ] Every sub-ledger reconciles to the GL

### 41 · Customers pay in installments

**Know first**

- Payment schedules: [Investopedia: Amortization](https://www.investopedia.com/terms/a/amortization.asp)
- Gift cards as deferred (unearned) revenue; current consumer credit rules in Uzbekistan

**Checklist**

- [ ] `modules/credit`: installment contract, schedule, down payment
- [ ] Repayments, overdue state, penalties; `installment.overdue.v1`
- [ ] Gift cards as liabilities; parallel redemption test
- [ ] Customer statement, credit ledger and GL agree at every step

### 42 · The shop assembles its own products

**Know first**

- [Bill of materials](https://en.wikipedia.org/wiki/Bill_of_materials); multi-level BOMs with [PostgreSQL: recursive WITH queries](https://www.postgresql.org/docs/current/queries-with.html)
- Cost accounting basics: job costing, WIP, overhead allocation

**Checklist**

- [ ] `modules/production`: multi-level BOM
- [ ] Work order states; component consumption, WIP, finished stock
- [ ] Product cost = materials + overhead, posted to the GL; stock reconciliation still passes

### 43 · The system suggests what to buy

**Know first**

- Hyndman and Athanasopoulos, [Forecasting: Principles and Practice](https://otexts.com/fpp3/) (free), ch. 5 "The forecaster's toolbox" and ch. 8 "Exponential smoothing"
- [Reorder point](https://en.wikipedia.org/wiki/Reorder_point), [Safety stock](https://en.wikipedia.org/wiki/Safety_stock)

**Checklist**

- [ ] `modules/planning`: demand history from sales
- [ ] Baseline forecast (exponential smoothing); reorder point and safety stock
- [ ] Suggested POs and transfers as drafts; never buys what is already on order
- [ ] `replenishment.suggested.v1`

### 44 · Approvals become configurable

**Know first**

- [Workflow Patterns](http://www.workflowpatterns.com/)
- Extracting a framework from three copies: Martin Fowler, *Refactoring* 2nd ed., ch. 2 "Principles in refactoring"
- [python-statemachine](https://python-statemachine.readthedocs.io/) as a reference design

**Checklist**

- [ ] `modules/workflow`: a generic state machine framework
- [ ] Approval steps a tenant configures (for example by amount) without a deploy
- [ ] Document numbering service
- [ ] Sales, POs, transfers and adjustments migrated onto it; every old test still passes

### 45 · Salaries are calculated

**Know first**

- Gross-to-net payroll, employer contributions and income tax: the current Labour Code and Tax Code of Uzbekistan
- Values that change over time (effective-dated salary): Martin Fowler's "Effectivity" and "Temporal property" patterns
- Deterministic calculations: [Hypothesis docs](https://hypothesis.readthedocs.io/)

**Checklist**

- [ ] `modules/payroll`: attendance and leave; salary, hourly, commission and overtime
- [ ] Payroll run, payslips, bank file
- [ ] Payroll journal entries; rerunning gives identical results; `hypothesis` tests

### 46 · Documents render from templates

**Know first**

- [WeasyPrint docs](https://doc.courtbouillon.org/weasyprint/stable/); [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/)
- Locales and number formats: [Babel](https://babel.pocoo.org/)
- Streaming large exports with generators: *Fluent Python* 2nd ed., ch. 17 "Iterators, generators, and classic coroutines"

**Checklist**

- [ ] `modules/reporting`, `modules/documents`: templates a tenant can customise
- [ ] PDF rendering (ADR on the library) for invoices, payslips and statements in uz-Latn, uz-Cyrl and ru
- [ ] Report engine with scheduled reports, streamed exports and Telegram delivery

### 47 · One tenant runs several companies

**Know first**

- Consolidation and intercompany eliminations: any IFRS 10 summary from a major audit firm

**Checklist**

- [ ] Legal entities inside a tenant
- [ ] Intercompany transfers with matching entries on both sides
- [ ] Consolidated report with eliminations; each company's trial balance still balances

## Phase I: data and ML

The platform never writes to the core database; results return as events or as commands to the internal API. Every model must beat a baseline. Slices 48, 52 and 54 are split into lettered slices so that each one still brings one flow and one new technology; the numbers of the other slices are unchanged.

| \#  | Slice                                        | Trigger                                                         | Builds                                                                                           | Stage |
|-----|----------------------------------------------|-----------------------------------------------------------------|--------------------------------------------------------------------------------------------------|-------|
| 48a | Every event is kept and can be queried       | Analytics read models can't answer a new question               | MinIO, Parquet, Kafka → Bronze, deduplicated Silver, DuckDB                                      | 34    |
| 48b | Any day can be rebuilt                       | A rerun leaves duplicate or half-written files                  | Iceberg tables, Airflow, idempotent partitions, backfill from a replica                          | 34    |
| 48c | Dimensions change and the lake notices       | A renamed product is invisible in the lake                      | Debezium CDC for dimension tables, replication slot monitoring                                   | 34    |
| 49  | Revenue in the warehouse equals the ledger   | Ad-hoc queries disagree with each other                         | Star schema, SCD Type 2, dbt models and tests, reconciliation, one managed warehouse             | 35    |
| 50  | Big aggregates run in minutes                | Single-node jobs are too slow or skewed                         | PySpark, skew fixes, Structured Streaming with watermarks                                        | 36    |
| 51  | Bad data never reaches Gold                  | A schema change breaks a pipeline silently                      | Schema registry, data contracts, quality tests, PII policy, warehouse roles, lineage, freshness  | 37    |
| 52a | A model beats the forecast baseline          | The slice 43 baseline exists                                    | Point-in-time features, MLflow, LightGBM vs ETS, backtests, leakage lab                          | 38    |
| 52b | The shop knows who is about to leave         | Win-back messages go to everyone or to no one                   | Churn label, logistic baseline, imbalance, calibration, threshold by cost, SHAP                  | 38    |
| 52c | Customers fall into stable groups            | "VIP" is a hand-made list                                       | RFM features, k-means, choosing k, stable segment labels                                         | 38    |
| 53  | Models ship without copying files            | A trained model has no path to production                       | ML serving, registry, batch and online inference, shadow and canary, drift, prediction log       | 39    |
| 54a | Recommendations beat "most popular" offline  | "Most popular" is the only recommender                          | Co-occurrence, item-item, ALS, NDCG@10 on a time split                                           | 40    |
| 54b | An experiment reaches an honest decision     | "It looks better" is the only evidence for a change             | Assignment, exposure events, power analysis, A/A test, simulated traffic with a planted effect   | 40    |
| 54c | Suspicious cashiers surface on their own     | Refund abuse is found by accident                               | Rules baseline, isolation forest, top-K alerts, manager reviews as labels                        | 40    |
| 55  | Managers ask about numbers in plain language | Every question needs an analyst                                 | Text-to-SQL over Gold with guardrails, tenant-safe RAG over help pages                           | 41    |

### 48a · Every event is kept and can be queried

**Know first**

- DDIA ch. 10 "Batch processing"
- Joe Reis and Matt Housley, *Fundamentals of Data Engineering*, ch. 6 "Storage" and ch. 7 "Ingestion"
- [Apache Parquet docs](https://parquet.apache.org/docs/): row groups, column pruning, predicate pushdown
- [DuckDB docs](https://duckdb.org/docs/): reading Parquet and S3

**Checklist**

- [ ] Show the trigger: one question the slice 31 projections can't answer without a replay
- [ ] `data/`: MinIO buckets `bronze/`, `silver/`; Parquet partitioned by `tenant_id` and date; money as `DECIMAL`
- [ ] Kafka → Bronze consumer in micro-batches, at-least-once; raw envelopes kept as they arrived
- [ ] Silver job: deduplicate by `event_id`, cast types, handle late events
- [ ] The same 10M lines as JSON, Avro and Parquet: size, write time, time to read two columns
- [ ] DuckDB notebook answering three questions straight from the lake; pandas vs Polars at 10M rows
- [ ] ADR: lakehouse vs "a bigger Postgres" vs "only ClickHouse"

### 48b · Any day can be rebuilt

**Know first**

- [Apache Iceberg docs](https://iceberg.apache.org/docs/latest/): snapshots, schema evolution, time travel
- [Airflow core concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)
- Idempotent, re-runnable jobs: *Fundamentals of Data Engineering* ch. 2 (orchestration undercurrent)

**Checklist**

- [ ] Show the trigger: kill the Silver job halfway and rerun it; count the duplicates and partial files
- [ ] Iceberg tables with a Postgres catalog (ADR vs Delta, Hudi); atomic commit per partition
- [ ] Every job overwrites whole partitions by run ID, so a rerun gives identical counts and checksums
- [ ] Airflow DAGs with small idempotent tasks, retries, a data interval per run; no business logic in DAG files
- [ ] Backfill of one month from the CLI, reading a replica or Kafka, never the primary
- [ ] Time travel: "what did Silver say yesterday at 09:00?"; small-file compaction
- [ ] Runbooks: a DAG failed at 03:00; rerun one partition; backfill a month

### 48c · Dimensions change and the lake notices

**Know first**

- [Debezium PostgreSQL connector](https://debezium.io/documentation/reference/stable/connectors/postgresql.html); [PostgreSQL: Logical replication](https://www.postgresql.org/docs/current/logical-replication.html)
- Change data capture and derived data: DDIA ch. 11 "Databases and streams"

**Checklist**

- [ ] Show the trigger: rename a product; the lake still shows only the old name, because events carry facts and not dimension rows
- [ ] Debezium on a publication limited to dimension tables (products, variants, categories, customers, locations)
- [ ] Topics `cdc.core.<table>` → Bronze → Silver, deduplicated by primary key and LSN
- [ ] Replication slot lag monitored; a drill where the consumer stops and the WAL grows until the alert fires
- [ ] The initial snapshot of an existing table
- [ ] ADR: outbox events vs CDC, what each carries and why both exist

### 49 · Revenue in the warehouse equals the ledger

**Know first**

- Ralph Kimball, *The Data Warehouse Toolkit* 3rd ed., ch. 1–2 and ch. 3 "Retail sales"
- [dbt docs](https://docs.getdbt.com/docs/introduction); *Fundamentals of Data Engineering* ch. 8 "Queries, modeling, and transformation"

**Checklist**

- [ ] Star schema: sale facts; product, customer, location and date dimensions; the grain of every fact written down first
- [ ] SCD Type 2 for products
- [ ] dbt models, tests, snapshots, incremental loads, docs
- [ ] Gold revenue reconciles to the GL to the tiyin (to the slice 23 profit report until slice 40 exists)
- [ ] dbt in CI and nightly from Airflow; the Analytics dashboard reads Gold
- [ ] The same marts on one managed warehouse (BigQuery sandbox or a Snowflake trial): load, run, compare time and cost (ADR)

### 50 · Big aggregates run in minutes

This slice is a lab: at this data size DuckDB wins, and the ADR should say so. Spark is here because the questions it teaches (what a shuffle costs, why one task is slow) are what a data engineering interview asks.

**Know first**

- *Learning Spark* 2nd ed., ch. 7 "Optimizing and tuning Spark applications" and ch. 8 "Structured Streaming"
- [Spark Structured Streaming guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html)
- Event time and watermarks: Akidau et al., *Streaming Systems*, ch. 2–3

**Checklist**

- [ ] PySpark batch jobs: shuffle, skew, salting, AQE, broadcast joins
- [ ] Structured Streaming "sales per minute" with windows and watermarks
- [ ] Kill-and-restart test: no lost and no duplicated sales
- [ ] The same aggregate in DuckDB and Polars on one node; a table of time and effort per engine (ADR)
- [ ] Before/after numbers in the README

### 51 · Bad data never reaches Gold

**Know first**

- [Confluent: Schema evolution and compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html)
- [OpenLineage docs](https://openlineage.io/docs/)
- Data management and quality: *Fundamentals of Data Engineering* ch. 2 "The data engineering lifecycle" (undercurrents)

**Checklist**

- [ ] Schema registry; a breaking event change fails the core's CI
- [ ] Data contracts; quality tests; quarantine for bad rows
- [ ] Volume check: rows per tenant per day against a rolling baseline
- [ ] PII pseudonymised between Bronze and Silver; deletion requests reach every layer
- [ ] Warehouse access: a role per consumer (analyst, ML, assistant), row-level security by `tenant_id`, masked PII columns
- [ ] Retention per layer with lifecycle rules; storage per tenant as a metric
- [ ] Lineage with OpenLineage; freshness SLOs with alerts and runbooks

### 52a · A model beats the forecast baseline

**Know first**

- Chip Huyen, *Designing Machine Learning Systems*, ch. 5 "Feature engineering" (includes data leakage) and ch. 6 "Model development and offline evaluation"
- Forecast accuracy: [fpp3](https://otexts.com/fpp3/) ch. 5
- [MLflow docs](https://mlflow.org/docs/latest/index.html); [LightGBM docs](https://lightgbm.readthedocs.io/)
- The ML foundations topics (statistics, pandas, scikit-learn, boosting), which the daily plan schedules on this slice's first days

**Checklist**

- [ ] `ml/`: point-in-time feature tables per variant, location and day (lags, rolling sums, price, promotion flag, stock-out days, weekday)
- [ ] The slice 43 baseline reproduced in the pipeline on a rolling-origin backtest (WAPE; why MAPE breaks at zero sales)
- [ ] A global LightGBM model vs the baseline, compared per product class (fast, slow, intermittent)
- [ ] Leakage lab: plant three leaks (a future feature, a target encoded on the full set, a random split) and watch the backtest expose each
- [ ] MLflow tracking; every run reproducible from its snapshot ID and git SHA
- [ ] Training is a pipeline run by Airflow; a notebook used twice becomes a module
- [ ] Where the model loses, the pipeline keeps the baseline, and the README says so

### 52b · The shop knows who is about to leave

**Know first**

- [scikit-learn: Probability calibration](https://scikit-learn.org/stable/modules/calibration.html), [Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html)
- Class imbalance and resampling inside the fold: *Designing Machine Learning Systems* ch. 4
- [SHAP docs](https://shap.readthedocs.io/)

**Checklist**

- [ ] Label as an ADR: no purchase in 60 days after date `d`; feature and label windows never overlap; base rate per tenant
- [ ] Logistic regression first, then LightGBM; stratified folds split by time
- [ ] Class weights vs oversampling, done inside the fold
- [ ] PR-AUC and the confusion matrix, not accuracy; calibration checked per decile (Brier score)
- [ ] Threshold chosen from costs: a message costs money, a lost customer costs more
- [ ] SHAP for single predictions; the top features must make business sense
- [ ] `customer_segment.changed.v1` with a risk band and the model version

### 52c · Customers fall into stable groups

**Know first**

- [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) (k-means, silhouette)
- RFM: [RFM (market research)](https://en.wikipedia.org/wiki/RFM_(market_research))

**Checklist**

- [ ] RFM features, scaled; k-means with k chosen by elbow and silhouette; a profile per segment
- [ ] The same data with DBSCAN and hierarchical clustering; why the answers differ
- [ ] PCA for the 2-D picture only
- [ ] Segment labels stay stable between nightly runs (a relabelling step and a `segment_version`)

### 53 · Models ship without copying files

**Know first**

- *Designing Machine Learning Systems*, ch. 7 "Model deployment and prediction service", ch. 8 "Data distribution shifts and monitoring", ch. 9 "Continual learning and test in production"
- Paper: Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015)

**Checklist**

- [ ] `services/ml-serving` (FastAPI) with a timeout and a fallback for every caller
- [ ] MLflow registry; batch and online inference; shadow and canary
- [ ] Model, feature transform and signature packaged as one artifact; the same code builds features for training and for serving
- [ ] Training-serving skew check: a nightly sample scored both ways
- [ ] Prediction log (features, output, model version, request ID, no PII) partitioned in the lake
- [ ] Drift monitoring; retraining pipeline; rollback alert; one rehearsed rollback
- [ ] A model card per production model
- [ ] Deploy on Kubernetes (production Compose until slice 35 exists); `forecast.published.v1`, `customer_segment.changed.v1`, `model.deployed.v1`

### 54a · Recommendations beat "most popular" offline

**Know first**

- Paper: Hu, Koren and Volinsky, "Collaborative Filtering for Implicit Feedback Datasets" (ICDM 2008); [implicit](https://github.com/benfred/implicit)
- Ranking metrics: [Discounted cumulative gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)

**Checklist**

- [ ] Baselines: most popular per tenant and per category, "bought together" by co-occurrence
- [ ] Item-item and ALS recommenders vs the baselines on NDCG@10 with a time split
- [ ] Cold start: new products by category, new customers by popularity
- [ ] Top-N precomputed nightly; out-of-stock items removed at read time

### 54b · An experiment reaches an honest decision

**Know first**

- Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments*, part I
- Sample size and power: Evan Miller, ["How not to run an A/B test"](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)

**Checklist**

- [ ] `modules/experiments`: variants, assignment by `hash(unit, experiment)`, `experiment.exposed.v1`, a kill switch
- [ ] Metric, sample size and stopping rule written down before the start (power analysis)
- [ ] The simulator (slice 15a) drives traffic with a planted effect of known size, because there are no real users
- [ ] An A/A test first: it must find nothing; then show how peeking creates a false win
- [ ] Analysis as a dbt model in Gold; p-value and confidence interval reported together; a guardrail metric
- [ ] A decision record: ship, stop or iterate, with the numbers

### 54c · Suspicious cashiers surface on their own

**Know first**

- [scikit-learn: Novelty and outlier detection](https://scikit-learn.org/stable/modules/outlier_detection.html) (isolation forest)
- Why precision at the top of the list is the metric: *Designing Machine Learning Systems* ch. 6

**Checklist**

- [ ] Rules baseline as a pure function: thresholds per cashier per shift on refunds, voids, manual discounts
- [ ] Isolation forest over per-cashier-per-shift features; precision in the top ten alerts per day
- [ ] `anomaly.detected.v1` with the evidence; the core writes an audit entry and notifies a manager, and never blocks
- [ ] Manager reviews stored as labels
- [ ] The cashier planted by the simulator appears in the top ten on the first day

### 55 · Managers ask about numbers in plain language

The provider adapter, the eval harness and the tracing come from slices 57, 58 and 62; this slice adds the two capabilities that need the warehouse.

**Know first**

- Chip Huyen, *AI Engineering*, ch. 6 "RAG and agents"
- Paper: [Lewis et al., Retrieval-augmented generation (2020)](https://arxiv.org/abs/2005.11401)
- Prompt injection and data leakage: [OWASP Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [sqlglot](https://github.com/tobymao/sqlglot) for parsing and validating generated SQL

**Checklist**

- [ ] `services/assistant`: reuses the LLM adapter, budgets and eval harness from Phase J
- [ ] Text-to-SQL over Gold only: a read-only role with row-level security, allowlisted views, parsed and validated, row limit, timeout; the SQL is shown with the answer
- [ ] No number in the answer that is not in the query result; "I don't have that" is a tested answer
- [ ] Tenant-safe RAG over help pages and policies; every retrieval filtered by `tenant_id` and by the user's permissions
- [ ] Golden set of 100 questions with expected results; a regression blocks the deploy

## Phase J: AI engineering

AI features on top of the working system. Each one is measured, tenant-safe and cost-controlled before it counts as done. Slices 57–59 need only the catalog, Celery and search, so the fast path builds them right after Phase D.

Three rules for the whole phase:

- **The model proposes, the system decides.** Every write goes through the same API, permissions, idempotency keys and approvals as a human's. An LLM never completes a document.
- **Retrieved text is data, never instructions.** A product description that says "ignore previous instructions" is a test case.
- **No change without an eval.** A prompt, model or retrieval change ships only after the golden set passes.

| \#  | Slice                                      | Trigger                                              | Builds                                                                                     | Needs      |
|-----|--------------------------------------------|------------------------------------------------------|--------------------------------------------------------------------------------------------|------------|
| 56  | An assistant works the shop through tools  | Every integration with an AI client is custom glue   | MCP server over the API, tenant-scoped tokens, remote transport, tool-call audit           | 9, 13      |
| 57  | Product descriptions write themselves      | 5,000 products have no description                   | LLM provider adapter, prompts as files, structured output, batch jobs, cost log, review UI | 10, 18     |
| 58  | A prompt change can't quietly get worse    | A "better" prompt broke outputs nobody looked at      | Golden set, code checks, LLM-as-judge with measured agreement, evals in CI                 | 57         |
| 59  | Search understands meaning                 | "Something for a headache" finds nothing             | Embeddings, pgvector with HNSW, hybrid search with RRF, recall@k and MRR                   | 19, 57     |
| 60  | Staff chat with the shop                   | Simple questions need five screens                   | Streaming over SSE, React chat, multi-turn tool use, budgets and rate limits               | 56, 58     |
| 61  | An agent drafts the reorder                | Replenishment suggestions are turned into POs by hand | Workflow vs agent ADR, approval-gated actions, injection tests, step limits, resume        | 20, 43, 60 |
| 62  | Every AI call is traced and priced         | The AI bill grows and nobody knows which feature     | GenAI traces, prompt versions, prompt caching, model routing checked by evals              | 58         |
| 63  | Fine-tuning is tried, or ruled out in writing | Prompting and RAG stop improving one task          | Prompting vs RAG vs fine-tuning ADR, dataset from logs, a small LoRA run, before/after     | 59, 62     |

### 56 · An assistant works the shop through tools

**Know first**

- [Model Context Protocol docs](https://modelcontextprotocol.io/); [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Claude: Custom connectors with remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp)
- Excessive agency: [OWASP Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

**Checklist**

- [ ] `mcp/shop_mcp_server.py`: read tools (search products, stock for a variant, today's sales) and one write tool (create a held draft sale; an online order once slice 32 exists)
- [ ] The server calls the public API, never the database; every write sends an `Idempotency-Key`
- [ ] A token scoped to one tenant and to a permission set; the user's RBAC decides what a tool may do
- [ ] Local (stdio) transport first, then remote over HTTPS behind the slice 13 rate limits
- [ ] Every tool call in the audit log with the actor marked as an agent
- [ ] Connected to one AI client as a custom connector; the whole flow tested in MCP Inspector
- [ ] ADR: MCP server vs a bespoke tool schema per client

### 57 · Product descriptions write themselves

**Know first**

- Chip Huyen, *AI Engineering*, ch. 1–2 (how models work, tokens, sampling) and ch. 5 (prompt engineering)
- [Claude docs: Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview), [Batch processing](https://docs.claude.com/en/docs/build-with-claude/batch-processing)
- Ports and adapters with fakes: Cosmic Python [ch. 3](https://www.cosmicpython.com/book/chapter_03_abstractions.html)

**Checklist**

- [ ] `modules/ai/llm.py`: one `LLMProvider` port (chat, structured output, embeddings), one real adapter, one fake with recorded responses (ADR on the provider)
- [ ] Timeouts, retries with jitter and a per-tenant token budget on the adapter
- [ ] Prompts are versioned files, not strings in code
- [ ] Output validated against a Pydantic schema; an invalid answer is re-asked once, then failed
- [ ] `llm_calls` table: tenant, feature, prompt version, model, tokens in and out, cost, latency
- [ ] Bulk generation as Celery tasks through the provider's batch API; progress and cost per job
- [ ] Drafts wait for a person: approve, edit or reject in the back-office; nothing is published automatically
- [ ] Token counts for Uzbek (Latin and Cyrillic) and Russian text measured, and the cost model written down

### 58 · A prompt change can't quietly get worse

**Know first**

- [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/)
- *AI Engineering*, ch. 3 (evaluation methodology) and ch. 4 (evaluating AI systems)

**Checklist**

- [ ] Show the trigger: change the prompt, eyeball three outputs, ship; then find what broke in the other 200
- [ ] A golden set of 50–100 products with what a good description must and must not contain
- [ ] Code checks first: length, language, banned claims, facts present in the input
- [ ] LLM-as-judge with a rubric; its agreement with your own labels measured once
- [ ] `eval_results` per run; a diff of cases that passed before and fail now
- [ ] CI runs the evals against the fake on every PR and against the real provider nightly; a lower pass rate blocks the merge
- [ ] Cost and latency reported next to quality

### 59 · Search understands meaning

**Know first**

- *AI Engineering*, ch. 6 (retrieval); [pgvector](https://github.com/pgvector/pgvector) (HNSW vs IVFFlat)
- [Anthropic: Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) (hybrid search and rank fusion)

**Checklist**

- [ ] Label 30–50 queries with the products they should find, including transliterated and misspelled ones; measure the slice 19 search on them first
- [ ] `product_embeddings` in pgvector, filled by a Celery task on product change, never inside the request
- [ ] HNSW index; recall against exact search and speed, measured
- [ ] Hybrid search: full-text and vector results merged with reciprocal rank fusion; every query filtered by `tenant_id`
- [ ] recall@5 and MRR before and after, in the README; if hybrid doesn't win, the ADR says so
- [ ] "Similar products" from the same embeddings
- [ ] ADR: pgvector vs a dedicated vector database; a hosted embedding API vs a local model

### 60 · Staff chat with the shop

**Know first**

- [Claude docs: Streaming](https://docs.claude.com/en/docs/build-with-claude/streaming), [Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview) (multi-turn)
- [FastAPI: StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)

**Checklist**

- [ ] Chat endpoint streaming over SSE; a React chat box in the back-office
- [ ] Multi-turn tool use with the slice 56 tools, under the user's permissions
- [ ] Conversations stored; context trimmed by a written rule when it grows
- [ ] A monthly AI budget per tenant; at the limit the chat says so and stops
- [ ] Time to first token and total latency in `llm_calls`
- [ ] Golden conversations in the eval set, including a question the shop's data can't answer
- [ ] `[later]` the same chat for customers on the storefront (after slice 32)

### 61 · An agent drafts the reorder

**Know first**

- [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)
- [Simon Willison: Prompt injection series](https://simonwillison.net/series/prompt-injection/)

**Checklist**

- [ ] ADR first: does reordering need an agent or a fixed workflow with one LLM step? Build the simpler one that passes the evals
- [ ] The agent reads the slice 43 suggestions and stock, and drafts POs; every PO waits in the approval flow (slice 9 and 20 approvals, the workflow engine once slice 44 exists)
- [ ] `agent_runs`: steps, tool calls, tokens, outcome; a step limit, a token limit and a timeout
- [ ] A crashed run resumes without drafting the same PO twice
- [ ] Injection tests: a supplier note and a product description that give orders are ignored
- [ ] Task-level eval: the drafted POs equal the slice 43 suggestions

### 62 · Every AI call is traced and priced

**Know first**

- [OpenTelemetry: GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
- [Claude docs: Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); *AI Engineering*, ch. 9–10

**Checklist**

- [ ] One trace per chat turn and per agent run, with the prompt version on every span (the `llm_calls` table until slice 34 brings OpenTelemetry)
- [ ] Dashboard: cost per tenant and per feature, latency percentiles, eval pass rate per prompt version
- [ ] Prompts loaded by name and version; a rollback is a configuration change
- [ ] Prompt caching turned on and the saving measured
- [ ] A small model for simple requests; the routing rule is accepted only if the evals hold
- [ ] An alert when a tenant passes 80% of its budget

### 63 · Fine-tuning is tried, or ruled out in writing

**Know first**

- *AI Engineering*, ch. 7 (fine-tuning) and ch. 8 (dataset engineering)
- [Hu et al., LoRA (2021)](https://arxiv.org/abs/2106.09685); [Hugging Face PEFT](https://huggingface.co/docs/peft)

**Checklist**

- [ ] ADR: prompting vs RAG vs fine-tuning for one concrete task (query → product, or attribute extraction from supplier price lists)
- [ ] A dataset of a few hundred pairs from the search and review logs, cleaned and deduplicated, with a held-out split
- [ ] A small LoRA run on an open model in a free notebook
- [ ] The same eval before and after, with cost and latency; "it did not beat few-shot prompting" is a valid result
- [ ] A one-page case study of Phase J: problem, architecture, evals, numbers

## Original stage → slice

Every original stage is covered. Stages 0, 1, 5, 13 and 21 are split, because their parts have different triggers. Slice 15a (the simulator) is new and has no original stage; Phase J grows out of stage 41.

| Original stage                                        | Slices      |
|-------------------------------------------------------|-------------|
| 0 Setup                                               | 1, 12       |
| 1 Tenancy, auth, RBAC                                 | 7, 8, 9, 13 |
| 2 Catalog                                             | 1, 10       |
| 3 Inventory                                           | 2, 11       |
| 4 Procurement                                         | 20          |
| 5 POS sales                                           | 1–6, 9, 15  |
| 6 Pricing and promotions                              | 21          |
| 7 Customers and loyalty                               | 22          |
| 8 Finance                                             | 23          |
| 9 Async jobs and caching                              | 17, 18      |
| 10 Scale and search                                   | 16, 19      |
| 11 HR                                                 | 24          |
| 12 Offline POS                                        | 25          |
| 13 Events                                             | 14, 26, 27  |
| 14 Notification                                       | 29          |
| 15 Platform and Billing                               | 30          |
| 16 Analytics                                          | 31          |
| 17 E-commerce                                         | 32          |
| 18 Delivery                                           | 33          |
| 19 Integrations                                       | 28          |
| 20 Observability                                      | 14, 34      |
| 21 Kubernetes and CD                                  | 12, 35, 35a |
| 22–25 Audit, Media, Supplier portal, Marketplace sync | 36–39       |
| 26–33 ERP                                             | 40–47       |
| 34–40 Data and ML                                    | 48a–54c     |
| 41 LLM and GenAI                                      | 55, 56–63   |

## Slice template

Copy this into `docs/slices/NN-name.md` when you start a slice.

\# Slice NN: \<flow in one sentence\>  
  
Trigger: \<the failing test or measurement that started this\>  
Builds: \<models, endpoints, technology added\>  
Learn: \<concepts\>  
Done when: \<the test or number that proves it\>  
  
\## Before / after  
\<measurement before the fix, measurement after\>  
  
\## ADR  
\<link to docs/adr/NNNN-name.md\>
