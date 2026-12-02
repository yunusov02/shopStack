# Daily plan

Nov 18, 2026 · rebuilt Dec 2, 2026 · companion to *Retail SaaS: slice-based roadmap*

From zero to a professional who can work across **backend, data engineering, machine learning, MLOps and AI engineering**, one day at a time. Every day has the same four parts, and all four are written out for each of the 463 days.

| Part | Time | What |
|------|------|------|
| **Build** | 60–90 min | One checklist item of the slice in `00 Roadmap.md`; the slice's spec file has the files, models, steps and test names |
| **Theory** | 30–40 min | Read the resource, then do the small *Try* task |
| **DSA** | 25 min | One problem |
| **SQL** | 15 min | One problem |

About 2.5–3 hours. Do Build first, while your energy is highest; DSA and SQL still work when you are tired.

## The path

| Stage | Track | Slices | Days | What you have afterwards |
|---|---|---|---|---|
| 1 | Backend core ✔ | 1–19 and 15a | 1–146 | A deployed, measured, multi-tenant POS |
| 2 | First AI features | 57, 58, 59, 56 | 147–175 | LLM calls with structured output, evals in CI, hybrid search, an MCP server |
| 3 | Business domain the models need | 20–23 | 176–200 | Cost, promotions, customers and profit |
| 4 | Events and first services | 26, 27, 28, 31, 34 | 201–228 | Outbox and Kafka, resilient adapters, the Analytics read model, tracing and metrics |
| 5 | Forecast baseline | 43 | 229–232 | The number every model must beat |
| 6 | Data engineering ✔ | 48a–c, 49, 51, 50 | 233–270 | Lakehouse, CDC, warehouse with dbt, quality gates, a Spark lab |
| 7 | Machine learning ✔ | 52a–c, 54a–c | 271–312 | Forecast, churn and segmentation models, recommendations, experiments, anomaly scores |
| 8 | MLOps ✔ | 53, 35, 35a | 313–337 | Model registry and serving, drift and retraining, Kubernetes, one real cloud |
| 9 | AI engineering ✔ | 55, 60–63 | 338–365 | Text-to-SQL and RAG, streaming chat, an agent behind approvals, cost and tracing, fine-tuning |
| 10 | Depth | 24, 25, 29, 30, 32, 33, 36–42, 44–47 | 366–463 | Offline POS, the remaining services, the full ERP |

✔ marks a checkpoint: a point where your portfolio proves a role. At five days a week the plan is about 93 weeks: roughly 7 months to the backend checkpoint and 17 months to the AI engineering one. Real pace will be slower, and that is fine: there is no deadline.

The order follows the fast path in `00 Roadmap.md`, so slice numbers are not always increasing. Slices 57–59 come right after the backend core because they need only the catalog, Celery and search.

## Rules

- **The Build line decides when a day is done.** A checklist item that takes more than one session carries over: stay on that day's Build, and take the next day's Theory, SQL and DSA only when you move on. Never tick a day with its Build unfinished. Why: theory read long before it is used has to be read again. The cost is that day numbers move slower than the calendar.
- **`(continue)`** means the item is planned for more than one day. If you finished it early, start the next item.
- **A slice is finished by its "Done when"**, not by its last day: tests green, numbers in the README, ADR written. Then tick the slice's boxes in `00 Roadmap.md`.
- **Short day (under an hour):** Build and one problem. **Tired day:** Theory (read only) and one problem. A missed day is fine; never do two days at once.
- **One PR per Build item or small group of items**, reviewed with `/review-code` before merge.
- **"Reading for this slice" days** repeat a resource from the slice's "Know first" list on purpose: the first read is for the idea, the second is next to your own code.

## How the four parts are chosen

- **Theory** comes right before the Build that needs it. Topics that no slice teaches directly (system design, Python and PostgreSQL internals, networking and Linux) are spread through the first stages, so system design practice is under way before the first job search. ML foundations (statistics, pandas, scikit-learn, boosting, PyTorch basics) are placed inside stages 7 and 8.
- **SQL:** the first 82 days use [PostgreSQL Exercises](https://pgexercises.com/); "pgx Basic" means the next unsolved exercise in that section (if a section ends early, start the next one). Then come [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/) and classic LeetCode database problems. After that every SQL task runs on your own project's data and is marked *(own data)*. Solve in `psql`, not a GUI, and use `\timing` and `EXPLAIN`.
- **DSA:** the [NeetCode 150](https://neetcode.io/practice) in a beginner-friendly order: easy first, then mediums, hards at the end. Problems marked *premium* are free on neetcode.io. *Learn* days use *Grokking Algorithms* (Bhargava). After the 150, DSA is *Review* (redo two problems of that pattern without notes) and *Mock* (two random mediums in 45 minutes, thinking out loud).
- **Time box:** 20–30 minutes per problem. If stuck, watch NeetCode's video, then solve it again yourself the next day.

Books: **DDIA** = *Designing Data-Intensive Applications*, 1st ed.; **Cosmic Python** = *Architecture Patterns with Python*, free at [cosmicpython.com](https://www.cosmicpython.com/); **Xu** = Alex Xu, *System Design Interview* vol. 1; **Rogov** = [PostgreSQL 14 Internals](https://postgrespro.com/community/books/internals); **HPBN** = [High Performance Browser Networking](https://hpbn.co/); **PSDS** = *Practical Statistics for Data Scientists*, 2nd ed.; **ISLP** = *An Introduction to Statistical Learning with Applications in Python*, free at [statlearning.com](https://www.statlearning.com/).

## Stage 1 · Backend core · days 1–146

A deployed, measured, multi-tenant POS.

### Slice 1 · Cashier sells a product by barcode · days 1–23

- [ ] **Day 1 · Type hints and Pydantic models**
  - **Theory:** [Pydantic: Models](https://docs.pydantic.dev/latest/concepts/models/). *Try:* write `Product` and `Sale` models with validation.
  - **Build:** Repo, branch protection, conventional commits
  - **SQL:** pgx Basic
  - **DSA:** *Learn* Big-O and binary search, *Grokking* ch. 1
- [ ] **Day 2 · Decorators and closures**
  - **Theory:** *Fluent Python* 2nd ed., ch. 9. *Try:* a decorator that logs how long a function takes.
  - **Build:** *(continue)* Repo, branch protection, conventional commits
  - **SQL:** pgx Basic
  - **DSA:** *Learn* hash tables, *Grokking* ch. 5
- [ ] **Day 3 · Context managers**
  - **Theory:** *Fluent Python* ch. 18. *Try:* a `@contextmanager` that opens and closes a fake connection.
  - **Build:** *(continue)* Repo, branch protection, conventional commits
  - **SQL:** pgx Basic
  - **DSA:** Contains Duplicate (easy)
- [ ] **Day 4 · Iterators and generators**
  - **Theory:** *Fluent Python* ch. 17. *Try:* read a large CSV line by line with a generator.
  - **Build:** `uv`, `pyproject.toml`, lock file
  - **SQL:** pgx Basic
  - **DSA:** Valid Anagram (easy)
- [ ] **Day 5 · async/await and the event loop**
  - **Theory:** *Fluent Python* ch. 21. *Try:* run three fake requests with `asyncio.gather` and time them.
  - **Build:** *(continue)* `uv`, `pyproject.toml`, lock file
  - **SQL:** pgx Basic
  - **DSA:** Two Sum (easy)
- [ ] **Day 6 · HTTP basics: methods, status codes**
  - **Theory:** [MDN: HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview). *Try:* list which status code each slice 1 endpoint should return.
  - **Build:** Pydantic Settings, UTC timezone-aware times
  - **SQL:** pgx Basic
  - **DSA:** Valid Palindrome (easy), two pointers
- [ ] **Day 7 · SQL refresher: SELECT, JOIN, GROUP BY**
  - **Theory:** [PostgreSQL tutorial: The SQL language](https://www.postgresql.org/docs/current/tutorial-sql.html). *Try:* five queries on a products and sales table.
  - **Build:** *(continue)* Pydantic Settings, UTC timezone-aware times
  - **SQL:** pgx Basic
  - **DSA:** Best Time to Buy and Sell Stock (easy)
- [ ] **Day 8 · Git workflow**
  - **Theory:** [Conventional Commits](https://www.conventionalcommits.org/). *Try:* branch protection on your repo; one PR merged into `main`.
  - **Build:** Async SQLAlchemy engine and session, Alembic, Unit of Work foundation
  - **SQL:** pgx Basic
  - **DSA:** Valid Parentheses (easy), stacks
- [ ] **Day 9 · Docker and Compose**
  - **Theory:** [Docker: Get started](https://docs.docker.com/get-started/). *Try:* Postgres in Compose; connect with `psql`.
  - **Build:** *(continue)* Async SQLAlchemy engine and session, Alembic, Unit of Work foundation
  - **SQL:** pgx Basic
  - **DSA:** Binary Search (easy)
- [ ] **Day 10 · pytest: fixtures and parametrize**
  - **Theory:** [pytest: Get started](https://docs.pytest.org/en/stable/getting-started.html), [fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html). *Try:* parametrized tests for a price-total function.
  - **Build:** Application factory and lifespan that opens and closes the engine
  - **SQL:** pgx Basic
  - **DSA:** *Learn* arrays vs linked lists, *Grokking* ch. 2; Reverse Linked List (easy)
- [ ] **Day 11 · FastAPI first steps**
  - **Theory:** [FastAPI tutorial: First steps](https://fastapi.tiangolo.com/tutorial/first-steps/). *Try:* `/health` endpoint.
  - **Build:** *(continue)* Application factory and lifespan that opens and closes the engine
  - **SQL:** pgx Basic
  - **DSA:** Merge Two Sorted Lists (easy)
- [ ] **Day 12 · Dependencies**
  - **Theory:** [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/). *Try:* a dependency that returns settings.
  - **Build:** Module layout `modules/catalog`, `modules/sales`: router, schemas, service, repository, models
  - **SQL:** pgx Basic
  - **DSA:** Linked List Cycle (easy)
- [ ] **Day 13 · Lifespan and app factory**
  - **Theory:** [FastAPI: Lifespan events](https://fastapi.tiangolo.com/advanced/events/). *Try:* `create_app()` that creates and disposes the engine.
  - **Build:** *(continue)* Module layout `modules/catalog`, `modules/sales`: router, schemas, service, repository, models
  - **SQL:** pgx Joins
  - **DSA:** *Learn* recursion, *Grokking* ch. 3
- [ ] **Day 14 · Routers and project layout**
  - **Theory:** [FastAPI: Bigger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/). *Try:* split `catalog` and `sales` routers.
  - **Build:** `Product` (name, `Decimal` price, `tenant_id`) and `Barcode` table, unique per tenant
  - **SQL:** pgx Joins
  - **DSA:** *Learn* binary trees (NeetCode video); Invert Binary Tree (easy)
- [ ] **Day 15 · SQLAlchemy 2.0 ORM mapping**
  - **Theory:** [SQLAlchemy: ORM quick start](https://docs.sqlalchemy.org/en/20/orm/quickstart.html). *Try:* `Product` and `Barcode` models with `Mapped[...]`.
  - **Build:** *(continue)* `Product` (name, `Decimal` price, `tenant_id`) and `Barcode` table, unique per tenant
  - **SQL:** pgx Joins
  - **DSA:** Maximum Depth of Binary Tree (easy)
- [ ] **Day 16 · Async engine and sessions**
  - **Theory:** [SQLAlchemy: Asyncio](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html). *Try:* insert and read a product with an `AsyncSession`.
  - **Build:** `Sale` + `SaleLine` with a price snapshot; states `draft → completed`; `tenant_id` on both (child tables are not exempt)
  - **SQL:** pgx Joins
  - **DSA:** Same Tree (easy)
- [ ] **Day 17 · Transactions and session lifecycle**
  - **Theory:** [SQLAlchemy: Transactions](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html). *Try:* show that a rollback undoes two inserts.
  - **Build:** *(continue)* `Sale` + `SaleLine` with a price snapshot; states `draft → completed`; `tenant_id` on both (child tables are not exempt)
  - **SQL:** pgx Joins
  - **DSA:** Subtree of Another Tree (easy)
- [ ] **Day 18 · Alembic migrations**
  - **Theory:** [Alembic tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html). *Try:* autogenerate the first migration, upgrade, downgrade.
  - **Build:** Endpoints: create draft, add line by barcode, complete; the sale service commits through the Unit of Work
  - **SQL:** pgx Joins
  - **DSA:** Diameter of Binary Tree (easy)
- [ ] **Day 19 · Repository pattern**
  - **Theory:** Cosmic Python [ch. 2](https://www.cosmicpython.com/book/chapter_02_repository.html). *Try:* `ProductRepository.get_by_barcode`.
  - **Build:** *(continue)* Endpoints: create draft, add line by barcode, complete; the sale service commits through the Unit of Work
  - **SQL:** pgx Joins
  - **DSA:** Balanced Binary Tree (easy)
- [ ] **Day 20 · Service layer**
  - **Theory:** Cosmic Python [ch. 4](https://www.cosmicpython.com/book/chapter_04_service_layer.html). *Try:* `SaleService.add_line` with no HTTP code inside.
  - **Build:** Compose with Postgres; pytest async + httpx; one integration test of the whole flow
  - **SQL:** pgx Joins
  - **DSA:** *Learn* dynamic programming idea; Climbing Stairs (easy)
- [ ] **Day 21 · Unit of Work**
  - **Theory:** Cosmic Python [ch. 6](https://www.cosmicpython.com/book/chapter_06_uow.html). *Try:* a UoW with `commit()` and rollback on exception.
  - **Build:** *(continue)* Compose with Postgres; pytest async + httpx; one integration test of the whole flow
  - **SQL:** pgx Modifying
  - **DSA:** Min Cost Climbing Stairs (easy)
- [ ] **Day 22 · Money as Decimal, rounding**
  - **Theory:** [Python `decimal`](https://docs.python.org/3/library/decimal.html). *Try:* show why `0.1 + 0.2` breaks with floats and not with `Decimal`.
  - **Build:** ADR: modular monolith; repository and Unit of Work
  - **SQL:** pgx Modifying
  - **DSA:** *Learn* heaps (NeetCode video); Kth Largest Element in a Stream (easy)
- [ ] **Day 23 · Async tests with httpx**
  - **Theory:** [FastAPI: Async tests](https://fastapi.tiangolo.com/advanced/async-tests/). *Try:* an integration test that sells a product by barcode.
  - **Build:** *(continue)* ADR: modular monolith; repository and Unit of Work
  - **SQL:** pgx Modifying
  - **DSA:** Last Stone Weight (easy)

### Slice 2 · Stock goes down and never below zero · days 24–30

- [ ] **Day 24 · Ledgers and immutability**
  - **Theory:** DDIA ch. 11, "State, streams, and immutability". *Try:* sketch `stock_movements` on paper; compute a balance from it.
  - **Build:** `StockMovement` ledger (immutable): `receive`, `sale`, `adjustment`
  - **SQL:** pgx Modifying
  - **DSA:** Single Number (easy), bit tricks
- [ ] **Day 25 · Constraints in Postgres**
  - **Theory:** [PostgreSQL: Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html). *Try:* `CHECK (on_hand >= 0)` and watch an insert fail.
  - **Build:** `StockLevel` (location × variant) with `CHECK (on_hand >= 0)`
  - **SQL:** pgx Modifying
  - **DSA:** Number of 1 Bits (easy)
- [ ] **Day 26 · Lost updates**
  - **Theory:** DDIA ch. 7, "Preventing lost updates". *Try:* in two `psql` windows, reproduce a lost update by hand.
  - **Build:** Initial stock enters through a `receive` movement (procurement comes later)
  - **SQL:** pgx Modifying
  - **DSA:** Counting Bits (easy)
- [ ] **Day 27 · Row locks and deadlocks**
  - **Theory:** [PostgreSQL: Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html). *Try:* cause a deadlock in two `psql` windows, then avoid it by lock order.
  - **Build:** Completion in one transaction: lock stock rows ordered by `variant_id` → decrement → movements → `completed`
  - **SQL:** pgx Modifying
  - **DSA:** Missing Number (easy)
- [ ] **Day 28 · System design: the interview framework**
  - **Theory:** Xu ch. 3. *Try:* design a rate limiter for a login endpoint in that framework, out loud, in 20 minutes.
  - **Build:** Test: two parallel sales of the last item, first without a lock (it oversells), then with `with_for_update`
  - **SQL:** pgx Modifying
  - **DSA:** Reverse Bits (easy)
- [ ] **Day 29 · Reading for this slice**
  - **Theory:** Lost updates and `SELECT ... FOR UPDATE`: DDIA ch. 7, "Preventing lost updates". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Reconciliation check: `on_hand` equals the sum of movements
  - **SQL:** pgx Modifying
  - **DSA:** Happy Number (easy)
- [ ] **Day 30 · Reading for this slice**
  - **Theory:** Row locks and deadlocks: [PostgreSQL: Explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: row lock vs atomic `UPDATE ... WHERE on_hand >= :qty`
  - **SQL:** pgx Aggregation
  - **DSA:** Plus One (easy)

### Slice 3 · A retried request doesn't sell twice · days 31–34

- [ ] **Day 31 · Idempotency keys**
  - **Theory:** [Brandur: Idempotency keys](https://brandur.org/idempotency-keys). *Try:* design the `idempotency_keys` table.
  - **Build:** `Idempotency-Key` header on sale completion
  - **SQL:** pgx Aggregation
  - **DSA:** Maximum Subarray (medium) — your first medium
- [ ] **Day 32 · `INSERT ... ON CONFLICT`**
  - **Theory:** [PostgreSQL: INSERT](https://www.postgresql.org/docs/current/sql-insert.html). *Try:* insert the same key twice; check what each returns.
  - **Build:** Stored response with a TTL (a Postgres table first)
  - **SQL:** pgx Aggregation
  - **DSA:** Group Anagrams (medium)
- [ ] **Day 33 · Python: the data model**
  - **Theory:** *Fluent Python* ch. 1. *Try:* a `Money` value object with `__add__`, `__eq__` and `__repr__`.
  - **Build:** Same key and payload → stored response; same key, different payload → `409`
  - **SQL:** pgx Aggregation
  - **DSA:** Top K Frequent Elements (medium)
- [ ] **Day 34 · Reading for this slice**
  - **Theory:** [Brandur: Implementing Stripe-like idempotency keys in Postgres](https://brandur.org/idempotency-keys). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Test: the same request sent twice in parallel writes one sale
  - **SQL:** pgx Aggregation
  - **DSA:** Product of Array Except Self (medium)

### Slice 4 · Pay, get change, print a receipt · days 35–41

- [ ] **Day 35 · Sequences and gapless numbers**
  - **Theory:** [PostgreSQL: CREATE SEQUENCE](https://www.postgresql.org/docs/current/sql-createsequence.html), Notes. *Try:* show a sequence gap after a rollback.
  - **Build:** Cash (tendered, change) and card (terminal reference)
  - **SQL:** pgx Aggregation
  - **DSA:** Encode and Decode Strings (medium, premium)
- [ ] **Day 36 · PostgreSQL: VACUUM and bloat**
  - **Theory:** Rogov, Part I (vacuum, autovacuum). *Try:* update a table 1M times and watch dead tuples in `pg_stat_user_tables`.
  - **Build:** Split payment; completion requires `sum(payments) == total`
  - **SQL:** pgx Aggregation
  - **DSA:** Longest Consecutive Sequence (medium)
- [ ] **Day 37 · Reading for this slice**
  - **Theory:** Rounding modes (`ROUND_HALF_UP` vs banker's rounding): [Python `decimal`](https://docs.python.org/3/library/decimal.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** VAT included or added, rate per product, rounding rule (ADR), snapshot on the line
  - **SQL:** pgx Aggregation
  - **DSA:** Valid Sudoku (medium)
- [ ] **Day 38 · Reading for this slice**
  - **Theory:** Why sequences have gaps: [PostgreSQL: CREATE SEQUENCE](https://www.postgresql.org/docs/current/sql-createsequence.html), Notes section. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Manual discount with a maximum percent (manager approval comes in slice 9)
  - **SQL:** pgx Aggregation
  - **DSA:** Two Sum II (medium)
- [ ] **Day 39 · Reading for this slice**
  - **Theory:** VAT included vs added, and line vs receipt rounding: the VAT chapter of the current Tax Code of Uzbekistan. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Gapless receipt number per location: counter row with `with_for_update`; measure the cost
  - **SQL:** pgx Aggregation
  - **DSA:** 3Sum (medium)
- [ ] **Day 40 · Reading for this slice**
  - **Theory:** QR codes in Python: [`qrcode`](https://pypi.org/project/qrcode/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Receipt as printer text, plus a link with a QR code
  - **SQL:** pgx Aggregation
  - **DSA:** Container With Most Water (medium)
- [ ] **Day 41 · Networking: TCP**
  - **Theory:** HPBN ch. 2. *Try:* watch a handshake with `tcpdump` while `curl` calls `/health`.
  - **Build:** Hold and resume a draft sale; hold expiry
  - **SQL:** pgx Aggregation
  - **DSA:** *Learn* sliding window; Longest Substring Without Repeating Characters (medium)

### Slice 5 · Open and close a shift · days 42–45

- [ ] **Day 42 · Aggregates and state machines**
  - **Theory:** Cosmic Python [ch. 7](https://www.cosmicpython.com/book/chapter_07_aggregate.html). *Try:* a transition table for `Shift`.
  - **Build:** `Shift`: open with opening cash, close with counted cash
  - **SQL:** pgx Aggregation
  - **DSA:** Longest Repeating Character Replacement (medium)
- [ ] **Day 43 · Aggregate functions and `FILTER`**
  - **Theory:** [PostgreSQL: Aggregate functions](https://www.postgresql.org/docs/current/functions-aggregate.html). *Try:* cash vs card totals in one query.
  - **Build:** Cash in and cash out
  - **SQL:** pgx Aggregation
  - **DSA:** Permutation in String (medium)
- [ ] **Day 44 · System design: back-of-the-envelope estimates**
  - **Theory:** Xu ch. 2. *Try:* storage and requests per second for 1,000 tenants with 5 tills each.
  - **Build:** Expected vs counted difference; X report (mid-shift) and Z report (close)
  - **SQL:** pgx Aggregation
  - **DSA:** Min Stack (medium)
- [ ] **Day 45 · Reading for this slice**
  - **Theory:** Documents as aggregates with a state machine: Cosmic Python [ch. 7](https://www.cosmicpython.com/book/chapter_07_aggregate.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** A sale requires an open shift
  - **SQL:** pgx Aggregation
  - **DSA:** Evaluate Reverse Polish Notation (medium)

### Slice 6 · Refund, void, exchange · days 46–51

- [ ] **Day 46 · Write skew and phantoms**
  - **Theory:** DDIA ch. 7, "Write skew and phantoms". *Try:* explain how two parallel refunds could exceed the sold quantity.
  - **Build:** Refund against the original receipt: partial lines and quantities
  - **SQL:** pgx Aggregation
  - **DSA:** Daily Temperatures (medium)
- [ ] **Day 47 · Splitting money exactly**
  - **Theory:** [Largest remainder method](https://en.wikipedia.org/wiki/Largest_remainder_method). *Try:* split 10,000 so'm across 3 lines with no tiyin lost.
  - **Build:** Never more than sold minus earlier refunds; parallel refund test
  - **SQL:** pgx Aggregation
  - **DSA:** Generate Parentheses (medium)
- [ ] **Day 48 · Python: the GIL, threads and processes**
  - **Theory:** *Fluent Python* ch. 19. *Try:* a CPU-bound task with threads, processes and asyncio; time all three.
  - **Build:** Refund to the original payment method; back to stock or written off as damaged
  - **SQL:** pgx Aggregation
  - **DSA:** Car Fleet (medium)
- [ ] **Day 49 · Reading for this slice**
  - **Theory:** Correcting with new documents instead of edits: [Square: Books, an immutable double-entry accounting database](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Void: cancel a draft, or reverse a completed sale within the same shift
  - **SQL:** pgx Aggregation
  - **DSA:** Search a 2D Matrix (medium)
- [ ] **Day 50 · Reading for this slice**
  - **Theory:** "Never more than sold" under concurrency: DDIA ch. 7, "Write skew and phantoms". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Exchange = a linked refund + a new sale; the difference is paid or refunded
  - **SQL:** pgx Aggregation
  - **DSA:** Koko Eating Bananas (medium)
- [ ] **Day 51 · Reading for this slice**
  - **Theory:** Splitting money without losing tiyin: [Largest remainder method](https://en.wikipedia.org/wiki/Largest_remainder_method). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Receipt duplicate marked "DUPLICATE"
  - **SQL:** pgx Aggregation
  - **DSA:** Find Minimum in Rotated Sorted Array (medium)

### Slice 7 · A second shop joins · days 52–59

- [ ] **Day 52 · Multi-tenancy models**
  - **Theory:** [AWS: Multi-tenant isolation with PostgreSQL RLS](https://aws.amazon.com/blogs/database/multi-tenant-data-isolation-with-postgresql-row-level-security/). *Try:* list the pros and cons of shared schema vs schema per tenant.
  - **Build:** `Tenant`, `Domain`, subdomain validation
  - **SQL:** pgx Aggregation
  - **DSA:** Search in Rotated Sorted Array (medium)
- [ ] **Day 53 · Row Level Security**
  - **Theory:** [PostgreSQL: Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html). *Try:* a policy with `FORCE`; check that the table owner is also filtered.
  - **Build:** Tenant-resolving middleware; the tenant lives in `contextvars`
  - **SQL:** pgx Aggregation
  - **DSA:** Time Based Key-Value Store (medium)
- [ ] **Day 54 · `contextvars`**
  - **Theory:** [Python `contextvars`](https://docs.python.org/3/library/contextvars.html). *Try:* show two concurrent tasks keeping different tenant values.
  - **Build:** Leak test first: shop B reads shop A's sales (it fails)
  - **SQL:** pgx Aggregation
  - **DSA:** *Review* — redo three problems you found hardest
- [ ] **Day 55 · Global query filters**
  - **Theory:** SQLAlchemy [Session events](https://docs.sqlalchemy.org/en/20/orm/session_events.html), "Adding global WHERE / ON criteria". *Try:* a filter that raises when no tenant is set.
  - **Build:** SQLAlchemy global filter that fails closed when no tenant is set
  - **SQL:** pgx Aggregation
  - **DSA:** Reorder List (medium)
- [ ] **Day 56 · Middleware**
  - **Theory:** [FastAPI: Middleware](https://fastapi.tiangolo.com/tutorial/middleware/). *Try:* a middleware that adds an `X-Request-ID` header.
  - **Build:** DB roles; RLS `ENABLE` + `FORCE`; RLS coverage test for every table
  - **SQL:** pgx Aggregation
  - **DSA:** Remove Nth Node From End of List (medium)
- [ ] **Day 57 · PostgreSQL: WAL and checkpoints**
  - **Theory:** Rogov, Part II. *Try:* compare insert speed with `synchronous_commit` on and off; say what you would lose.
  - **Build:** `Location` (store or warehouse); tenant settings: currency, time zone, tax regime, receipt format
  - **SQL:** pgx Aggregation
  - **DSA:** Copy List with Random Pointer (medium)
- [ ] **Day 58 · Reading for this slice**
  - **Theory:** Tenancy models and RLS in practice: [AWS: Multi-tenant data isolation with PostgreSQL Row Level Security](https://aws.amazon.com/blogs/database/multi-tenant-data-isolation-with-postgresql-row-level-security/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Internal CLI to create a tenant as an idempotent command, run with a separate RLS-bypass role
  - **SQL:** pgx Dates
  - **DSA:** Add Two Numbers (medium)
- [ ] **Day 59 · Reading for this slice**
  - **Theory:** [PostgreSQL: Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) (`ENABLE` vs `FORCE`). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `404` for another tenant's or location's objects
  - **SQL:** pgx Dates
  - **DSA:** Find the Duplicate Number (medium)

### Slice 8 · Staff log in · days 60–67

- [ ] **Day 60 · Password storage**
  - **Theory:** [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). *Try:* hash and verify with `argon2-cffi`.
  - **Build:** Global `User` (phone in E.164) + `Membership` per tenant
  - **SQL:** pgx Dates
  - **DSA:** LRU Cache (medium) — the same idea as a real cache
- [ ] **Day 61 · Sessions and cookies**
  - **Theory:** [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). *Try:* list the cookie flags you will set and why.
  - **Build:** Argon2 password hashing; auth written by hand, no library
  - **SQL:** pgx Dates
  - **DSA:** Lowest Common Ancestor of a BST (medium)
- [ ] **Day 62 · JWT**
  - **Theory:** [jwt.io: Introduction](https://jwt.io/introduction). *Try:* create and verify a token; change one byte and watch it fail.
  - **Build:** Back-office: Redis server-side session in an HttpOnly cookie; React + TypeScript app (Vite) with login and sale list pages, API client generated from OpenAPI
  - **SQL:** pgx Dates
  - **DSA:** *Learn* BFS, *Grokking* ch. 6; Binary Tree Level Order Traversal (medium)
- [ ] **Day 63 · Refresh token rotation**
  - **Theory:** [Auth0: Refresh token rotation](https://auth0.com/docs/secure/tokens/refresh-tokens/refresh-token-rotation). *Try:* draw the reuse-detection flow.
  - **Build:** POS: JWT access + refresh, rotation, reuse detection, tenant claim check
  - **SQL:** pgx Dates
  - **DSA:** Binary Tree Right Side View (medium)
- [ ] **Day 64 · React: components and props**
  - **Theory:** [react.dev: Describing the UI](https://react.dev/learn/describing-the-ui). *Try:* a `ProductCard` component.
  - **Build:** API standards: one error format, `/api/v1/`, OpenAPI docs
  - **SQL:** pgx Dates
  - **DSA:** Count Good Nodes in Binary Tree (medium)
- [ ] **Day 65 · React: state and effects**
  - **Theory:** [react.dev: Managing state](https://react.dev/learn/managing-state). *Try:* a cart with add and remove.
  - **Build:** Middleware order: correlation ID → tenant → auth → error handler
  - **SQL:** pgx Dates
  - **DSA:** Validate Binary Search Tree (medium)
- [ ] **Day 66 · TypeScript basics**
  - **Theory:** [TS handbook: Everyday types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html). *Try:* type the cart from day 47.
  - **Build:** ADR: session vs JWT; access vs refresh token lifetimes; ASGI and blocking calls
  - **SQL:** pgx Dates
  - **DSA:** Kth Smallest Element in a BST (medium)
- [ ] **Day 67 · TanStack Query**
  - **Theory:** [TanStack Query: Overview](https://tanstack.com/query/latest/docs/framework/react/overview). *Try:* load the sales list from your API.
  - **Build:** Invites; append-only audit log
  - **SQL:** pgx Dates
  - **DSA:** Construct Binary Tree from Preorder and Inorder (medium)

### Slice 9 · A cashier can't refund alone · days 68–73

- [ ] **Day 68 · Authorization, RBAC vs ABAC**
  - **Theory:** [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). *Try:* a role × permission table for owner, manager, cashier.
  - **Build:** Permission codes in code, only for existing features: `sale.create`, `sale.refund`, `sale.void`, `sale.discount.manual`, `product.update_price`
  - **SQL:** pgx Dates
  - **DSA:** K Closest Points to Origin (medium)
- [ ] **Day 69 · Step-up authentication**
  - **Theory:** [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html). *Try:* design the manager-PIN approval token.
  - **Build:** `Role` as tenant data; default roles seeded for every tenant
  - **SQL:** pgx Dates
  - **DSA:** Kth Largest Element in an Array (medium)
- [ ] **Day 70 · Networking: DNS and TLS**
  - **Theory:** HPBN ch. 4; [Cloudflare: What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/). *Try:* `dig` your domain; read your certificate chain with `openssl s_client`.
  - **Build:** Permission dependency per endpoint; location-level access
  - **SQL:** pgx Dates
  - **DSA:** Task Scheduler (medium)
- [ ] **Day 71 · Reading for this slice**
  - **Theory:** Deny by default, object-level checks, RBAC vs ABAC: [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Manager approval: request → manager PIN on the same terminal → single-use token bound to the operation and amount, valid 2 minutes
  - **SQL:** pgx Dates
  - **DSA:** Design Twitter (medium)
- [ ] **Day 72 · Reading for this slice**
  - **Theory:** Step-up (re)authentication: [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** PIN hashed with an attempt limit; audit of who requested, who approved and why
  - **SQL:** pgx Strings
  - **DSA:** *Learn* backtracking (NeetCode video); Subsets (medium)
- [ ] **Day 73 · Reading for this slice**
  - **Theory:** A permission as an endpoint dependency: [FastAPI: Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Role × permission × endpoint matrix test
  - **SQL:** pgx Strings
  - **DSA:** Combination Sum (medium)

### Slice 10 · The catalog grows · days 74–81

- [ ] **Day 74 · How B-tree indexes work**
  - **Theory:** [Use The Index, Luke](https://use-the-index-luke.com/), ch. 1. *Try:* `EXPLAIN` a barcode lookup before and after an index.
  - **Build:** Seed 5,000 products and measure search before changing anything
  - **SQL:** pgx Strings
  - **DSA:** Permutations (medium)
- [ ] **Day 75 · Trigram search**
  - **Theory:** [pg\_trgm](https://www.postgresql.org/docs/current/pgtrgm.html). *Try:* find "kola" when the product is "Coca-Cola".
  - **Build:** `Category` tree (ADR: adjacency list, materialized path, `ltree`), `Brand`
  - **SQL:** pgx Strings
  - **DSA:** Subsets II (medium)
- [ ] **Day 76 · Data models: JSONB, EAV, trees**
  - **Theory:** DDIA ch. 2; [ltree](https://www.postgresql.org/docs/current/ltree.html). *Try:* a category tree query with `ltree`.
  - **Build:** `Product` + `ProductVariant` as the sellable SKU; attributes (ADR: EAV, JSONB, separate tables)
  - **SQL:** pgx Strings
  - **DSA:** Combination Sum II (medium)
- [ ] **Day 77 · Barcodes**
  - **Theory:** [GS1: Check digit](https://www.gs1.org/services/how-calculate-check-digit-manually). *Try:* an EAN-13 validator with tests.
  - **Build:** Several barcodes per variant with a type; units; weighted quantity `Decimal(12, 3)`
  - **SQL:** pgx Strings
  - **DSA:** Word Search (medium)
- [ ] **Day 78 · System design: URL shortener**
  - **Theory:** Xu ch. 8. *Try:* design it on paper in 35 minutes, then compare with the chapter.
  - **Build:** Scale barcode parsing and EAN-13 check digit; QR scans routed to barcode search
  - **SQL:** pgx Strings
  - **DSA:** Palindrome Partitioning (medium)
- [ ] **Day 79 · Reading for this slice**
  - **Theory:** How B-tree indexes work: [Use The Index, Luke](https://use-the-index-luke.com/), chapters 1–2; trigram search: [pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `PriceList` + items: retail, wholesale, location prices, price history; price changes audited
  - **SQL:** pgx Strings
  - **DSA:** Letter Combinations of a Phone Number (medium)
- [ ] **Day 80 · Reading for this slice**
  - **Theory:** Data models (relational vs document, EAV vs JSONB): DDIA ch. 2; [PostgreSQL: JSON types](https://www.postgresql.org/docs/current/datatype-json.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Search order: barcode → SKU → name (`pg_trgm`); barcode lookup under 10 ms
  - **SQL:** pgx Recursive
  - **DSA:** Implement Trie (medium)
- [ ] **Day 81 · Reading for this slice**
  - **Theory:** Trees in SQL: [ltree](https://www.postgresql.org/docs/current/ltree.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Archiving: a sold product is never hard-deleted
  - **SQL:** pgx Recursive
  - **DSA:** Design Add and Search Words Data Structure (medium)

### Slice 11 · Stock moves between places · days 82–87

- [ ] **Day 82 · Stock counts and transfers**
  - **Theory:** [Cycle count](https://en.wikipedia.org/wiki/Cycle_count). *Try:* write the count variance formula with sales happening during the count.
  - **Build:** Adjustments with reasons; above a set amount they need approval
  - **SQL:** pgx Recursive
  - **DSA:** *Learn* graphs and DFS (NeetCode video); Number of Islands (medium)
- [ ] **Day 83 · Python: memory and garbage collection**
  - **Theory:** [Python `gc`](https://docs.python.org/3/library/gc.html), [`tracemalloc`](https://docs.python.org/3/library/tracemalloc.html). *Try:* create a reference cycle and find it with `tracemalloc`.
  - **Build:** Stock count session (full and cycle count), snapshot + deltas while selling, variance → approval → adjustments
  - **SQL:** Recyclable and Low Fat Products
  - **DSA:** Max Area of Island (medium)
- [ ] **Day 84 · Reading for this slice**
  - **Theory:** Document state machines and approvals: Cosmic Python [ch. 7](https://www.cosmicpython.com/book/chapter_07_aggregate.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Transfer: request → approval → picking → shipped (in transit) → received; partial receipt and discrepancies
  - **SQL:** Find Customer Referee
  - **DSA:** Clone Graph (medium)
- [ ] **Day 85 · Reading for this slice**
  - **Theory:** Reservations as a race condition: DDIA ch. 7, "Write skew and phantoms" (materializing conflicts). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `reserved` and `available`; held sales reserve stock with an expiry (the release job arrives in slice 18)
  - **SQL:** Big Countries
  - **DSA:** Rotting Oranges (medium)
- [ ] **Day 86 · Reading for this slice**
  - **Theory:** Stock counting practice: [Cycle count](https://en.wikipedia.org/wiki/Cycle_count). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Parallel reservations never exceed `available`
  - **SQL:** Article Views I
  - **DSA:** Pacific Atlantic Water Flow (medium)
- [ ] **Day 87 · PostgreSQL: the planner and statistics**
  - **Theory:** Rogov, Part IV (statistics). *Try:* make the planner ignore an index, then fix it with `ANALYZE`.
  - **Build:** Minimum stock and low-stock flag; movement history with filters
  - **SQL:** Invalid Tweets
  - **DSA:** Surrounded Regions (medium)

### Slice 12 · The app runs on a VPS · days 88–95

- [ ] **Day 88 · Multi-stage Dockerfiles**
  - **Theory:** [Docker: Multi-stage builds](https://docs.docker.com/build/building/multi-stage/). *Try:* compare image size before and after.
  - **Build:** Multi-stage Dockerfile, non-root user, the app built as a wheel
  - **SQL:** Replace Employee ID With The Unique Identifier
  - **DSA:** *Learn* topological sort; Course Schedule (medium)
- [ ] **Day 89 · Twelve-Factor App, I–VI**
  - **Theory:** [12factor.net](https://12factor.net/). *Try:* move every secret into env variables.
  - **Build:** Production Compose: app, Postgres, Redis, reverse proxy with TLS
  - **SQL:** Product Sales Analysis I
  - **DSA:** Course Schedule II (medium)
- [ ] **Day 90 · Twelve-Factor App, VII–XII**
  - **Theory:** [12factor.net](https://12factor.net/). *Try:* list where your dev and prod setups still differ.
  - **Build:** Liveness and readiness endpoints; Compose healthchecks
  - **SQL:** Customer Who Visited but Did Not Make Any Transactions
  - **DSA:** Walls and Gates (medium, premium)
- [ ] **Day 91 · Reverse proxy and TLS**
  - **Theory:** [Caddy docs](https://caddyserver.com/docs/). *Try:* a Caddyfile that proxies to the app.
  - **Build:** Migrations run as a separate step before the app starts
  - **SQL:** Rising Temperature
  - **DSA:** Graph Valid Tree (medium, premium)
- [ ] **Day 92 · GitHub Actions**
  - **Theory:** [GitHub Actions docs](https://docs.github.com/en/actions). *Try:* a workflow that runs ruff and pytest on every PR.
  - **Build:** Postgres backups and one tested restore
  - **SQL:** Average Time of Process per Machine
  - **DSA:** Number of Connected Components in an Undirected Graph (medium, premium)
- [ ] **Day 93 · Testcontainers**
  - **Theory:** [Testcontainers for Python](https://testcontainers-python.readthedocs.io/). *Try:* run your integration tests against a throwaway Postgres.
  - **Build:** CI after the first broken deploy: ruff, mypy, pytest with Testcontainers, Alembic migration check
  - **SQL:** Employee Bonus
  - **DSA:** *Learn* union-find (NeetCode video); Redundant Connection (medium)
- [ ] **Day 94 · The test pyramid**
  - **Theory:** [Martin Fowler: The practical test pyramid](https://martinfowler.com/articles/practical-test-pyramid.html). *Try:* sort your tests into unit, integration, end-to-end.
  - **Build:** Docker image tagged by commit SHA; the deploy pulls that tag
  - **SQL:** Students and Examinations
  - **DSA:** House Robber (medium)
- [ ] **Day 95 · Linux: processes and signals**
  - **Theory:** `man 7 signal`. *Try:* send `SIGTERM` to the app under load; check that it finishes open requests before exiting.
  - **Build:** pre-commit hooks; `tests/README.md` with the test pyramid
  - **SQL:** Managers with at Least 5 Direct Reports
  - **DSA:** House Robber II (medium)

### Slice 13 · The app is safe on the internet · days 96–101

- [ ] **Day 96 · OWASP Top 10**
  - **Theory:** [OWASP Top 10](https://owasp.org/www-project-top-ten/). *Try:* mark which items apply to your API today.
  - **Build:** Sliding-window rate limiting in Redis on login and OTP
  - **SQL:** Confirmation Rate
  - **DSA:** Longest Palindromic Substring (medium)
- [ ] **Day 97 · CSRF, CSP, security headers**
  - **Theory:** OWASP [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [CSP](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html), [HTTP headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html). *Try:* check your site's headers with `curl -I`.
  - **Build:** CSRF for cookie sessions; security headers; `Content-Security-Policy`; CORS with an explicit origin list
  - **SQL:** Not Boring Movies
  - **DSA:** Palindromic Substrings (medium)
- [ ] **Day 98 · OTP and TOTP**
  - **Theory:** [OWASP MFA Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html); [RFC 6238](https://datatracker.ietf.org/doc/html/rfc6238), section 4. *Try:* generate codes with `pyotp` and scan the QR with an authenticator app.
  - **Build:** SQL injection test with hostile input; parametrised queries only
  - **SQL:** Average Selling Price
  - **DSA:** Decode Ways (medium)
- [ ] **Day 99 · Rate limiting algorithms**
  - **Theory:** Alex Xu, *System Design Interview* vol. 1, ch. 4. *Try:* a sliding-window limiter in Redis.
  - **Build:** Phone OTP: hashed, TTL, attempt limit, cooldown, atomic check, enumeration protection
  - **SQL:** Project Employees I
  - **DSA:** Coin Change (medium)
- [ ] **Day 100 · System design: consistent hashing**
  - **Theory:** Xu ch. 5. *Try:* a 30-line hash ring; count the keys that move when a node is added.
  - **Build:** TOTP 2FA for owners and managers
  - **SQL:** Percentage of Users Attended a Contest
  - **DSA:** Maximum Product Subarray (medium)
- [ ] **Day 101 · Reading for this slice**
  - **Theory:** [OWASP Top 10](https://owasp.org/www-project-top-ten/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Least privilege for DB roles and token scopes
  - **SQL:** Queries Quality and Percentage
  - **DSA:** Word Break (medium)

### Slice 14 · A production bug can be traced · days 102–105

- [ ] **Day 102 · Structured logs and error tracking**
  - **Theory:** [structlog](https://www.structlog.org/), [Sentry for Python](https://docs.sentry.io/platforms/python/). *Try:* JSON logs that include the request ID.
  - **Build:** structlog JSON logs with correlation ID, tenant and user; no personal data
  - **SQL:** Monthly Transactions I
  - **DSA:** Longest Increasing Subsequence (medium)
- [ ] **Day 103 · Python: protocols and generics**
  - **Theory:** *Fluent Python* ch. 13 and 15. *Try:* a `Repository[T]` protocol that mypy checks.
  - **Build:** Correlation ID returned in a response header and shown on error pages
  - **SQL:** Immediate Food Delivery II
  - **DSA:** Partition Equal Subset Sum (medium)
- [ ] **Day 104 · Reading for this slice**
  - **Theory:** [structlog docs](https://www.structlog.org/); [Sentry for Python](https://docs.sentry.io/platforms/python/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Sentry for exceptions, release = commit SHA
  - **SQL:** Game Play Analysis IV
  - **DSA:** *Learn* 2D dynamic programming; Unique Paths (medium)
- [ ] **Day 105 · Reading for this slice**
  - **Theory:** Logs vs metrics vs traces: Sam Newman, *Building Microservices* 2nd ed., ch. 10 "From monitoring to observability". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Runbook: from a user's report to the request's logs
  - **SQL:** Number of Unique Subjects Taught by Each Teacher
  - **DSA:** Longest Common Subsequence (medium)

### Slice 15 · 50 cashiers sell at once · days 106–111

- [ ] **Day 106 · ACID and isolation levels**
  - **Theory:** DDIA ch. 7, first half. *Try:* define each ACID letter in one sentence of your own.
  - **Build:** Locust scenario: 50 cashiers selling overlapping products
  - **SQL:** User Activity for the Past 30 Days I
  - **DSA:** Best Time to Buy and Sell Stock with Cooldown (medium)
- [ ] **Day 107 · Isolation anomalies in Postgres**
  - **Theory:** [PostgreSQL: Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html); [Hermitage](https://martin.kleppmann.com/2014/11/25/hermitage-testing-the-i-in-acid.html). *Try:* reproduce a non-repeatable read in two `psql` windows.
  - **Build:** Cause a deadlock on purpose; fix with lock ordering and retry on deadlock
  - **SQL:** Product Sales Analysis III
  - **DSA:** Coin Change II (medium)
- [ ] **Day 108 · MVCC internals**
  - **Theory:** Rogov, [PostgreSQL 14 Internals](https://postgrespro.com/community/books/internals), Part I. *Try:* look at `xmin` and `xmax` before and after an update.
  - **Build:** Pessimistic (`with_for_update`) vs optimistic (version column): implement both, measure, keep one (ADR)
  - **SQL:** Classes More Than 5 Students
  - **DSA:** Target Sum (medium)
- [ ] **Day 109 · Lock internals**
  - **Theory:** *PostgreSQL 14 Internals*, Part III. *Try:* watch `pg_locks` while two transactions wait.
  - **Build:** Isolation lab: lost update, non-repeatable read and phantom at `READ COMMITTED` and `REPEATABLE READ`; the sale under `SERIALIZABLE` with retry
  - **SQL:** Find Followers Count
  - **DSA:** Interleaving String (medium)
- [ ] **Day 110 · Talk: transactions**
  - **Theory:** [Kleppmann, "Transactions: myths, surprises and opportunities"](https://martin.kleppmann.com/2015/09/26/transactions-at-strange-loop.html). *Try:* write down the three ideas that surprised you.
  - **Build:** ACID on the sale: savepoint when a payment adapter fails, constraints, what `COMMIT` waits for (WAL)
  - **SQL:** Biggest Single Number
  - **DSA:** Edit Distance (medium)
- [ ] **Day 111 · Load testing**
  - **Theory:** [Locust quickstart](https://docs.locust.io/en/stable/quickstart.html). *Try:* 10 users hitting `/health`; read p95.
  - **Build:** Results in the README
  - **SQL:** Customers Who Bought All Products
  - **DSA:** *Review* — redo three dynamic programming problems

### Slice 15a · Seed data behaves like a real shop · days 112–120

- [ ] **Day 112 · NumPy arrays and vectorisation**
  - **Theory:** [NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html). *Try:* compute line totals for 1M rows with a loop and with arrays; time both.
  - **Build:** Show the problem first: plot daily sales from the uniform random seed; there is no weekday pattern, no best-seller, nothing to forecast
  - **SQL:** The Number of Employees Which Report to Each Employee
  - **DSA:** *Learn* greedy; Jump Game (medium)
- [ ] **Day 113 · Distributions**
  - **Theory:** PSDS ch. 2. *Try:* show that daily unit sales look like counts (Poisson-like) and basket value is long-tailed.
  - **Build:** `sim/`: a generator driven by one seed, so the same seed gives the same shop
  - **SQL:** Primary Department for Each Employee
  - **DSA:** Jump Game II (medium)
- [ ] **Day 114 · PostgreSQL: join methods**
  - **Theory:** Rogov, Part IV (nested loop, hash, merge). *Try:* get all three for one query by changing data size and indexes.
  - **Build:** Product popularity follows a long tail (a few fast movers, many slow ones); demand per product and day is a count, not a uniform number
  - **SQL:** Triangle Judgement
  - **DSA:** Gas Station (medium)
- [ ] **Day 115 · Reading for this slice**
  - **Theory:** Time series patterns (trend, weekly and yearly seasonality): [Forecasting: Principles and Practice](https://otexts.com/fpp3/), ch. 2. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Weekday and hour-of-day profiles, a yearly season, a slow trend, a few holidays
  - **SQL:** Consecutive Numbers
  - **DSA:** Hand of Straights (medium)
- [ ] **Day 116 · Reading for this slice**
  - **Theory:** Counts and popularity: [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution), [Zipf's law](https://en.wikipedia.org/wiki/Zipf%27s_law). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** One very large tenant and several small ones
  - **SQL:** Product Price at a Given Date
  - **DSA:** Merge Triplets to Form Target Triplet (medium)
- [ ] **Day 117 · Reading for this slice**
  - **Theory:** Reproducible randomness: [NumPy: Random Generator](https://numpy.org/doc/stable/reference/random/generator.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Cashiers with behaviour: most are ordinary, one refunds and voids far too often (the planted case slice 54c must find)
  - **SQL:** Last Person to Fit in the Bus
  - **DSA:** Partition Labels (medium)
- [ ] **Day 118 · Reading for this slice**
  - **Theory:** Bulk loading: [PostgreSQL: Populating a database](https://www.postgresql.org/docs/current/populate.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Two outputs from the same model: bulk history written with `COPY`, and live traffic sent through the API (the Locust scenario from slice 15 reuses it)
  - **SQL:** Count Salary Categories
  - **DSA:** Valid Parenthesis String (medium)
- [ ] **Day 119 · Linux: containers from the inside**
  - **Theory:** [Docker: What is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/); `man 7 namespaces`, `man 7 cgroups`. *Try:* find your container's process on the host and read its memory limit.
  - **Build:** A `sim/truth.json` that records what was planted, so later slices can check they found it
  - **SQL:** Employees Whose Manager Left the Company
  - **DSA:** *Learn* intervals; Insert Interval (medium)
- [ ] **Day 120 · System design: replication and quorums**
  - **Theory:** DDIA ch. 5; Xu ch. 6. *Try:* which of your reads could tolerate a stale replica, and which could not?
  - **Build:** ADR: synthetic generator vs mapping a public retail dataset (M5, Favorita) into the schema
  - **SQL:** Exchange Seats
  - **DSA:** Merge Intervals (medium)

### Slice 16 · Reports stay fast on 10M lines · days 121–128

- [ ] **Day 121 · Storage engines and indexes**
  - **Theory:** DDIA ch. 3. *Try:* explain B-tree vs LSM-tree in two sentences.
  - **Build:** Seed 10M+ sale lines with the slice 15a simulator, one very large tenant
  - **SQL:** Movie Rating
  - **DSA:** Non-overlapping Intervals (medium)
- [ ] **Day 122 · `EXPLAIN ANALYZE`**
  - **Theory:** [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html). *Try:* find a sequential scan in one of your queries and remove it.
  - **Build:** *(continue)* Seed 10M+ sale lines with the slice 15a simulator, one very large tenant
  - **SQL:** Restaurant Growth
  - **DSA:** Meeting Rooms (easy, premium)
- [ ] **Day 123 · Index types**
  - **Theory:** [PostgreSQL: Indexes](https://www.postgresql.org/docs/current/indexes.html). *Try:* one partial index and one covering index with `INCLUDE`.
  - **Build:** `EXPLAIN (ANALYZE, BUFFERS)` and `pg_stat_statements`; composite, partial, covering, BRIN and GIN indexes
  - **SQL:** Friend Requests II: Who Has the Most Friends
  - **DSA:** Meeting Rooms II (medium, premium)
- [ ] **Day 124 · N+1 queries**
  - **Theory:** [SQLAlchemy: Relationship loading](https://docs.sqlalchemy.org/en/20/orm/queryguide/relationships.html). *Try:* count queries for a sales list before and after `selectinload`.
  - **Build:** SQL lab: joins, `EXISTS`, window functions, `FILTER`; one report written three ways
  - **SQL:** Investments in 2016
  - **DSA:** Rotate Image (medium)
- [ ] **Day 125 · Window functions**
  - **Theory:** [PostgreSQL: Window functions](https://www.postgresql.org/docs/current/tutorial-window.html). *Try:* a running total of daily revenue.
  - **Build:** Query counter in tests for N+1; `selectinload` / `joinedload`; lazy loading set to `raise`
  - **SQL:** Department Top Three Salaries
  - **DSA:** Spiral Matrix (medium)
- [ ] **Day 126 · Offset vs keyset pagination**
  - **Theory:** [Use The Index, Luke: Paging through results](https://use-the-index-luke.com/sql/partial-results/fetch-next-page). *Try:* time page 10,000 both ways.
  - **Build:** Offset vs cursor pagination measured at page 10,000; filter and sort whitelist
  - **SQL:** Fix Names in a Table
  - **DSA:** Set Matrix Zeroes (medium)
- [ ] **Day 127 · Partitioning**
  - **Theory:** [PostgreSQL: Partitioning](https://www.postgresql.org/docs/current/ddl-partitioning.html). *Try:* a sales table partitioned by month.
  - **Build:** Monthly partitions for sales; summary tables or materialized views (ADR on denormalization)
  - **SQL:** Patients With a Condition
  - **DSA:** Pow(x, n) (medium)
- [ ] **Day 128 · Profiling**
  - **Theory:** [py-spy](https://github.com/benfred/py-spy), [memray](https://github.com/bloomberg/memray). *Try:* a flame graph of one slow endpoint.
  - **Build:** `py-spy` and `memray`: find one planted bottleneck and one leak
  - **SQL:** Delete Duplicate Emails
  - **DSA:** Multiply Strings (medium)

### Slice 17 · Hot reads stop hitting Postgres · days 129–133

- [ ] **Day 129 · Caching strategies**
  - **Theory:** [AWS: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/). *Try:* list which of your reads are safe to cache and for how long.
  - **Build:** Measure first: which reads repeat (catalog, prices, domains)
  - **SQL:** Second Highest Salary
  - **DSA:** Detect Squares (medium)
- [ ] **Day 130 · Python: descriptors**
  - **Theory:** *Fluent Python* ch. 23. *Try:* a descriptor that validates a non-negative `Decimal`; relate it to how `mapped_column` works.
  - **Build:** Redis cache-aside with TTL and tenant prefix; invalidation on write (ADR vs write-through)
  - **SQL:** Group Sold Products By The Date
  - **DSA:** Sum of Two Integers (medium)
- [ ] **Day 131 · Reading for this slice**
  - **Theory:** [AWS Builders' Library: Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Hit/miss ratio metric
  - **SQL:** List the Products Ordered in a Period
  - **DSA:** Reverse Integer (medium)
- [ ] **Day 132 · Reading for this slice**
  - **Theory:** Cache-aside vs write-through, stampede, eviction (LRU, LFU): the Redis docs on caching and key eviction. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Stampede protection, eviction policy, warm-up after deploy, one tenant's hot price list
  - **SQL:** Find Users With Valid E-Mails
  - **DSA:** *Learn* Dijkstra (NeetCode video); Network Delay Time (medium)
- [ ] **Day 133 · PostgreSQL: streaming replication**
  - **Theory:** [PostgreSQL: Log-shipping standby servers](https://www.postgresql.org/docs/current/warm-standby.html). *Try:* a replica in Compose; measure lag under load.
  - **Build:** Before/after numbers in the README
  - **SQL:** Combine Two Tables
  - **DSA:** Min Cost to Connect All Points (medium)

### Slice 18 · Slow work leaves the request · days 134–141

- [ ] **Day 134 · Queues vs logs**
  - **Theory:** DDIA ch. 11, "Transmitting event streams". *Try:* explain when you'd choose RabbitMQ and when Kafka.
  - **Build:** RabbitMQ + Celery worker and beat in Compose; sync SQLAlchemy session for workers (ADR vs arq, taskiq)
  - **SQL:** Employees Earning More Than Their Managers
  - **DSA:** Cheapest Flights Within K Stops (medium)
- [ ] **Day 135 · Celery tasks**
  - **Theory:** [Celery: Tasks](https://docs.celeryq.dev/en/stable/userguide/tasks.html). *Try:* a task with retries and `acks_late`.
  - **Build:** Tasks carry `tenant_id` and are sent only after commit by the Unit of Work
  - **SQL:** Duplicate Emails
  - **DSA:** Reconstruct Itinerary (hard)
- [ ] **Day 136 · RabbitMQ acks and dead letters**
  - **Theory:** RabbitMQ [Acknowledgements](https://www.rabbitmq.com/docs/confirms), [DLX](https://www.rabbitmq.com/docs/dlx). *Try:* send a poison message to a DLQ.
  - **Build:** Retries with backoff and jitter, `acks_late`, idempotent tasks, separate queues, prefetch as backpressure, DLQ for poison messages
  - **SQL:** Customers Who Never Order
  - **DSA:** Swim in Rising Water (hard)
- [ ] **Day 137 · Retries, backoff, jitter**
  - **Theory:** [AWS: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/). *Try:* a retry helper with full jitter.
  - **Build:** Async product import (CSV/Excel) with progress, error report and upsert (`ON CONFLICT`)
  - **SQL:** Nth Highest Salary
  - **DSA:** Alien Dictionary (hard, premium)
- [ ] **Day 138 · Enqueue after commit**
  - **Theory:** [Brandur: Transactionally staged job drains](https://brandur.org/job-drain). *Try:* show a task that ran for a rolled-back transaction, then fix it.
  - **Build:** Bulk price update
  - **SQL:** Rank Scores
  - **DSA:** Word Ladder (hard)
- [ ] **Day 139 · Distributed locks**
  - **Theory:** [Kleppmann: How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html). *Try:* explain why stock uses a DB lock, not Redis.
  - **Build:** Beat jobs: release expired reservations, low-stock check
  - **SQL:** Department Highest Salary
  - **DSA:** Longest Increasing Path in a Matrix (hard)
- [ ] **Day 140 · Networking: HTTP/2 and HTTP/3**
  - **Theory:** HPBN ch. 12. *Try:* compare `curl --http1.1` and `--http2` against your site.
  - **Build:** OTP and invite sending moved into tasks
  - **SQL:** Game Play Analysis I
  - **DSA:** Distinct Subsequences (hard)
- [ ] **Day 141 · Reading for this slice**
  - **Theory:** Message queues vs logs, at-least-once delivery: DDIA ch. 11, "Transmitting event streams". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Redis distributed lock for single-run jobs (ADR: why stock uses DB locks)
  - **SQL:** Swap Salary
  - **DSA:** Burst Balloons (hard)

### Slice 19 · The database survives many connections · days 142–146

- [ ] **Day 142 · Connection pooling**
  - **Theory:** [PgBouncer: Features](https://www.pgbouncer.org/features.html), [SQLAlchemy: Pooling](https://docs.sqlalchemy.org/en/20/core/pooling.html). *Try:* calculate workers × pool size against `max_connections`.
  - **Build:** Load until the pool runs out and record what breaks
  - **SQL:** Human Traffic of Stadium (hard)
  - **DSA:** Regular Expression Matching (hard)
- [ ] **Day 143 · Full-text search**
  - **Theory:** [PostgreSQL: Full text search](https://www.postgresql.org/docs/current/textsearch.html). *Try:* search that finds a Latin name from a Cyrillic query.
  - **Build:** SQLAlchemy pool size, overflow and timeout tuned
  - **SQL:** Trips and Users (hard)
  - **DSA:** Trapping Rain Water (hard)
- [ ] **Day 144 · System design: partitioning and sharding**
  - **Theory:** DDIA ch. 6. *Try:* how would you shard `sales` by tenant, and what does the largest tenant do to that plan?
  - **Build:** PgBouncer in transaction mode; `SET LOCAL` for the tenant; asyncpg prepared statement fix
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** Minimum Window Substring (hard)
- [ ] **Day 145 · Reading for this slice**
  - **Theory:** [PgBouncer: Features and pooling modes](https://www.pgbouncer.org/features.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Full-text search: `tsvector` + `pg_trgm`, Uzbek Latin and Cyrillic, Russian, transliteration
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** Sliding Window Maximum (hard)
- [ ] **Day 146 · Reading for this slice**
  - **Theory:** [SQLAlchemy: Connection pooling](https://docs.sqlalchemy.org/en/20/core/pooling.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: one very large tenant as a hotspot
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** Largest Rectangle in Histogram (hard)

**Checkpoint · Job-ready backend engineer.** Slices 1–19 are built, deployed and measured. Update your resume and start applying for backend roles; the plan continues alongside the job search.

## Stage 2 · First AI features · days 147–175

LLM calls with structured output, evals in CI, hybrid search, an MCP server.

### Slice 57 · Product descriptions write themselves · days 147–154

- [ ] **Day 147 · How LLMs work and how to call them**
  - **Theory:** Chip Huyen, *AI Engineering*, ch. 1–2. *Try:* call the Claude API and print input and output tokens.
  - **Build:** `modules/ai/llm.py`: one `LLMProvider` port (chat, structured output, embeddings), one real adapter, one fake with recorded responses (ADR on the provider)
  - **SQL:** (own data) design the `llm_calls` table from the slice 57 spec; total cost per day
  - **DSA:** Median of Two Sorted Arrays (hard)
- [ ] **Day 148 · Prompt engineering**
  - **Theory:** *AI Engineering*, ch. 5. *Try:* three prompt versions for one product description.
  - **Build:** Timeouts, retries with jitter and a per-tenant token budget on the adapter
  - **SQL:** (own data) products that still have no description
  - **DSA:** Merge k Sorted Lists (hard)
- [ ] **Day 149 · Tool use and structured output**
  - **Theory:** [Claude docs: Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview). *Try:* get JSON that matches a Pydantic schema.
  - **Build:** Prompts are versioned files, not strings in code
  - **SQL:** (own data) a `CHECK` constraint that validates a `jsonb` field
  - **DSA:** Reverse Nodes in k-Group (hard)
- [ ] **Day 150 · Batch generation and cost**
  - **Theory:** [Claude docs: Batch processing](https://docs.claude.com/en/docs/build-with-claude/batch-processing). *Try:* generate 100 descriptions in Celery; record the cost.
  - **Build:** Output validated against a Pydantic schema; an invalid answer is re-asked once, then failed
  - **SQL:** (own data) cost per tenant and per feature this month
  - **DSA:** Binary Tree Maximum Path Sum (hard)
- [ ] **Day 151 · Human review**
  - **Theory:** *AI Engineering*, ch. 10 (user feedback). *Try:* an approve/reject screen for drafts.
  - **Build:** `llm_calls` table: tenant, feature, prompt version, model, tokens in and out, cost, latency
  - **SQL:** (own data) approval rate per prompt version
  - **DSA:** Serialize and Deserialize Binary Tree (hard)
- [ ] **Day 152 · Python: class metaprogramming**
  - **Theory:** *Fluent Python* ch. 24. *Try:* a registry of event classes built with `__init_subclass__`.
  - **Build:** Bulk generation as Celery tasks through the provider's batch API; progress and cost per job
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** Find Median from Data Stream (hard)
- [ ] **Day 153 · Reading for this slice**
  - **Theory:** Chip Huyen, *AI Engineering*, ch. 1–2 (how models work, tokens, sampling) and ch. 5 (prompt engineering). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Drafts wait for a person: approve, edit or reject in the back-office; nothing is published automatically
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** N-Queens (hard)
- [ ] **Day 154 · Reading for this slice**
  - **Theory:** [Claude docs: Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview), [Batch processing](https://docs.claude.com/en/docs/build-with-claude/batch-processing). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Token counts for Uzbek (Latin and Cyrillic) and Russian text measured, and the cost model written down
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** Word Search II (hard)

### Slice 58 · A prompt change can't quietly get worse · days 155–161

- [ ] **Day 155 · Why evals**
  - **Theory:** [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/). *Try:* write 20 golden examples.
  - **Build:** Show the trigger: change the prompt, eyeball three outputs, ship; then find what broke in the other 200
  - **SQL:** (own data) `eval_results` table; pass rate per run
  - **DSA:** Minimum Interval to Include Each Query (hard)
- [ ] **Day 156 · Evaluation methodology**
  - **Theory:** *AI Engineering*, ch. 3. *Try:* code checks for length and banned claims.
  - **Build:** A golden set of 50–100 products with what a good description must and must not contain
  - **SQL:** (own data) compare two eval runs with a `FULL JOIN`
  - **DSA:** *Review* — arrays, hashing, two pointers
- [ ] **Day 157 · LLM-as-judge**
  - **Theory:** *AI Engineering*, ch. 4. *Try:* a judge prompt with a rubric; compare it with your own labels.
  - **Build:** Code checks first: length, language, banned claims, facts present in the input
  - **SQL:** (own data) agreement rate between the judge and you
  - **DSA:** *Review* — sliding window and stacks
- [ ] **Day 158 · Evals in CI**
  - **Theory:** your slice 58 spec. *Try:* make CI fail when the pass rate drops.
  - **Build:** LLM-as-judge with a rubric; its agreement with your own labels measured once
  - **SQL:** (own data) cases that passed last run and fail now
  - **DSA:** *Review* — binary search
- [ ] **Day 159 · PostgreSQL: backup and point-in-time recovery**
  - **Theory:** [PostgreSQL: Continuous archiving and PITR](https://www.postgresql.org/docs/current/continuous-archiving.html). *Try:* restore to one minute before a deliberate `DELETE`.
  - **Build:** `eval_results` per run; a diff of cases that passed before and fail now
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — linked lists
- [ ] **Day 160 · Reading for this slice**
  - **Theory:** [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** CI runs the evals against the fake on every PR and against the real provider nightly; a lower pass rate blocks the merge
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 161 · Reading for this slice**
  - **Theory:** *AI Engineering*, ch. 3 (evaluation methodology) and ch. 4 (evaluating AI systems). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Cost and latency reported next to quality
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — trees

### Slice 59 · Search understands meaning · days 162–168

- [ ] **Day 162 · Embeddings**
  - **Theory:** *AI Engineering*, ch. 6 (retrieval part). *Try:* embed 50 products and look at nearest neighbours.
  - **Build:** Label 30–50 queries with the products they should find, including transliterated and misspelled ones; measure the slice 19 search on them first
  - **SQL:** (own data) top 5 similar products with the pgvector `<=>` operator
  - **DSA:** *Review* — heaps
- [ ] **Day 163 · Vector indexes**
  - **Theory:** [pgvector](https://github.com/pgvector/pgvector) (HNSW vs IVFFlat). *Try:* an HNSW index; compare speed and recall.
  - **Build:** `product_embeddings` in pgvector, filled by a Celery task on product change, never inside the request
  - **SQL:** (own data) `EXPLAIN` a vector query with and without the index
  - **DSA:** *Mock*
- [ ] **Day 164 · Hybrid search**
  - **Theory:** [Anthropic: Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval). *Try:* merge full-text and vector results with RRF.
  - **Build:** HNSW index; recall against exact search and speed, measured
  - **SQL:** (own data) RRF in one query with two CTEs
  - **DSA:** *Review* — backtracking
- [ ] **Day 165 · Retrieval metrics**
  - **Theory:** recall@k and MRR (*AI Engineering*, ch. 6). *Try:* label 30 queries.
  - **Build:** Hybrid search: full-text and vector results merged with reciprocal rank fusion; every query filtered by `tenant_id`
  - **SQL:** (own data) recall@5 from a results table
  - **DSA:** *Review* — tries
- [ ] **Day 166 · Linux: debugging a live process**
  - **Theory:** `ss`, `lsof`, `strace`, `curl -v`. *Try:* find which process holds port 5432 and which files the app has open.
  - **Build:** recall@5 and MRR before and after, in the README; if hybrid doesn't win, the ADR says so
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 167 · Reading for this slice**
  - **Theory:** *AI Engineering*, ch. 6 (retrieval); [pgvector](https://github.com/pgvector/pgvector) (HNSW vs IVFFlat). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** "Similar products" from the same embeddings
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — graphs
- [ ] **Day 168 · Reading for this slice**
  - **Theory:** [Anthropic: Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) (hybrid search and rank fusion). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: pgvector vs a dedicated vector database; a hosted embedding API vs a local model
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — advanced graphs

### Slice 56 · An assistant works the shop through tools · days 169–175

- [ ] **Day 169 · MCP concepts**
  - **Theory:** [Model Context Protocol docs](https://modelcontextprotocol.io/). *Try:* run `shop_mcp_server.py` and call each tool in MCP Inspector.
  - **Build:** `mcp/shop_mcp_server.py`: read tools (search products, stock for a variant, today's sales) and one write tool (create a held draft sale; an online order once slice 32 exists)
  - **SQL:** (own data) tool-call counts per tool from a log table
  - **DSA:** *Mock*
- [ ] **Day 170 · MCP servers in production**
  - **Theory:** [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (transports, auth). *Try:* a token that limits the server to one tenant.
  - **Build:** The server calls the public API, never the database; every write sends an `Idempotency-Key`
  - **SQL:** (own data) orders created by agents vs by people, per day
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 171 · Connecting to Claude and ChatGPT**
  - **Theory:** [Claude: Custom connectors with remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp). *Try:* add your server as a connector and order through chat.
  - **Build:** A token scoped to one tenant and to a permission set; the user's RBAC decides what a tool may do
  - **SQL:** (own data) idempotency keys used more than once by agents
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 172 · System design: consistency and CAP**
  - **Theory:** DDIA ch. 9, first half. *Try:* place the core, the tenant replica and the offline POS on the consistency spectrum, with one reason each.
  - **Build:** Local (stdio) transport first, then remote over HTTPS behind the slice 13 rate limits
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 173 · Reading for this slice**
  - **Theory:** [Model Context Protocol docs](https://modelcontextprotocol.io/); [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Every tool call in the audit log with the actor marked as an agent
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — greedy
- [ ] **Day 174 · Reading for this slice**
  - **Theory:** [Claude: Custom connectors with remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Connected to one AI client as a custom connector; the whole flow tested in MCP Inspector
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — intervals
- [ ] **Day 175 · Reading for this slice**
  - **Theory:** Excessive agency: [OWASP Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: MCP server vs a bespoke tool schema per client
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*

## Stage 3 · Business domain the models need · days 176–200

Cost, promotions, customers and profit.

### Slice 20 · Goods arrive from suppliers · days 176–182

- [ ] **Day 176 · Inventory costing: WAC vs FIFO**
  - **Theory:** [AccountingCoach: Inventory and COGS](https://www.accountingcoach.com/inventory-and-cost-of-goods-sold/explanation). *Try:* compute WAC after three receipts at different prices.
  - **Build:** `Supplier` with contacts and payment terms
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — math and geometry
- [ ] **Day 177 · Accounting for developers**
  - **Theory:** [Modern Treasury, part I](https://www.moderntreasury.com/journal/accounting-for-developers-part-i). *Try:* list the accounts a sale touches.
  - **Build:** PO states `draft → pending_approval → approved → sent → partially_received → received → closed / cancelled`
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 178 · System design: notification system**
  - **Theory:** Xu ch. 10. *Try:* design it, then compare with your slice 29 spec.
  - **Build:** Approval by amount (`purchase.approve`)
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
- [ ] **Day 179 · Reading for this slice**
  - **Theory:** Inventory costing (WAC vs FIFO), COGS: [AccountingCoach: Inventory and cost of goods sold](https://www.accountingcoach.com/inventory-and-cost-of-goods-sold/explanation). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Goods receipt: partial, short and excess goods, batches and expiry dates, stock movements
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — your three weakest patterns
- [ ] **Day 180 · Reading for this slice**
  - **Theory:** Payables as a ledger: [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Weighted average cost recalculated on receipt with a lock for parallel receipts (ADR: WAC vs FIFO); sales now snapshot real cost
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*
- [ ] **Day 181 · Reading for this slice**
  - **Theory:** Procure-to-pay flow and three-way matching (PO, receipt, invoice): any ERP procurement guide. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Returns to supplier
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 182 · System design: chat system**
  - **Theory:** Xu ch. 12. *Try:* design it; reuse what slice 33 taught you about WebSockets.
  - **Build:** Payables ledger: invoice from receipt, partial payments, balance
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*

### Slice 21 · Promotions apply automatically · days 183–190

- [ ] **Day 183 · Strategy pattern**
  - **Theory:** [Refactoring.Guru: Strategy](https://refactoring.guru/design-patterns/strategy). *Try:* one class per promotion type.
  - **Build:** Pricing engine as a pure function: cart + rules in, prices out, no DB queries inside
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 184 · Pure core, effects at the edges**
  - **Theory:** Gary Bernhardt, ["Boundaries"](https://www.destroyallsoftware.com/talks/boundaries). *Try:* a pricing function with no database access.
  - **Build:** Price resolution order (ADR): customer price → location → customer group → retail
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 185 · Property-based testing**
  - **Theory:** [Hypothesis docs](https://hypothesis.readthedocs.io/). *Try:* a property: discount never exceeds the line total.
  - **Build:** `Promotion` conditions (products, category, brand, location, group, minimum, dates, weekdays, time) and benefits (percent, fixed, fixed price, free item)
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — two pointers
- [ ] **Day 186 · Design doc: 100× tenants**
  - **Theory:** *Try:* two pages on what breaks first in your project at 100× the tenants, and the order you would fix it.
  - **Build:** Buy X Get Y; happy hour in the tenant's time zone
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 187 · Reading for this slice**
  - **Theory:** [Refactoring.Guru: Strategy pattern](https://refactoring.guru/design-patterns/strategy). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Stacking rules with a deterministic result
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — sliding window
- [ ] **Day 188 · Reading for this slice**
  - **Theory:** Pure core, effects at the edges: Gary Bernhardt, ["Boundaries" talk](https://www.destroyallsoftware.com/talks/boundaries). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Coupons and promo codes; limits with atomic `UPDATE ... WHERE used < limit`, returned on void
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — stacks
- [ ] **Day 189 · Reading for this slice**
  - **Theory:** Property-based testing: [Hypothesis docs](https://hypothesis.readthedocs.io/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Receipt discount allocated across lines (largest remainder)
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 190 · Reading for this slice**
  - **Theory:** [Largest remainder method](https://en.wikipedia.org/wiki/Largest_remainder_method). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Applied promotions snapshotted on lines; `hypothesis` property tests
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — binary search

### Slice 22 · Regular customers earn and owe · days 191–195

- [ ] **Day 191 · Immutable money ledgers**
  - **Theory:** [Square: Books](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/). *Try:* model loyalty points as a ledger.
  - **Build:** `Customer` (phone unique per tenant), groups, purchase history; attach to a sale
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — linked lists
- [ ] **Day 192 · Credit limits under concurrency**
  - **Theory:** DDIA ch. 7, "Write skew and phantoms" (reread). *Try:* show two terminals exceeding a credit limit, then fix it with a row lock.
  - **Build:** Points ledger: earn, spend, expire, reversed on refund
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 193 · Mock: design a ride dispatch service**
  - **Theory:** *Try:* 45 minutes out loud, recorded; list three things you would say differently.
  - **Build:** Store credit ledger: top-up, POS payment method, refunds to balance
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — trees
- [ ] **Day 194 · Reading for this slice**
  - **Theory:** Credit limit as write skew: DDIA ch. 7, "Write skew and phantoms". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Customer credit with a limit; the account row is locked so two terminals can't exceed it
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — heaps
- [ ] **Day 195 · Reading for this slice**
  - **Theory:** Points and store credit as liabilities in a ledger: [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Debt repayment; customer statement
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*

### Slice 23 · The owner sees profit · days 196–200

- [ ] **Day 196 · Debits and credits**
  - **Theory:** [AccountingCoach: Debits and credits](https://www.accountingcoach.com/debits-and-credits/explanation). *Try:* write the entries for a cash sale and a refund.
  - **Build:** Payment transaction ledger: sales, refunds, supplier and customer payments, expenses
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — graphs
- [ ] **Day 197 · Mock: design offline sync for a POS**
  - **Theory:** *Try:* 45 minutes out loud, without your notes from slice 25.
  - **Build:** Cash balance per location and shift
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — backtracking
- [ ] **Day 198 · Reading for this slice**
  - **Theory:** Debits, credits, AR and AP: [AccountingCoach: Debits and credits](https://www.accountingcoach.com/debits-and-credits/explanation). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Expenses with categories
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
- [ ] **Day 199 · Reading for this slice**
  - **Theory:** [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Revenue, COGS from sale snapshots, gross profit by period and location
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 200 · Reading for this slice**
  - **Theory:** [PostgreSQL: Window functions](https://www.postgresql.org/docs/current/tutorial-window.html) for aging buckets. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** AR and AP aging: 0–30, 31–60, 61–90, 90+ days
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — 2D dynamic programming

## Stage 4 · Events and first services · days 201–228

Outbox and Kafka, resilient adapters, the Analytics read model, tracing and metrics.

### Slice 26 · Modules stop reaching into each other · days 201–203

- [ ] **Day 201 · Coupling and abstractions**
  - **Theory:** Cosmic Python [ch. 3](https://www.cosmicpython.com/book/chapter_03_abstractions.html). *Try:* find one cross-module import you should remove.
  - **Build:** `import-linter` contracts for every module
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 202 · Bounded contexts**
  - **Theory:** Vlad Khononov, *Learning Domain-Driven Design*, ch. 3. *Try:* draw your modules as bounded contexts.
  - **Build:** Modules call each other only through service interfaces
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — greedy
- [ ] **Day 203 · Enforcing module boundaries**
  - **Theory:** [import-linter](https://import-linter.readthedocs.io/). *Try:* one contract that fails on a forbidden import.
  - **Build:** Cross-module JOINs and FKs removed toward parts that will be extracted
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — intervals

### Slice 27 · Side effects after a sale are never lost · days 204–211

- [ ] **Day 204 · The log**
  - **Theory:** [Jay Kreps: The Log](https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). *Try:* summarise the article in five sentences.
  - **Build:** RFC: Kafka vs RabbitMQ for domain events
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 205 · Outbox and idempotent consumers**
  - **Theory:** microservices.io: [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html), [Idempotent consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html). *Try:* sketch the outbox table and the relay loop.
  - **Build:** Outbox table written in the sale transaction; relay with `FOR UPDATE SKIP LOCKED`
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — tries
- [ ] **Day 206 · Schema evolution**
  - **Theory:** DDIA ch. 4. *Try:* write the rules for when an event needs a new version.
  - **Build:** Envelope: `event_id`, `type`, `version`, `tenant_id`, `occurred_at`, `correlation_id`, `payload`
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — advanced graphs
- [ ] **Day 207 · Kafka design**
  - **Theory:** [Kafka documentation: Design](https://kafka.apache.org/documentation/#design). *Try:* explain partitions, offsets and consumer groups in your own words.
  - **Build:** Events: `sale.completed.v1`, `sale.refunded.v1`, `stock.changed.v1`, `stock.low.v1`, `customer.created.v1`
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 208 · Events between services**
  - **Theory:** Cosmic Python [ch. 11](https://www.cosmicpython.com/book/chapter_11_external_events.html). *Try:* list which `sale.*` events other services need.
  - **Build:** Kafka (KRaft) in Compose, partitioned by `tenant_id`
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — math and geometry
- [ ] **Day 209 · Reading for this slice**
  - **Theory:** [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html), [Idempotent consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html); Chris Richardson, *Microservices Patterns*, ch. 3. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Inbox pattern for consumers; ADR on delivery semantics and the sync vs async boundary
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 210 · Reading for this slice**
  - **Theory:** [Jay Kreps: The Log](https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying); DDIA ch. 11. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Versioning rules: optional fields vs a new version with parallel consumers
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*
- [ ] **Day 211 · Reading for this slice**
  - **Theory:** Event versioning and compatibility: DDIA ch. 4 "Encoding and evolution". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** CI builds several images
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — your three weakest patterns

### Slice 28 · A failing provider doesn't stop sales · days 212–215

- [ ] **Day 212 · Stability antipatterns**
  - **Theory:** Michael Nygard, *Release It!* 2nd ed., ch. 4. *Try:* list three ways a slow payment provider could take down sales.
  - **Build:** Ports `PaymentProvider`, `FiscalProvider`, `SmsProvider`, `ReceiptPrinter` in `modules/integrations`, each with a fake
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — your three weakest patterns
- [ ] **Day 213 · Stability patterns**
  - **Theory:** *Release It!* ch. 5. *Try:* pick a timeout for each external call.
  - **Build:** Timeouts, retries with jitter, circuit breaker, bulkhead per provider
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 214 · Circuit breakers**
  - **Theory:** [Martin Fowler: CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html). *Try:* a breaker with closed, open and half-open states.
  - **Build:** Graceful degradation: card shows as unavailable, cash still works
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 215 · SSRF**
  - **Theory:** [OWASP SSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html). *Try:* reject a webhook URL that resolves to `127.0.0.1`.
  - **Build:** Outbound webhooks to tenants: signature, retries, delivery log, SSRF check
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — arrays and hashing

### Slice 31 · Dashboards don't slow sales · days 216–222

- [ ] **Day 216 · CQRS**
  - **Theory:** [Martin Fowler: CQRS](https://martinfowler.com/bliki/CQRS.html); Cosmic Python [ch. 12](https://www.cosmicpython.com/book/chapter_12_cqrs.html). *Try:* design the analytics read model for "today's revenue".
  - **Build:** `services/analytics`: FastAPI, own Postgres, Alembic
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — two pointers
- [ ] **Day 217 · Column-oriented storage**
  - **Theory:** DDIA ch. 3, "Column-oriented storage". *Try:* explain why analytics queries love columns.
  - **Build:** Kafka consumer, offset committed after the write, replay from the start
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 218 · Contract testing**
  - **Theory:** [Pact docs](https://docs.pact.io/). *Try:* a consumer pact for `sale.completed.v1`.
  - **Build:** Idempotent projections by `event_id`; late events; refunds correcting figures
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — sliding window
- [ ] **Day 219 · Reading for this slice**
  - **Theory:** [Martin Fowler: CQRS](https://martinfowler.com/bliki/CQRS.html); Cosmic Python [ch. 12](https://www.cosmicpython.com/book/chapter_12_cqrs.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** JWT through JWKS; Pact contract tests
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — stacks
- [ ] **Day 220 · Reading for this slice**
  - **Theory:** Consumers, offsets, replay: [Kafka documentation: Design](https://kafka.apache.org/documentation/#design). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Dashboard: today's revenue, profit, receipts, average receipt, share of returns
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*
- [ ] **Day 221 · Reading for this slice**
  - **Theory:** Column-oriented storage: DDIA ch. 3. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Sales by location, cashier, category and hour; top customers; dead stock; turnover; ABC
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — binary search
- [ ] **Day 222 · Reading for this slice**
  - **Theory:** Contract tests: [Pact docs](https://docs.pact.io/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Runs beside the monolith's reports until the numbers match, then takes over
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — linked lists

### Slice 34 · One sale is followed across services · days 223–228

- [ ] **Day 223 · Monitoring**
  - **Theory:** [SRE book: Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/). *Try:* pick the four golden signals for the sale endpoint.
  - **Build:** OpenTelemetry across FastAPI, Django, SQLAlchemy, httpx, Celery, Kafka, RabbitMQ
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 224 · SLOs and alerting**
  - **Theory:** [SRE book: SLOs](https://sre.google/sre-book/service-level-objectives/), [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/). *Try:* write an SLO for sale completion.
  - **Build:** Prometheus RED and business metrics, outbox backlog, consumer lag, DLQ size
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — trees
- [ ] **Day 225 · OpenTelemetry**
  - **Theory:** [OpenTelemetry concepts](https://opentelemetry.io/docs/concepts/). *Try:* one trace across two services.
  - **Build:** Loki for logs; Grafana dashboard per service
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — tries
- [ ] **Day 226 · Postmortems**
  - **Theory:** [SRE book: Postmortem culture](https://sre.google/sre-book/postmortem-culture/). *Try:* a postmortem for a bug you had.
  - **Build:** SLIs and SLOs for sale completion; error budget
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 227 · Reading for this slice**
  - **Theory:** Google SRE book: [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/), [Service level objectives](https://sre.google/sre-book/service-level-objectives/), [Postmortem culture](https://sre.google/sre-book/postmortem-culture/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Symptom-based alerts with runbooks; synthetic checks
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — heaps
- [ ] **Day 228 · Reading for this slice**
  - **Theory:** [SRE workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Chaos experiments with postmortems
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — backtracking

## Stage 5 · Forecast baseline · days 229–232

The number every model must beat.

### Slice 43 · The system suggests what to buy · days 229–232

- [ ] **Day 229 · Forecast accuracy**
  - **Theory:** [Forecasting: Principles and Practice](https://otexts.com/fpp3/), ch. 5. *Try:* compute WAPE for a naive forecast.
  - **Build:** `modules/planning`: demand history from sales
  - **SQL:** (own data) daily sales with zero-sales days filled in
  - **DSA:** *Mock*
- [ ] **Day 230 · Exponential smoothing**
  - **Theory:** *fpp3*, ch. 8. *Try:* smooth a week of fake daily sales.
  - **Build:** Baseline forecast (exponential smoothing); reorder point and safety stock
  - **SQL:** (own data) 7-day moving average of sales with a window frame
  - **DSA:** *Review* — graphs
- [ ] **Day 231 · Reorder point and safety stock**
  - **Theory:** [Reorder point](https://en.wikipedia.org/wiki/Reorder_point), [Safety stock](https://en.wikipedia.org/wiki/Safety_stock). *Try:* the reorder point for one product.
  - **Build:** Suggested POs and transfers as drafts; never buys what is already on order
  - **SQL:** (own data) average daily demand per variant over the last 28 days
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 232 · Reading for this slice**
  - **Theory:** Hyndman and Athanasopoulos, [Forecasting: Principles and Practice](https://otexts.com/fpp3/) (free), ch. 5 "The forecaster's toolbox" and ch. 8 "Exponential smoothing". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `replenishment.suggested.v1`
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*

## Stage 6 · Data engineering · days 233–270

Lakehouse, CDC, warehouse with dbt, quality gates, a Spark lab.

### Slice 48a · Every event is kept and can be queried · days 233–239

- [ ] **Day 233 · Batch processing**
  - **Theory:** DDIA ch. 10. *Try:* explain MapReduce with a sales-by-day example.
  - **Build:** Show the trigger: one question the slice 31 projections can't answer without a replay
  - **SQL:** (own data) each customer's first-purchase month (cohorts)
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 234 · Storage for data engineering**
  - **Theory:** Joe Reis and Matt Housley, *Fundamentals of Data Engineering*, ch. 6. *Try:* compare a warehouse, a lake and a lakehouse in a table.
  - **Build:** `data/`: MinIO buckets `bronze/`, `silver/`; Parquet partitioned by `tenant_id` and date; money as `DECIMAL`
  - **SQL:** (own data) RFM scores with `NTILE`
  - **DSA:** *Review* — greedy
- [ ] **Day 235 · Ingestion**
  - **Theory:** *Fundamentals of Data Engineering*, ch. 7. *Try:* decide batch vs streaming for each source.
  - **Build:** Kafka → Bronze consumer in micro-batches, at-least-once; raw envelopes kept as they arrived
  - **SQL:** (own data) ABC analysis with a cumulative revenue share
  - **DSA:** *Mock*
- [ ] **Day 236 · Reading for this slice**
  - **Theory:** DDIA ch. 10 "Batch processing". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Silver job: deduplicate by `event_id`, cast types, handle late events
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — intervals
- [ ] **Day 237 · Reading for this slice**
  - **Theory:** Joe Reis and Matt Housley, *Fundamentals of Data Engineering*, ch. 6 "Storage" and ch. 7 "Ingestion". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** The same 10M lines as JSON, Avro and Parquet: size, write time, time to read two columns
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 238 · Reading for this slice**
  - **Theory:** [Apache Parquet docs](https://parquet.apache.org/docs/): row groups, column pruning, predicate pushdown. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** DuckDB notebook answering three questions straight from the lake; pandas vs Polars at 10M rows
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 239 · Reading for this slice**
  - **Theory:** [DuckDB docs](https://duckdb.org/docs/): reading Parquet and S3. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: lakehouse vs "a bigger Postgres" vs "only ClickHouse"
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — arrays and hashing

### Slice 48b · Any day can be rebuilt · days 240–246

- [ ] **Day 240 · Apache Iceberg**
  - **Theory:** [Iceberg docs](https://iceberg.apache.org/docs/latest/). *Try:* create a table with `pyiceberg` and query it with DuckDB.
  - **Build:** Show the trigger: kill the Silver job halfway and rerun it; count the duplicates and partial files
  - **SQL:** (own data) products often bought together (self-join on receipts)
  - **DSA:** *Review* — two pointers
- [ ] **Day 241 · Airflow**
  - **Theory:** [Airflow core concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html). *Try:* a DAG that reloads one day's partition.
  - **Build:** Iceberg tables with a Postgres catalog (ADR vs Delta, Hudi); atomic commit per partition
  - **SQL:** (own data) deduplicate events by `event_id` with `DISTINCT ON`
  - **DSA:** *Mock*
- [ ] **Day 242 · Reading for this slice**
  - **Theory:** [Apache Iceberg docs](https://iceberg.apache.org/docs/latest/): snapshots, schema evolution, time travel. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Every job overwrites whole partitions by run ID, so a rerun gives identical counts and checksums
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — sliding window
- [ ] **Day 243 · Reading for this slice**
  - **Theory:** [Airflow core concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Airflow DAGs with small idempotent tasks, retries, a data interval per run; no business logic in DAG files
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — stacks
- [ ] **Day 244 · Reading for this slice**
  - **Theory:** Idempotent, re-runnable jobs: *Fundamentals of Data Engineering* ch. 2 (orchestration undercurrent). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Backfill of one month from the CLI, reading a replica or Kafka, never the primary
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 245 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Time travel: "what did Silver say yesterday at 09:00?"; small-file compaction
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — binary search
- [ ] **Day 246 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Runbooks: a DAG failed at 03:00; rerun one partition; backfill a month
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — linked lists

### Slice 48c · Dimensions change and the lake notices · days 247–252

- [ ] **Day 247 · Change data capture**
  - **Theory:** [Debezium PostgreSQL connector](https://debezium.io/documentation/reference/stable/connectors/postgresql.html); [PostgreSQL: Logical replication](https://www.postgresql.org/docs/current/logical-replication.html). *Try:* stream product changes to Kafka.
  - **Build:** Show the trigger: rename a product; the lake still shows only the old name, because events carry facts and not dimension rows
  - **SQL:** (own data) price at the time of each sale with an as-of join
  - **DSA:** *Mock*
- [ ] **Day 248 · Reading for this slice**
  - **Theory:** [Debezium PostgreSQL connector](https://debezium.io/documentation/reference/stable/connectors/postgresql.html); [PostgreSQL: Logical replication](https://www.postgresql.org/docs/current/logical-replication.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Debezium on a publication limited to dimension tables (products, variants, categories, customers, locations)
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — trees
- [ ] **Day 249 · Reading for this slice**
  - **Theory:** Change data capture and derived data: DDIA ch. 11 "Databases and streams". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Topics `cdc.core.<table>` → Bronze → Silver, deduplicated by primary key and LSN
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — tries
- [ ] **Day 250 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Replication slot lag monitored; a drill where the consumer stops and the WAL grows until the alert fires
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 251 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** The initial snapshot of an existing table
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — heaps
- [ ] **Day 252 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** ADR: outbox events vs CDC, what each carries and why both exist
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — backtracking

### Slice 49 · Revenue in the warehouse equals the ledger · days 253–258

- [ ] **Day 253 · Dimensional modelling**
  - **Theory:** Ralph Kimball, *The Data Warehouse Toolkit* 3rd ed., ch. 1–2. *Try:* list the facts and dimensions in your sales data.
  - **Build:** Star schema: sale facts; product, customer, location and date dimensions; the grain of every fact written down first
  - **SQL:** (own data) gaps and islands — consecutive days a product was sold out
  - **DSA:** *Mock*
- [ ] **Day 254 · Retail sales schema**
  - **Theory:** *The Data Warehouse Toolkit*, ch. 3. *Try:* draw the star schema for your shop.
  - **Build:** SCD Type 2 for products
  - **SQL:** (own data) median basket size with `percentile_cont`
  - **DSA:** *Review* — graphs
- [ ] **Day 255 · dbt**
  - **Theory:** [dbt docs](https://docs.getdbt.com/docs/introduction). *Try:* one staging model with `not_null` and `unique` tests.
  - **Build:** dbt models, tests, snapshots, incremental loads, docs
  - **SQL:** (own data) sales by location and category with `ROLLUP`
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 256 · Reading for this slice**
  - **Theory:** Ralph Kimball, *The Data Warehouse Toolkit* 3rd ed., ch. 1–2 and ch. 3 "Retail sales". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Gold revenue reconciles to the GL to the tiyin (to the slice 23 profit report until slice 40 exists)
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 257 · Reading for this slice**
  - **Theory:** [dbt docs](https://docs.getdbt.com/docs/introduction); *Fundamentals of Data Engineering* ch. 8 "Queries, modeling, and transformation". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** dbt in CI and nightly from Airflow; the Analytics dashboard reads Gold
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 258 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** The same marts on one managed warehouse (BigQuery sandbox or a Snowflake trial): load, run, compare time and cost (ADR)
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — greedy

### Slice 51 · Bad data never reaches Gold · days 259–265

- [ ] **Day 259 · Schema compatibility**
  - **Theory:** [Confluent: Schema evolution](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html). *Try:* classify three event changes as backward-compatible or not.
  - **Build:** Schema registry; a breaking event change fails the core's CI
  - **SQL:** (own data) full category path with a recursive CTE
  - **DSA:** *Mock*
- [ ] **Day 260 · Data lineage**
  - **Theory:** [OpenLineage docs](https://openlineage.io/docs/). *Try:* trace where Gold revenue comes from.
  - **Build:** Data contracts; quality tests; quarantine for bad rows
  - **SQL:** (own data) `EXPLAIN` your slowest report, add an index, compare
  - **DSA:** *Review* — intervals
- [ ] **Day 261 · Reading for this slice**
  - **Theory:** [Confluent: Schema evolution and compatibility](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Volume check: rows per tenant per day against a rolling baseline
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 262 · Reading for this slice**
  - **Theory:** [OpenLineage docs](https://openlineage.io/docs/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** PII pseudonymised between Bronze and Silver; deletion requests reach every layer
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
- [ ] **Day 263 · Reading for this slice**
  - **Theory:** Data management and quality: *Fundamentals of Data Engineering* ch. 2 "The data engineering lifecycle" (undercurrents). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Warehouse access: a role per consumer (analyst, ML, assistant), row-level security by `tenant_id`, masked PII columns
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 264 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Retention per layer with lifecycle rules; storage per tenant as a metric
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — two pointers
- [ ] **Day 265 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Lineage with OpenLineage; freshness SLOs with alerts and runbooks
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*

### Slice 50 · Big aggregates run in minutes · days 266–270

- [ ] **Day 266 · Stream processing**
  - **Theory:** DDIA ch. 11, second half. *Try:* list what changes when sales arrive late.
  - **Build:** PySpark batch jobs: shuffle, skew, salting, AQE, broadcast joins
  - **SQL:** (own data) monthly retention table by cohort
  - **DSA:** *Review* — sliding window
- [ ] **Day 267 · Spark tuning**
  - **Theory:** *Learning Spark* 2nd ed., ch. 7. *Try:* find the skewed key in a sales aggregate.
  - **Build:** Structured Streaming "sales per minute" with windows and watermarks
  - **SQL:** (own data) sales per weekday as columns with `FILTER`
  - **DSA:** *Review* — stacks
- [ ] **Day 268 · Structured Streaming**
  - **Theory:** *Learning Spark*, ch. 8; [Spark Structured Streaming guide](https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html). *Try:* sales per minute from Kafka.
  - **Build:** Kill-and-restart test: no lost and no duplicated sales
  - **SQL:** (own data) query product attributes in `JSONB`
  - **DSA:** *Mock*
- [ ] **Day 269 · Event time and watermarks**
  - **Theory:** Akidau et al., *Streaming Systems*, ch. 2–3. *Try:* explain what a 10-minute watermark drops.
  - **Build:** The same aggregate in DuckDB and Polars on one node; a table of time and effort per engine (ADR)
  - **SQL:** (own data) ranked full-text product search
  - **DSA:** *Review* — binary search
- [ ] **Day 270 · Reading for this slice**
  - **Theory:** *Learning Spark* 2nd ed., ch. 7 "Optimizing and tuning Spark applications" and ch. 8 "Structured Streaming". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Before/after numbers in the README
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — linked lists

**Checkpoint · Data engineer.** You can show a lakehouse fed by events and CDC, a tested warehouse that reconciles to the ledger, and quality gates. Write the data engineering variant of your resume.

## Stage 7 · Machine learning · days 271–312

Forecast, churn and segmentation models, recommendations, experiments, anomaly scores.

### Slice 52a · A model beats the forecast baseline · days 271–286

- [ ] **Day 271 · pandas basics**
  - **Theory:** [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html). *Try:* load one month of sale lines; top 10 products by revenue.
  - **Build:** `ml/`: point-in-time feature tables per variant, location and day (lags, rolling sums, price, promotion flag, stock-out days, weekday)
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 272 · Group, merge, resample**
  - **Theory:** pandas user guide: [Group by](https://pandas.pydata.org/docs/user_guide/groupby.html), [Merge](https://pandas.pydata.org/docs/user_guide/merging.html). *Try:* daily sales per product with zero-sales days filled in.
  - **Build:** *(continue)* `ml/`: point-in-time feature tables per variant, location and day (lags, rolling sums, price, promotion flag, stock-out days, weekday)
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — trees
- [ ] **Day 273 · Looking at data**
  - **Theory:** PSDS ch. 1 (exploratory data analysis). *Try:* plot daily revenue, a weekday profile and a histogram of basket value.
  - **Build:** *(continue)* `ml/`: point-in-time feature tables per variant, location and day (lags, rolling sums, price, promotion flag, stock-out days, weekday)
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — tries
- [ ] **Day 274 · Mean, median, spread, outliers**
  - **Theory:** PSDS ch. 1 (estimates of location and variability). *Try:* mean vs median basket; explain the gap.
  - **Build:** The slice 43 baseline reproduced in the pipeline on a rolling-origin backtest (WAPE; why MAPE breaks at zero sales)
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 275 · Sampling and the bootstrap**
  - **Theory:** PSDS ch. 2 (bootstrap, confidence intervals). *Try:* a 95% interval for the average basket by bootstrap.
  - **Build:** *(continue)* The slice 43 baseline reproduced in the pipeline on a rolling-origin backtest (WAPE; why MAPE breaks at zero sales)
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — heaps
- [ ] **Day 276 · What learning from data means**
  - **Theory:** ISLP ch. 2 (bias-variance, training vs test error). *Try:* fit polynomials of degree 1, 3 and 15 to noisy points; plot train and test error.
  - **Build:** A global LightGBM model vs the baseline, compared per product class (fast, slow, intermittent)
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — backtracking
- [ ] **Day 277 · Linear regression**
  - **Theory:** ISLP ch. 3. *Try:* predict tomorrow's sales of one product from the last 7 days with scikit-learn.
  - **Build:** *(continue)* A global LightGBM model vs the baseline, compared per product class (fast, slow, intermittent)
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 278 · Splits and cross-validation**
  - **Theory:** ISLP ch. 5; [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html). *Try:* compare a random split with a time split on the M11 model; explain the difference.
  - **Build:** Leakage lab: plant three leaks (a future feature, a target encoded on the full set, a random split) and watch the backtest expose each
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — graphs
- [ ] **Day 279 · Regularisation**
  - **Theory:** ISLP ch. 6. *Try:* ridge and lasso on 30 lag features; see which coefficients lasso sets to zero.
  - **Build:** *(continue)* Leakage lab: plant three leaks (a future feature, a target encoded on the full set, a random split) and watch the backtest expose each
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 280 · Pipelines and preprocessing**
  - **Theory:** [scikit-learn: Pipelines](https://scikit-learn.org/stable/modules/compose.html), [Preprocessing](https://scikit-learn.org/stable/modules/preprocessing.html). *Try:* scaling and one-hot encoding inside a pipeline, so the test fold never leaks into the fit.
  - **Build:** *(continue)* Leakage lab: plant three leaks (a future feature, a target encoded on the full set, a random split) and watch the backtest expose each
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 281 · Regression and forecast metrics**
  - **Theory:** [fpp3](https://otexts.com/fpp3/) ch. 5 (evaluating accuracy). *Try:* MAE, RMSE and WAPE for a naive forecast; show where MAPE breaks.
  - **Build:** MLflow tracking; every run reproducible from its snapshot ID and git SHA
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 282 · Decision trees and random forests**
  - **Theory:** ISLP ch. 8. *Try:* a tree on the M12 task; print it and read the rules.
  - **Build:** *(continue)* MLflow tracking; every run reproducible from its snapshot ID and git SHA
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — greedy
- [ ] **Day 283 · Gradient boosting**
  - **Theory:** ISLP ch. 8 (boosting); [LightGBM docs](https://lightgbm.readthedocs.io/). *Try:* LightGBM vs the M11 linear model, with early stopping.
  - **Build:** Training is a pipeline run by Airflow; a notebook used twice becomes a module
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*
- [ ] **Day 284 · Feature engineering**
  - **Theory:** Chip Huyen, *Designing Machine Learning Systems*, ch. 5. *Try:* add lag, rolling-sum and weekday features; measure what each adds.
  - **Build:** *(continue)* Training is a pipeline run by Airflow; a notebook used twice becomes a module
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — intervals
- [ ] **Day 285 · Features and data leakage**
  - **Theory:** Chip Huyen, *Designing Machine Learning Systems*, ch. 5. *Try:* find one leaky feature in a churn idea.
  - **Build:** Where the model loses, the pipeline keeps the baseline, and the README says so
  - **SQL:** (own data) last 3 sales per customer with `LATERAL`
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 286 · Model evaluation**
  - **Theory:** *Designing Machine Learning Systems*, ch. 6. *Try:* a time-based train/test split.
  - **Build:** *(continue)* Where the model loses, the pipeline keeps the baseline, and the README says so
  - **SQL:** (own data) cashiers whose refund rate is unusually high
  - **DSA:** *Mock*

### Slice 52b · The shop knows who is about to leave · days 287–293

- [ ] **Day 287 · Hypothesis tests and p-values**
  - **Theory:** PSDS ch. 3. *Try:* a permutation test on two fake checkout variants; say in one sentence what the p-value means.
  - **Build:** Label as an ADR: no purchase in 60 days after date `d`; feature and label windows never overlap; base rate per tenant
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 288 · Conditional probability and base rates**
  - **Theory:** [Seeing Theory](https://seeing-theory.brown.edu/), chapters 1–2 and Bayes. *Try:* if 5% of customers churn and an alert is 90% accurate, how many alerts are right?
  - **Build:** Logistic regression first, then LightGBM; stratified folds split by time
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — two pointers
- [ ] **Day 289 · Logistic regression**
  - **Theory:** ISLP ch. 4. *Try:* predict "buys again within 30 days" from recency and frequency.
  - **Build:** Class weights vs oversampling, done inside the fold
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 290 · Classification metrics**
  - **Theory:** [scikit-learn: Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html). *Try:* on a 5% positive class, show a model with 95% accuracy that finds nobody; report precision, recall and PR-AUC.
  - **Build:** PR-AUC and the confusion matrix, not accuracy; calibration checked per decile (Brier score)
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — sliding window
- [ ] **Day 291 · Class imbalance**
  - **Theory:** *Designing Machine Learning Systems*, ch. 4 (class imbalance). *Try:* class weights vs oversampling, done inside the fold and, wrongly, outside it.
  - **Build:** Threshold chosen from costs: a message costs money, a lost customer costs more
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — stacks
- [ ] **Day 292 · Reading for this slice**
  - **Theory:** [scikit-learn: Probability calibration](https://scikit-learn.org/stable/modules/calibration.html), [Model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** SHAP for single predictions; the top features must make business sense
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 293 · Reading for this slice**
  - **Theory:** Class imbalance and resampling inside the fold: *Designing Machine Learning Systems* ch. 4. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `customer_segment.changed.v1` with a risk band and the model version
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — binary search

### Slice 52c · Customers fall into stable groups · days 294–297

- [ ] **Day 294 · Clustering and PCA**
  - **Theory:** ISLP ch. 12. *Try:* k-means on scaled RFM; choose k with the silhouette score.
  - **Build:** RFM features, scaled; k-means with k chosen by elbow and silhouette; a profile per segment
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — linked lists
- [ ] **Day 295 · Reading for this slice**
  - **Theory:** [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) (k-means, silhouette). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** The same data with DBSCAN and hierarchical clustering; why the answers differ
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*
- [ ] **Day 296 · Reading for this slice**
  - **Theory:** RFM: [RFM (market research)](https://en.wikipedia.org/wiki/RFM_(market_research)). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** PCA for the 2-D picture only
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — trees
- [ ] **Day 297 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Segment labels stay stable between nightly runs (a relabelling step and a `segment_version`)
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — tries

### Slice 54a · Recommendations beat "most popular" offline · days 298–301

- [ ] **Day 298 · Collaborative filtering**
  - **Theory:** Hu, Koren and Volinsky, "Collaborative Filtering for Implicit Feedback Datasets" (2008); [implicit](https://github.com/benfred/implicit). *Try:* train ALS on fake baskets.
  - **Build:** Baselines: most popular per tenant and per category, "bought together" by co-occurrence
  - **SQL:** (own data) conversion per A/B variant
  - **DSA:** *Mock*
- [ ] **Day 299 · Ranking metrics**
  - **Theory:** [Discounted cumulative gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain). *Try:* compute NDCG@10 by hand for one list.
  - **Build:** Item-item and ALS recommenders vs the baselines on NDCG@10 with a time split
  - **SQL:** (own data) split events into sessions with a 30-minute gap
  - **DSA:** *Review* — heaps
- [ ] **Day 300 · Reading for this slice**
  - **Theory:** Paper: Hu, Koren and Volinsky, "Collaborative Filtering for Implicit Feedback Datasets" (ICDM 2008); [implicit](https://github.com/benfred/implicit). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Cold start: new products by category, new customers by popularity
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — backtracking
- [ ] **Day 301 · Reading for this slice**
  - **Theory:** Ranking metrics: [Discounted cumulative gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Top-N precomputed nightly; out-of-stock items removed at read time
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*

### Slice 54b · An experiment reaches an honest decision · days 302–307

- [ ] **Day 302 · A/B testing**
  - **Theory:** Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments*, part I. *Try:* compute the sample size for a 2% lift.
  - **Build:** `modules/experiments`: variants, assignment by `hash(unit, experiment)`, `experiment.exposed.v1`, a kill switch
  - **SQL:** (own data) a materialized view for daily KPIs and its refresh
  - **DSA:** *Review* — graphs
- [ ] **Day 303 · Reading for this slice**
  - **Theory:** Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments*, part I. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Metric, sample size and stopping rule written down before the start (power analysis)
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 304 · Reading for this slice**
  - **Theory:** Sample size and power: Evan Miller, ["How not to run an A/B test"](https://www.evanmiller.org/how-not-to-run-an-ab-test.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** The simulator (slice 15a) drives traffic with a planted effect of known size, because there are no real users
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 305 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** An A/A test first: it must find nothing; then show how peeking creates a false win
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 306 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Analysis as a dbt model in Gold; p-value and confidence interval reported together; a guardrail metric
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — greedy
- [ ] **Day 307 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** A decision record: ship, stop or iterate, with the numbers
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*

### Slice 54c · Suspicious cashiers surface on their own · days 308–312

- [ ] **Day 308 · Reading for this slice**
  - **Theory:** [scikit-learn: Novelty and outlier detection](https://scikit-learn.org/stable/modules/outlier_detection.html) (isolation forest). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Rules baseline as a pure function: thresholds per cashier per shift on refunds, voids, manual discounts
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — intervals
- [ ] **Day 309 · Reading for this slice**
  - **Theory:** Why precision at the top of the list is the metric: *Designing Machine Learning Systems* ch. 6. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Isolation forest over per-cashier-per-shift features; precision in the top ten alerts per day
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 310 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** `anomaly.detected.v1` with the evidence; the core writes an audit entry and notifies a manager, and never blocks
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 311 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Manager reviews stored as labels
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 312 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** The cashier planted by the simulator appears in the top ten on the first day
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — two pointers

**Checkpoint · ML engineer.** Three models that were measured against baselines, with leakage checks and an honest experiment. Write up one model as an article, including where it lost.

## Stage 8 · MLOps · days 313–337

Model registry and serving, drift and retraining, Kubernetes, one real cloud.

### Slice 53 · Models ship without copying files · days 313–320

- [ ] **Day 313 · Deployment and monitoring**
  - **Theory:** *Designing Machine Learning Systems*, ch. 7–8. *Try:* choose batch vs online prediction for the forecast.
  - **Build:** `services/ml-serving` (FastAPI) with a timeout and a fallback for every caller
  - **SQL:** (own data) days between purchases per customer with `LAG`
  - **DSA:** *Mock*
- [ ] **Day 314 · Continual learning**
  - **Theory:** *Designing Machine Learning Systems*, ch. 9. *Try:* define when the forecast model gets retrained.
  - **Build:** MLflow registry; batch and online inference; shadow and canary
  - **SQL:** (own data) churn label — no purchase in 60 days
  - **DSA:** *Review* — sliding window
- [ ] **Day 315 · Gradient descent and neural networks**
  - **Theory:** [3Blue1Brown: Neural networks](https://www.3blue1brown.com/topics/neural-networks), chapters 1–4. *Try:* gradient descent for linear regression by hand in NumPy.
  - **Build:** Model, feature transform and signature packaged as one artifact; the same code builds features for training and for serving
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — stacks
- [ ] **Day 316 · PyTorch basics**
  - **Theory:** [PyTorch: Learn the basics](https://pytorch.org/tutorials/beginner/basics/intro.html). *Try:* the M11 regression as a one-layer network with a training loop.
  - **Build:** Training-serving skew check: a nightly sample scored both ways
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 317 · Embeddings and attention**
  - **Theory:** [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/). *Try:* explain in five sentences what an embedding is and why two similar products end up close together.
  - **Build:** Prediction log (features, output, model version, request ID, no PII) partitioned in the lake
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — binary search
- [ ] **Day 318 · Reading for this slice**
  - **Theory:** *Designing Machine Learning Systems*, ch. 7 "Model deployment and prediction service", ch. 8 "Data distribution shifts and monitoring", ch. 9 "Continual learning and test in production". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Drift monitoring; retraining pipeline; rollback alert; one rehearsed rollback
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — linked lists
- [ ] **Day 319 · Reading for this slice**
  - **Theory:** Paper: Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** A model card per production model
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 320 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Deploy on Kubernetes (production Compose until slice 35 exists); `forecast.published.v1`, `customer_segment.changed.v1`, `model.deployed.v1`
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — trees

### Slice 35 · Deploys stop being manual · days 321–329

- [ ] **Day 321 · Kubernetes concepts**
  - **Theory:** [Kubernetes concepts](https://kubernetes.io/docs/concepts/). *Try:* run the app in k3d as a Deployment with a Service.
  - **Build:** k3d/kind; one Helm chart per service on a shared library chart
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — tries
- [ ] **Day 322 · Helm**
  - **Theory:** [Helm quickstart](https://helm.sh/docs/intro/quickstart/). *Try:* turn your manifests into a chart.
  - **Build:** ADR: stateful dependencies with operators or managed services
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 323 · Deployment strategies**
  - **Theory:** Martin Fowler: [Blue-green](https://martinfowler.com/bliki/BlueGreenDeployment.html), [Canary](https://martinfowler.com/bliki/CanaryRelease.html), [Parallel change](https://martinfowler.com/bliki/ParallelChange.html). *Try:* plan a column rename in three releases.
  - **Build:** Wildcard ingress, cert-manager, host routing; network policies
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — heaps
- [ ] **Day 324 · Reading for this slice**
  - **Theory:** [Kubernetes concepts](https://kubernetes.io/docs/concepts/); [Helm quickstart](https://helm.sh/docs/intro/quickstart/); book: *Kubernetes: Up and Running*, 3rd ed.. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Secrets and their rotation; resource limits; probes; migration Jobs
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — backtracking
- [ ] **Day 325 · Reading for this slice**
  - **Theory:** Martin Fowler: [Blue-green deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html), [Canary release](https://martinfowler.com/bliki/CanaryRelease.html), [Parallel change](https://martinfowler.com/bliki/ParallelChange.html) (expand/contract). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: rolling, blue-green, canary; a rehearsed rollback; expand/contract migrations
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*
- [ ] **Day 326 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** HPA and KEDA; leader election for beat and the outbox relay
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — graphs
- [ ] **Day 327 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** CD: build only changed services, staging → approval → production
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 328 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Backup and restore proven on a fresh cluster
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 329 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** List every single point of failure (Postgres, Redis, RabbitMQ, Kafka, ingress) and what happens when each dies
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — 2D dynamic programming

### Slice 35a · The platform runs in a real cloud account · days 330–337

- [ ] **Day 330 · Reading for this slice**
  - **Theory:** [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) or [OpenTofu docs](https://opentofu.org/docs/): providers, state, plan and apply. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: which cloud (AWS or GCP) and why; what stays self-hosted
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — greedy
- [ ] **Day 331 · Reading for this slice**
  - **Theory:** Identity and least privilege in the cloud you choose: its IAM overview and "best practices" page. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** A budget alert before anything else; a monthly cost line in the README
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 332 · Reading for this slice**
  - **Theory:** Networks: public vs private subnets, security groups, NAT; the provider's VPC getting-started guide. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Infrastructure as code: network, a VM or cluster, managed Postgres, object storage, container registry; remote state with locking
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — intervals
- [ ] **Day 333 · Reading for this slice**
  - **Theory:** Short-lived credentials from CI: OpenID Connect in the [GitHub Actions docs](https://docs.github.com/en/actions). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Postgres moves to the managed service: private network only, automated backups, one point-in-time restore
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 334 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** MinIO is replaced by the provider's object storage through the same S3 API; only configuration changes
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 335 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** IAM: one role per workload, no wildcard permissions, no long-lived keys in CI (OIDC)
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 336 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** `apply` from an empty account brings staging up; `destroy` removes everything
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — two pointers
- [ ] **Day 337 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** A mapping table in `docs/notes/cloud.md`: every self-hosted part and its managed equivalent on AWS, GCP and Azure
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*

**Checkpoint · MLOps engineer.** A model goes from training run to canary to production through a registry, on Kubernetes, in a real cloud, with drift alerts and a rehearsed rollback.

## Stage 9 · AI engineering · days 338–365

Text-to-SQL and RAG, streaming chat, an agent behind approvals, cost and tracing, fine-tuning.

### Slice 55 · Managers ask about numbers in plain language · days 338–342

- [ ] **Day 338 · Retrieval-augmented generation**
  - **Theory:** [Lewis et al. (2020)](https://arxiv.org/abs/2005.11401); Chip Huyen, *AI Engineering*, ch. 6. *Try:* answer three questions from your help pages with retrieved chunks.
  - **Build:** `services/assistant`: reuses the LLM adapter, budgets and eval harness from Phase J
  - **SQL:** (own data) check partition pruning with `EXPLAIN` on partitioned sales
  - **DSA:** *Review* — sliding window
- [ ] **Day 339 · Building agents**
  - **Theory:** [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents). *Try:* give a model one read tool and one write tool that drafts a PO (the slice 56 MCP server, if you built it on the fast path); the draft must wait for approval.
  - **Build:** Text-to-SQL over Gold only: a read-only role with row-level security, allowlisted views, parsed and validated, row limit, timeout; the SQL is shown with the answer
  - **SQL:** (own data) the same query as two tenants under RLS
  - **DSA:** *Review* — stacks
- [ ] **Day 340 · LLM security**
  - **Theory:** [OWASP Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/). *Try:* a prompt-injection test against your assistant.
  - **Build:** No number in the answer that is not in the query result; "I don't have that" is a tested answer
  - **SQL:** (own data) write your own cheat sheet of the ten queries you use most
  - **DSA:** *Mock*
- [ ] **Day 341 · Reading for this slice**
  - **Theory:** Chip Huyen, *AI Engineering*, ch. 6 "RAG and agents". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Tenant-safe RAG over help pages and policies; every retrieval filtered by `tenant_id` and by the user's permissions
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — binary search
- [ ] **Day 342 · Reading for this slice**
  - **Theory:** Paper: [Lewis et al., Retrieval-augmented generation (2020)](https://arxiv.org/abs/2005.11401). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Golden set of 100 questions with expected results; a regression blocks the deploy
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — linked lists

### Slice 60 · Staff chat with the shop · days 343–348

- [ ] **Day 343 · Streaming responses**
  - **Theory:** [Claude docs: Streaming](https://docs.claude.com/en/docs/build-with-claude/streaming). *Try:* print tokens as they arrive.
  - **Build:** Chat endpoint streaming over SSE; a React chat box in the back-office
  - **SQL:** (own data) p95 time to first token from `llm_calls`
  - **DSA:** *Mock*
- [ ] **Day 344 · SSE from FastAPI to React**
  - **Theory:** [FastAPI: StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events). *Try:* a streaming chat box.
  - **Build:** Multi-turn tool use with the slice 56 tools, under the user's permissions
  - **SQL:** (own data) messages per conversation: average and p95
  - **DSA:** *Review* — trees
- [ ] **Day 345 · Chat with tools**
  - **Theory:** [Claude docs: Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview) (multi-turn). *Try:* a chat that checks stock with a tool.
  - **Build:** Conversations stored; context trimmed by a written rule when it grows
  - **SQL:** (own data) products customers ask about most in chat
  - **DSA:** *Review* — tries
- [ ] **Day 346 · Budgets and rate limits**
  - **Theory:** your slice 60 spec. *Try:* stop answering when a tenant's budget runs out.
  - **Build:** A monthly AI budget per tenant; at the limit the chat says so and stops
  - **SQL:** (own data) tenants above 80% of this month's AI budget
  - **DSA:** *Mock*
- [ ] **Day 347 · Reading for this slice**
  - **Theory:** [Claude docs: Streaming](https://docs.claude.com/en/docs/build-with-claude/streaming), [Tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview) (multi-turn). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Time to first token and total latency in `llm_calls`
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — heaps
- [ ] **Day 348 · Reading for this slice**
  - **Theory:** [FastAPI: StreamingResponse](https://fastapi.tiangolo.com/advanced/custom-response/#streamingresponse); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Golden conversations in the eval set, including a question the shop's data can't answer
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — backtracking

### Slice 61 · An agent drafts the reorder · days 349–354

- [ ] **Day 349 · Agent design**
  - **Theory:** [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents). *Try:* decide whether reordering needs an agent or a fixed workflow.
  - **Build:** ADR first: does reordering need an agent or a fixed workflow with one LLM step? Build the simpler one that passes the evals
  - **SQL:** (own data) replenishment suggestions joined with current stock
  - **DSA:** *Mock*
- [ ] **Day 350 · Safe actions**
  - **Theory:** [OWASP Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) (excessive agency). *Try:* an agent that drafts a PO and waits for approval.
  - **Build:** The agent reads the slice 43 suggestions and stock, and drafts POs; every PO waits in the approval flow (slice 9 and 20 approvals, the workflow engine once slice 44 exists)
  - **SQL:** (own data) agent actions waiting for approval
  - **DSA:** *Review* — graphs
- [ ] **Day 351 · Prompt injection**
  - **Theory:** [Simon Willison: Prompt injection series](https://simonwillison.net/series/prompt-injection/). *Try:* a product description that tries to give the agent orders.
  - **Build:** `agent_runs`: steps, tool calls, tokens, outcome; a step limit, a token limit and a timeout
  - **SQL:** (own data) find suspicious instructions in product texts
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 352 · Agent reliability**
  - **Theory:** your slice 61 spec. *Try:* step limit, timeout, resume after a crash.
  - **Build:** A crashed run resumes without drafting the same PO twice
  - **SQL:** (own data) agent runs by outcome and average steps
  - **DSA:** *Mock*
- [ ] **Day 353 · Reading for this slice**
  - **Theory:** [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Injection tests: a supplier note and a product description that give orders are ignored
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 354 · Reading for this slice**
  - **Theory:** [Simon Willison: Prompt injection series](https://simonwillison.net/series/prompt-injection/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Task-level eval: the drafted POs equal the slice 43 suggestions
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — greedy

### Slice 62 · Every AI call is traced and priced · days 355–360

- [ ] **Day 355 · LLM observability**
  - **Theory:** [OpenTelemetry: GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/). *Try:* one trace per chat turn.
  - **Build:** One trace per chat turn and per agent run, with the prompt version on every span (the `llm_calls` table until slice 34 brings OpenTelemetry)
  - **SQL:** (own data) the 10 slowest LLM calls with their prompt version
  - **DSA:** *Mock*
- [ ] **Day 356 · Prompt versioning**
  - **Theory:** your slice 62 spec. *Try:* load prompts by name and version.
  - **Build:** Dashboard: cost per tenant and per feature, latency percentiles, eval pass rate per prompt version
  - **SQL:** (own data) eval pass rate per prompt version
  - **DSA:** *Review* — intervals
- [ ] **Day 357 · Cutting cost**
  - **Theory:** [Claude docs: Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); *AI Engineering*, ch. 9. *Try:* turn on caching and measure.
  - **Build:** Prompts loaded by name and version; a rollback is a configuration change
  - **SQL:** (own data) cost saved by caching per day
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 358 · Model routing**
  - **Theory:** *AI Engineering*, ch. 10 (routing). *Try:* a small model for simple questions; check with evals.
  - **Build:** Prompt caching turned on and the saving measured
  - **SQL:** (own data) share of requests and cost per model
  - **DSA:** *Mock*
- [ ] **Day 359 · Reading for this slice**
  - **Theory:** [OpenTelemetry: GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** A small model for simple requests; the routing rule is accepted only if the evals hold
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 360 · Reading for this slice**
  - **Theory:** [Claude docs: Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching); *AI Engineering*, ch. 9–10. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** An alert when a tenant passes 80% of its budget
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — two pointers

### Slice 63 · Fine-tuning is tried, or ruled out in writing · days 361–365

- [ ] **Day 361 · When to fine-tune**
  - **Theory:** *AI Engineering*, ch. 7. *Try:* write the prompting vs RAG vs fine-tuning ADR.
  - **Build:** ADR: prompting vs RAG vs fine-tuning for one concrete task (query → product, or attribute extraction from supplier price lists)
  - **SQL:** (own data) training pairs (query → clicked product) from logs
  - **DSA:** *Mock*
- [ ] **Day 362 · Dataset engineering**
  - **Theory:** *AI Engineering*, ch. 8. *Try:* clean 500 pairs.
  - **Build:** A dataset of a few hundred pairs from the search and review logs, cleaned and deduplicated, with a held-out split
  - **SQL:** (own data) deduplicate pairs with `DISTINCT ON`
  - **DSA:** *Review* — sliding window
- [ ] **Day 363 · LoRA**
  - **Theory:** [Hu et al., LoRA (2021)](https://arxiv.org/abs/2106.09685), abstract and introduction; [Hugging Face PEFT](https://huggingface.co/docs/peft). *Try:* a small fine-tune in a free notebook.
  - **Build:** A small LoRA run on an open model in a free notebook
  - **SQL:** (own data) eval scores before and after the fine-tune
  - **DSA:** *Review* — stacks
- [ ] **Day 364 · Your AI case study**
  - **Theory:** reread your ADRs from slices 56–63. *Try:* write a one-page case study: problem, architecture, evals, numbers.
  - **Build:** The same eval before and after, with cost and latency; "it did not beat few-shot prompting" is a valid result
  - **SQL:** (own data) one query that produces every number in the case study
  - **DSA:** *Mock*
- [ ] **Day 365 · Reading for this slice**
  - **Theory:** *AI Engineering*, ch. 7 (fine-tuning) and ch. 8 (dataset engineering). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** A one-page case study of Phase J: problem, architecture, evals, numbers
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — binary search

**Checkpoint · AI engineer.** AI features that are evaluated, tenant-safe and cost-controlled. Write the one-page case study.

## Stage 10 · Depth · days 366–463

Offline POS, the remaining services, the full ERP.

### Slice 24 · A new cashier is hired · days 366–367

- [ ] **Day 366 · Domain events inside a monolith**
  - **Theory:** Cosmic Python [ch. 8](https://www.cosmicpython.com/book/chapter_08_events_and_message_bus.html). *Try:* "employee hired" creates a membership through an event.
  - **Build:** `Employee` linked to `User` and `Membership`, with position and location
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — linked lists
- [ ] **Day 367 · Reading for this slice**
  - **Theory:** Side effects across modules (hired → membership): Cosmic Python [ch. 8](https://www.cosmicpython.com/book/chapter_08_events_and_message_bus.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Hiring state machine `candidate → interview → offer → hired`; on `hired`, a membership and role are created
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*

### Slice 25 · A store keeps selling without internet · days 368–376

- [ ] **Day 368 · Local-first software**
  - **Theory:** [Ink & Switch: Local-first software](https://www.inkandswitch.com/local-first/). *Try:* list what the POS must do with no internet.
  - **Build:** ADR: PWA + IndexedDB vs a small desktop app with SQLite
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — trees
- [ ] **Day 369 · PWAs and service workers**
  - **Theory:** [MDN: Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps). *Try:* a page that still loads offline.
  - **Build:** React + TypeScript PWA with a service worker in `pos-terminal/`
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — tries
- [ ] **Day 370 · IndexedDB**
  - **Theory:** [MDN: IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API). *Try:* store and read 1,000 products in the browser.
  - **Build:** Device registration bound to a location, with device credentials
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 371 · Unreliable clocks**
  - **Theory:** DDIA ch. 8, "Unreliable clocks". *Try:* explain why you store device time and server time separately.
  - **Build:** Snapshot of catalog, prices, promotions and customers; incremental sync with `updated_since` and tombstones
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — heaps
- [ ] **Day 372 · Write conflicts**
  - **Theory:** DDIA ch. 5, "Handling write conflicts". *Try:* list the conflicts an offline sale can cause.
  - **Build:** Offline sales with a client UUID; receipt numbers with a device prefix
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — backtracking
- [ ] **Day 373 · Reading for this slice**
  - **Theory:** [Ink & Switch: Local-first software](https://www.inkandswitch.com/local-first/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Pricing on the client: rules shared as data (ADR); offline policy for duration, amount, refunds and credit
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 374 · Reading for this slice**
  - **Theory:** MDN: [Progressive web apps](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps), [IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Client outbox, batch upload, retries; server idempotency and out-of-order batches in `modules/sync`
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — graphs
- [ ] **Day 375 · Reading for this slice**
  - **Theory:** [react.dev: Learn](https://react.dev/learn); [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Conflicts: negative stock, changed price, promo and credit limits, deleted product → conflict report
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 376 · Reading for this slice**
  - **Theory:** Clocks and conflicts: DDIA ch. 8 "Unreliable clocks"; DDIA ch. 5 "Handling write conflicts". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Device time and server time stored separately; tests for network loss and duplicates
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*

### Slice 29 · Messages go out reliably · days 377–385

- [ ] **Day 377 · Commands vs events**
  - **Theory:** Cosmic Python [ch. 10](https://www.cosmicpython.com/book/chapter_10_commands.html). *Try:* sort five messages into commands and events.
  - **Build:** `services/notification`: RabbitMQ worker + FastAPI for health and status; own Postgres
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 378 · RabbitMQ reliability**
  - **Theory:** [RabbitMQ: Reliability guide](https://www.rabbitmq.com/docs/reliability). *Try:* list what is lost if the broker restarts.
  - **Build:** Command `notification.send.v1` with `message_id` as the idempotency key
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — greedy
- [ ] **Day 379 · Splitting the monolith**
  - **Theory:** Sam Newman, *Building Microservices* 2nd ed., ch. 3. *Try:* write the ADR for extracting Notification.
  - **Build:** SMS, Telegram and email adapters with fakes
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*
- [ ] **Day 380 · Reading for this slice**
  - **Theory:** Commands vs events: Cosmic Python [ch. 10](https://www.cosmicpython.com/book/chapter_10_commands.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Templates per tenant, locales uz-Latn, uz-Cyrl, ru; rendered text stored as a snapshot
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — intervals
- [ ] **Day 381 · Reading for this slice**
  - **Theory:** [RabbitMQ: Reliability guide](https://www.rabbitmq.com/docs/reliability), [Dead letter exchanges](https://www.rabbitmq.com/docs/dlx). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Message state machine `queued → sending → sent → delivered / failed`; provider callbacks
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 382 · Reading for this slice**
  - **Theory:** When and how to split a service: Sam Newman, *Building Microservices* 2nd ed., ch. 3 "Splitting the monolith". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Delayed retries through TTL + dead-letter exchange; DLQ with a replay tool
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
- [ ] **Day 383 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Priority queues; per-provider rate limits
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 384 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Recipient preferences and opt-out; masked phones in logs
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — two pointers
- [ ] **Day 385 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** OTP, invites and e-receipts moved out of the core
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*

### Slice 30 · New tenants sign up without a developer · days 386–395

- [ ] **Day 386 · Django basics**
  - **Theory:** [Django tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/), parts 1–2. *Try:* a `Tenant` model in Django.
  - **Build:** `services/platform`: Django, DRF, own Postgres, pytest-django, factory_boy, Celery
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — sliding window
- [ ] **Day 387 · Django REST Framework**
  - **Theory:** [DRF quickstart](https://www.django-rest-framework.org/tutorial/quickstart/). *Try:* a tenants API with filtering.
  - **Build:** Staff admin API in DRF and a React staff-admin app on its own host; staff groups and permissions; mandatory TOTP
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — stacks
- [ ] **Day 388 · Strangler fig**
  - **Theory:** [Martin Fowler: Strangler fig](https://martinfowler.com/bliki/StranglerFigApplication.html); Sam Newman, *Monolith to Microservices*, ch. 3. *Try:* plan moving tenant ownership in three steps.
  - **Build:** Tenant, Domain and plans owned here; the monolith keeps a replica fed by `tenant.*` events (strangler fig)
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 389 · Splitting the database**
  - **Theory:** *Monolith to Microservices*, ch. 4. *Try:* decide which tables Platform will own.
  - **Build:** Idempotent replica consumer with a version check; `provisioning` page
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — binary search
- [ ] **Day 390 · Sagas**
  - **Theory:** [microservices.io: Saga](https://microservices.io/patterns/data/saga.html); Chris Richardson, *Microservices Patterns*, ch. 4. *Try:* draw the provisioning saga with compensations.
  - **Build:** Provisioning saga with timeouts and compensation; `tenant.provisioned.v1`
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — linked lists
- [ ] **Day 391 · JWKS and service tokens**
  - **Theory:** [RFC 7517](https://datatracker.ietf.org/doc/html/rfc7517), sections 1–4. *Try:* verify a token using a public key from a JWKS endpoint.
  - **Build:** Plans, subscriptions, invoices, payments; tenant states `trial → active → past_due → suspended → cancelled`
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 392 · Reading for this slice**
  - **Theory:** [Django tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/), [Django admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/), [DRF quickstart](https://www.django-rest-framework.org/tutorial/quickstart/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Entitlements sent by event and checked locally in the monolith
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — trees
- [ ] **Day 393 · Reading for this slice**
  - **Theory:** Moving data ownership: [Martin Fowler: Strangler fig](https://martinfowler.com/bliki/StranglerFigApplication.html); Sam Newman, *Monolith to Microservices*, ch. 3–4. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Payme/Click webhooks; beat for invoices, reminders and suspension; reconciliation
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — tries
- [ ] **Day 394 · Reading for this slice**
  - **Theory:** Sagas: [microservices.io: Saga](https://microservices.io/patterns/data/saga.html); *Microservices Patterns* ch. 4. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Impersonation tokens verified through JWKS; service tokens
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*
- [ ] **Day 395 · Reading for this slice**
  - **Theory:** JWKS: [RFC 7517](https://datatracker.ietf.org/doc/html/rfc7517). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** ADR: DRF vs FastAPI, Django ORM vs SQLAlchemy
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — heaps

### Slice 32 · Customers order online · days 396–405

- [ ] **Day 396 · Public API design**
  - **Theory:** [Microsoft REST API guidelines](https://github.com/microsoft/api-guidelines). *Try:* review your storefront endpoints against them.
  - **Build:** Storefront API `/api/storefront/v1/`: published products, selling price, availability bands
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — backtracking
- [ ] **Day 397 · HTTP caching and CORS**
  - **Theory:** MDN [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching), [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS). *Try:* an `ETag` on the product list.
  - **Build:** `is_online` flag, online price list, visible locations
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Mock*
- [ ] **Day 398 · Webhook security**
  - **Theory:** [Stripe webhooks docs](https://docs.stripe.com/webhooks). *Try:* verify a signed webhook and reject a replay.
  - **Build:** Facets, full-text search, cursor pagination, `ETag` and Redis caching
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — graphs
- [ ] **Day 399 · Reading for this slice**
  - **Theory:** Public API design and versioning: [Microsoft REST API guidelines](https://github.com/microsoft/api-guidelines). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Customer OTP login linked to `Customer`; guest checkout; address book
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 400 · Reading for this slice**
  - **Theory:** MDN: [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching), [CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Server cart merged on login; prices recalculated by the pricing engine
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 401 · Reading for this slice**
  - **Theory:** Webhook signatures and replay protection: [Stripe webhooks docs](https://docs.stripe.com/webhooks) as a model; then the official Payme and Click docs. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Checkout re-confirms changed prices; order with `Idempotency-Key`, reservation with TTL, snapshots
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 402 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Payme/Click payment and webhook; unpaid orders expire
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — greedy
- [ ] **Day 403 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Order state machine, fulfilling location, picking and packing, pick up in store
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*
- [ ] **Day 404 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** POS + online last-item oversell test
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — intervals
- [ ] **Day 405 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Cancellation and online returns; `order.ready_for_delivery.v1`
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — bit manipulation

### Slice 33 · Orders are delivered with live tracking · days 406–414

- [ ] **Day 406 · PostGIS**
  - **Theory:** [PostGIS workshop](https://postgis.net/workshops/postgis-intro/). *Try:* is this point inside the delivery zone?
  - **Build:** `services/delivery`: FastAPI, PostGIS, Redis; courier React PWA with OTP and device binding
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 407 · WebSockets and SSE**
  - **Theory:** [FastAPI: WebSockets](https://fastapi.tiangolo.com/advanced/websockets/); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events). *Try:* push a courier position to a browser.
  - **Build:** Zones as polygons; quote with an ID, TTL and snapshot
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 408 · Choreography vs orchestration**
  - **Theory:** *Building Microservices*, ch. 6. *Try:* draw the failed-delivery saga both ways.
  - **Build:** Delivery created from `order.ready_for_delivery.v1`; nearest courier; offer with timeout
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — two pointers
- [ ] **Day 409 · End-to-end tests**
  - **Theory:** [Playwright for Python](https://playwright.dev/python/docs/intro). *Try:* a test that logs in and opens the sales list.
  - **Build:** Atomic acceptance test: two couriers, one winner
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*
- [ ] **Day 410 · Reading for this slice**
  - **Theory:** [PostGIS workshop](https://postgis.net/workshops/postgis-intro/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Delivery state machine; positions in Redis GEO; WebSocket tracking with pub/sub
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — sliding window
- [ ] **Day 411 · Reading for this slice**
  - **Theory:** [FastAPI: WebSockets](https://fastapi.tiangolo.com/advanced/websockets/); [MDN: Server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Courier goes offline → reassignment
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — stacks
- [ ] **Day 412 · Reading for this slice**
  - **Theory:** Choreography vs orchestration: *Building Microservices* 2nd ed., ch. 6 "Workflow". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Handover OTP; courier cash ledger; `courier_cash.handed_over.v1`
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
- [ ] **Day 413 · Reading for this slice**
  - **Theory:** [Playwright for Python](https://playwright.dev/python/docs/intro). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Failure saga by choreography: refund and stock return; ADR vs orchestration
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — binary search
- [ ] **Day 414 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Pact tests; Playwright end-to-end test
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — linked lists

### Slice 36 · Audit records can't be tampered with · days 415–419

- [ ] **Day 415 · Tamper-evident logs**
  - **Theory:** [Hash chain](https://en.wikipedia.org/wiki/Hash_chain). *Try:* a chain of five records and a verifier that spots a change.
  - **Build:** `services/audit`: Django + DRF, own Postgres, consumes `audit.recorded.v1`
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 416 · Reading for this slice**
  - **Theory:** [Hash chain](https://en.wikipedia.org/wiki/Hash_chain); paper: Crosby and Wallach, "Efficient Data Structures for Tamper-Evident Logging" (USENIX Security 2009). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Append-only storage: a DB role without `UPDATE` or `DELETE`
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — trees
- [ ] **Day 417 · Reading for this slice**
  - **Theory:** [PostgreSQL: Privileges](https://www.postgresql.org/docs/current/ddl-priv.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Per-tenant hash chain and a verification job
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — tries
- [ ] **Day 418 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Search API with django-filter; read-only screens in the React staff-admin app
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 419 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Core, Platform and Delivery publish audit events through their outbox
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — heaps

### Slice 37 · Large files skip the monolith · days 420–424

- [ ] **Day 420 · Safe file uploads**
  - **Theory:** [AWS S3: Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html); [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html). *Try:* upload to MinIO with a presigned URL.
  - **Build:** `services/media`: FastAPI + worker, own Postgres, MinIO
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — backtracking
- [ ] **Day 421 · CPU work off the event loop**
  - **Theory:** *Fluent Python* ch. 19. *Try:* resize images in a process pool.
  - **Build:** Presigned upload → confirm → `media.asset.ready.v1`
  - **SQL:** (own data) running stock balance per variant from `stock_movements` with a window function
  - **DSA:** *Mock*
- [ ] **Day 422 · Reading for this slice**
  - **Theory:** [AWS S3: Presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html) (MinIO uses the same API). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Content sniffing rejects fake extensions; size limits
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — graphs
- [ ] **Day 423 · Reading for this slice**
  - **Theory:** [OWASP File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Thumbnails, WebP, EXIF stripping in a process pool
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — 1D dynamic programming
- [ ] **Day 424 · Reading for this slice**
  - **Theory:** [Pillow docs](https://pillow.readthedocs.io/); CPU work off the event loop: *Fluent Python* 2nd ed., ch. 19 "Concurrency models in Python". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Orphan cleanup job; quotas from entitlements
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Mock*

### Slice 38 · Suppliers confirm POs themselves · days 425–430

- [ ] **Day 425 · Reading for this slice**
  - **Theory:** [Django: User authentication](https://docs.djangoproject.com/en/stable/topics/auth/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** `services/supplier-portal`: Django + DRF API with a React UI, own Postgres, own identity
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 426 · Reading for this slice**
  - **Theory:** Sending commands to another service: Cosmic Python [ch. 10](https://www.cosmicpython.com/book/chapter_10_commands.html) and [ch. 11](https://www.cosmicpython.com/book/chapter_11_external_events.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Supplier users linked to several tenants
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — greedy
- [ ] **Day 427 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** PO replica from `purchase_order.*` events
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*
- [ ] **Day 428 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** PO confirmation, ASN and invoices sent as commands to the core with `Idempotency-Key`
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — intervals
- [ ] **Day 429 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** ERP API for suppliers
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 430 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Cross-tenant isolation matrix tests
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*

### Slice 39 · Marketplace stock and prices stay in sync · days 431–436

- [ ] **Day 431 · Eventual consistency and correctness**
  - **Theory:** DDIA ch. 12, "Aiming for correctness". *Try:* design a nightly reconciliation for marketplace stock.
  - **Build:** `services/marketplace-sync`: FastAPI + worker, own Postgres, Redis
  - **SQL:** (own data) rows where `stock_levels` disagrees with the sum of movements
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 432 · Reading for this slice**
  - **Theory:** Working against flaky, rate-limited APIs: *Release It!* ch. 5; [AWS: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Connections with encrypted credentials; SKU mapping
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — two pointers
- [ ] **Day 433 · Reading for this slice**
  - **Theory:** Eventual consistency and reconciliation: DDIA ch. 12, "Aiming for correctness". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Stock and price push from `stock.changed` and `price_list.changed`
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Mock*
- [ ] **Day 434 · Reading for this slice**
  - **Theory:** The marketplace's official seller API docs (e.g. Uzum Market). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Order import as commands to the core, without duplicates
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — sliding window
- [ ] **Day 435 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Rate limits and circuit breaker; a fake marketplace with 30% errors
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — stacks
- [ ] **Day 436 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Conflict report for oversells
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Mock*

### Slice 40 · The accountant closes a month · days 437–443

- [ ] **Day 437 · General ledger design**
  - **Theory:** [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i) (reread with GL in mind). *Try:* a chart of accounts for one shop.
  - **Build:** `modules/accounting`: chart of accounts per tenant
  - **SQL:** (own data) trial balance — total debit and credit per account
  - **DSA:** *Review* — binary search
- [ ] **Day 438 · Constraint triggers**
  - **Theory:** [PostgreSQL: CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html). *Try:* a deferred trigger that rejects an unbalanced entry at commit.
  - **Build:** Posting rules: every document writes balanced journal entries in its own transaction
  - **SQL:** (own data) find unbalanced journal entries with `HAVING`
  - **DSA:** *Review* — linked lists
- [ ] **Day 439 · Reading for this slice**
  - **Theory:** [Modern Treasury: Accounting for developers](https://www.moderntreasury.com/journal/accounting-for-developers-part-i); [Square: Books](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Debit = credit enforced by a deferred constraint trigger; mistakes fixed by reversing entries
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Mock*
- [ ] **Day 440 · Reading for this slice**
  - **Theory:** [AccountingCoach: Debits and credits](https://www.accountingcoach.com/debits-and-credits/explanation), then its sections on the trial balance and financial statements. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Periods and closing; a closed period rejects writes even from raw SQL
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Review* — trees
- [ ] **Day 441 · Reading for this slice**
  - **Theory:** Constraint triggers for debit = credit: [PostgreSQL: CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Trial balance, P&L, balance sheet; P&L matches the slice 23 gross profit
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — tries
- [ ] **Day 442 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Multi-currency; bank reconciliation
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*
- [ ] **Day 443 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Every sub-ledger reconciles to the GL
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Review* — heaps

### Slice 41 · Customers pay in installments · days 444–447

- [ ] **Day 444 · Installment schedules**
  - **Theory:** [Investopedia: Amortization](https://www.investopedia.com/terms/a/amortization.asp). *Try:* a 6-month schedule in `Decimal` that sums exactly.
  - **Build:** `modules/credit`: installment contract, schedule, down payment
  - **SQL:** (own data) an installment schedule with `generate_series`
  - **DSA:** *Review* — backtracking
- [ ] **Day 445 · Reading for this slice**
  - **Theory:** Payment schedules: [Investopedia: Amortization](https://www.investopedia.com/terms/a/amortization.asp). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Repayments, overdue state, penalties; `installment.overdue.v1`
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Mock*
- [ ] **Day 446 · Reading for this slice**
  - **Theory:** Gift cards as deferred (unearned) revenue; current consumer credit rules in Uzbekistan. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Gift cards as liabilities; parallel redemption test
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — graphs
- [ ] **Day 447 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Customer statement, credit ledger and GL agree at every step
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Review* — 1D dynamic programming

### Slice 42 · The shop assembles its own products · days 448–450

- [ ] **Day 448 · Bills of materials and recursive queries**
  - **Theory:** [Bill of materials](https://en.wikipedia.org/wiki/Bill_of_materials); [PostgreSQL: WITH queries](https://www.postgresql.org/docs/current/queries-with.html). *Try:* sketch a two-level BOM.
  - **Build:** `modules/production`: multi-level BOM
  - **SQL:** (own data) explode a multi-level BOM with a recursive CTE
  - **DSA:** *Mock*
- [ ] **Day 449 · Reading for this slice**
  - **Theory:** [Bill of materials](https://en.wikipedia.org/wiki/Bill_of_materials); multi-level BOMs with [PostgreSQL: recursive WITH queries](https://www.postgresql.org/docs/current/queries-with.html). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Work order states; component consumption, WIP, finished stock
  - **SQL:** (own data) the same query as two tenants under RLS; confirm neither sees the other's rows
  - **DSA:** *Review* — 2D dynamic programming
- [ ] **Day 450 · Reading for this slice**
  - **Theory:** Cost accounting basics: job costing, WIP, overhead allocation. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Product cost = materials + overhead, posted to the GL; stock reconciliation still passes
  - **SQL:** (own data) one query for a number today's Build needs; read its `EXPLAIN (ANALYZE, BUFFERS)`
  - **DSA:** *Review* — greedy

### Slice 44 · Approvals become configurable · days 451–454

- [ ] **Day 451 · Workflow patterns**
  - **Theory:** [Workflow Patterns](http://www.workflowpatterns.com/). *Try:* find which patterns your approvals already use.
  - **Build:** `modules/workflow`: a generic state machine framework
  - **SQL:** (own data) open approvals per approver with `FILTER`
  - **DSA:** *Mock*
- [ ] **Day 452 · Refactoring principles**
  - **Theory:** Martin Fowler, *Refactoring* 2nd ed., ch. 2. *Try:* list three state machines that could share one engine.
  - **Build:** Approval steps a tenant configures (for example by amount) without a deploy
  - **SQL:** (own data) top 3 products per location with `ROW_NUMBER`
  - **DSA:** *Review* — intervals
- [ ] **Day 453 · Reading for this slice**
  - **Theory:** [Workflow Patterns](http://www.workflowpatterns.com/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Document numbering service
  - **SQL:** (own data) a window function over a table you touched today: a running total, a rank or a `LAG`
  - **DSA:** *Review* — bit manipulation
- [ ] **Day 454 · Reading for this slice**
  - **Theory:** Extracting a framework from three copies: Martin Fowler, *Refactoring* 2nd ed., ch. 2 "Principles in refactoring". *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Sales, POs, transfers and adjustments migrated onto it; every old test still passes
  - **SQL:** (own data) a data check: find duplicates, orphan rows or NULLs that should not exist in today's tables
  - **DSA:** *Mock*

### Slice 45 · Salaries are calculated · days 455–457

- [ ] **Day 455 · Values that change over time**
  - **Theory:** Martin Fowler's "Effectivity" and "Temporal property" patterns. *Try:* model a salary change that takes effect mid-month.
  - **Build:** `modules/payroll`: attendance and leave; salary, hourly, commission and overtime
  - **SQL:** (own data) salary in effect on a given date (`DISTINCT ON` or `LATERAL`)
  - **DSA:** *Review* — arrays and hashing
- [ ] **Day 456 · Reading for this slice**
  - **Theory:** Gross-to-net payroll, employer contributions and income tax: the current Labour Code and Tax Code of Uzbekistan. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Payroll run, payslips, bank file
  - **SQL:** (own data) rewrite yesterday's query another way (`EXISTS` vs `JOIN`, CTE vs subquery) and compare the plans
  - **DSA:** *Review* — two pointers
- [ ] **Day 457 · Reading for this slice**
  - **Theory:** Values that change over time (effective-dated salary): Martin Fowler's "Effectivity" and "Temporal property" patterns. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Payroll journal entries; rerunning gives identical results; `hypothesis` tests
  - **SQL:** (own data) an aggregate with `FILTER` or `GROUPING SETS` that a shop owner would want from today's feature
  - **DSA:** *Mock*

### Slice 46 · Documents render from templates · days 458–460

- [ ] **Day 458 · Templates and PDFs**
  - **Theory:** [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/), [WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/). *Try:* render a receipt as a PDF.
  - **Build:** `modules/reporting`, `modules/documents`: templates a tenant can customise
  - **SQL:** (own data) AR aging buckets with `CASE` and date arithmetic
  - **DSA:** *Review* — sliding window
- [ ] **Day 459 · Localisation**
  - **Theory:** [Babel](https://babel.pocoo.org/). *Try:* format one amount in uz-Latn, uz-Cyrl and ru.
  - **Build:** PDF rendering (ADR on the library) for invoices, payslips and statements in uz-Latn, uz-Cyrl and ru
  - **SQL:** (own data) each category's share of revenue with a window `SUM`
  - **DSA:** *Review* — stacks
- [ ] **Day 460 · Reading for this slice**
  - **Theory:** [WeasyPrint docs](https://doc.courtbouillon.org/weasyprint/stable/); [Jinja templates](https://jinja.palletsprojects.com/en/stable/templates/). *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Report engine with scheduled reports, streamed exports and Telegram delivery
  - **SQL:** (own data) a reconciliation query: two numbers that must be equal after today's Build, and the rows where they are not
  - **DSA:** *Mock*

### Slice 47 · One tenant runs several companies · days 461–463

- [ ] **Day 461 · Reading for this slice**
  - **Theory:** Consolidation and intercompany eliminations: any IFRS 10 summary from a major audit firm. *Try:* three sentences in the slice notes on how it applies to today's Build.
  - **Build:** Legal entities inside a tenant
  - **SQL:** (own data) the slowest query in `pg_stat_statements` today: explain why it is slow before changing anything
  - **DSA:** *Review* — binary search
- [ ] **Day 462 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Intercompany transfers with matching entries on both sides
  - **SQL:** (own data) a `LATERAL` or `DISTINCT ON` query: the latest row per group in a table from this slice
  - **DSA:** *Review* — linked lists
- [ ] **Day 463 · Write-up**
  - **Theory:** no new topic. Write this slice's ADR or its before/after numbers, then reread the "Know first" item you understood least.
  - **Build:** Consolidated report with eliminations; each company's trial balance still balances
  - **SQL:** (own data) a date query: bucket this slice's rows by day and tenant time zone with `generate_series` filling the gaps
  - **DSA:** *Mock*
