# Phase I specs: data and ML

Code lives in `data/` and `ml/`; the platform never writes to the core database.

Slices 48, 52 and 54 are split into lettered slices (48a–c, 52a–c, 54a–c): the original versions brought five technologies or three models in one step, which broke the rule that a technology arrives only after its trigger. The daily plan schedules the ML foundations theory (statistics, pandas, scikit-learn, boosting) on the days of 52a–52c.

All data here comes from the slice 15a simulator, which records what it planted in `sim/truth.json`. Several "Done when" lines check against that file.

### 48a · Every event is kept and can be queried

**Files:** `data/ingest/kafka_to_bronze.py`, `data/transforms/silver/{sales,sale_lines,stock}.py`, `data/lake/paths.py`, `notebooks/explore.ipynb`, `data/README.md`; Compose: `minio`

**Tables:** `bronze/events/` (raw envelopes as Parquet, partitioned by `tenant_id` and `event_date`); `silver/sales/`, `silver/sale_lines/`, `silver/stock_movements/` (deduplicated, typed, money as `DECIMAL(14,2)`)

**Steps**

1. Write down one question the slice 31 projections can't answer without a code change and a replay. That is the trigger.
2. MinIO in Compose with a separate bucket and credentials for the lake.
3. Kafka consumer group writes micro-batches of raw envelopes to Bronze; offsets committed after the file is written (at-least-once).
4. Silver job per source: deduplicate by `event_id`, cast types, write by partition; late events land in the partition of `occurred_at`.
5. Format lab on 10M lines: JSON vs Avro vs Parquet for size, write time and reading two columns.
6. DuckDB notebook reads Silver from MinIO and answers the question from step 1 and two more; the same transformation in pandas and Polars, with time and memory.
7. ADR: lakehouse vs a bigger Postgres vs only ClickHouse.

**Tests**

- `test_duplicate_event_appears_once_in_silver`
- `test_late_event_lands_in_its_event_date_partition`
- `test_money_columns_are_decimal_not_float`
- `test_silver_sales_count_matches_core_for_day`

**Done when:** `silver.sales` matches the core's completed sales for a day; the format lab numbers are in the README.

### 48b · Any day can be rebuilt

**Files:** `data/lake/catalog.py`, `data/dags/{bronze_to_silver,backfill}.py`, `data/jobs/compact.py`, `docs/runbooks/data/*`; Compose: `airflow`

**Steps**

1. Reproduce the trigger: kill the Silver job halfway, rerun it, count duplicates and half-written files.
2. Iceberg tables with a SQL catalog on Postgres (`pyiceberg`); ADR vs Delta and Hudi.
3. Every job writes one partition per run and commits it atomically; a rerun replaces the partition.
4. Airflow DAGs: small tasks, a data interval per run, retries with backoff, sensors on upstream partitions; DAG files only import from `data/`.
5. Backfill one month from the CLI, reading Kafka or a replica, never the primary.
6. Time travel query against yesterday's snapshot; compaction of small files.
7. Runbooks: a failed DAG at 03:00, rerunning one partition, a month's backfill.

**Tests**

- `test_rerun_of_partition_gives_identical_checksum`
- `test_killed_job_leaves_no_partial_partition`
- `test_backfill_does_not_connect_to_primary`

**Done when:** rerunning any day gives identical counts and checksums; a one-month backfill runs from one command.

### 48c · Dimensions change and the lake notices

**Files:** `data/cdc/debezium-postgres.json`, `data/transforms/silver/dimensions.py`, `deploy/observability/alerts/replication-slot.yaml`; Compose: `kafka-connect`

**Tables:** `bronze/cdc_<table>/`; `silver/products/`, `silver/customers/`, `silver/locations/` with every version of a row and its `lsn`

**Steps**

1. Reproduce the trigger: rename a product; no event carries the new name to the lake.
2. Logical replication with a publication limited to dimension tables; Debezium connector; topics `cdc.core.<table>`.
3. Initial snapshot of the existing tables, then streaming changes.
4. Silver keeps every row version, deduplicated by `(primary key, lsn)`.
5. Slot lag exported as a metric; drill: stop the connector, watch WAL grow, the alert fires.
6. ADR: outbox events vs CDC.

**Tests**

- `test_product_rename_creates_new_version_in_silver`
- `test_cdc_duplicates_removed_by_pk_and_lsn`
- The slot-lag alert fires in the drill

**Done when:** a rename in the core shows up in Silver within five minutes with the old version kept.

### 49 · Revenue in the warehouse equals the ledger

**Files:** `data/dbt/{models/staging,models/intermediate,models/marts,snapshots,tests}`, `data/dags/dbt.py`

**Models:** `fct_sales`, `fct_sale_lines`, `dim_product` (SCD2 snapshot), `dim_customer`, `dim_location`, `dim_date`; Gold aggregates

**Steps**

1. Write the grain of every fact table first. Staging from Silver; SCD2 for products from the 48c row versions; star-schema marts.
2. dbt tests (`not_null`, `unique`, `relationships`) plus a custom test reconciling revenue to a GL export. Until slice 40 exists, reconcile to the slice 23 profit report.
3. Incremental models; dbt docs; `dbt build` on sample data in CI; nightly run from Airflow.
4. The Analytics dashboard reads Gold.
5. Managed warehouse lab: load the same Silver sample into a BigQuery sandbox or a Snowflake trial, run the marts with that dbt adapter, record time and cost. ADR: when a managed warehouse beats Postgres.

**Done when:** Gold revenue equals the ledger to the tiyin; an as-of query shows a product's historical price correctly; the managed-warehouse comparison is in the README.

### 50 · Big aggregates run in minutes

A lab. At this data size one node wins, and the ADR says so; the point is to see a shuffle, a skewed task and a watermark with your own eyes.

**Files:** `data/spark/batch_aggregates.py`, `data/spark/streaming_sales_per_minute.py`, `data/spark/README.md`

**Steps**

1. Local Spark cluster in Docker; batch aggregate over 10M+ lines.
2. Find the skew from the largest tenant in the Spark UI; fix with salting; enable AQE; broadcast small dimensions.
3. Structured Streaming from the `sales` topic: 1-minute event-time windows, 10-minute watermark, Iceberg sink, checkpoints.
4. Kill and restart the stream.
5. The same batch aggregate in DuckDB and Polars; a table of time and operational effort per engine.

**Done when:** after the restart, counts equal the source with no gaps or duplicates; the README has before/after times and the engine comparison.

### 51 · Bad data never reaches Gold

**Files:** schema registry config, `data/quality/*`, `data/pii/policy.md`, `data/warehouse/roles.sql`, OpenLineage config

**Steps**

1. Schema registry with `BACKWARD` compatibility; the core's CI checks new event schemas against it.
2. A data contract per Silver table: owner, schema, SLA.
3. Quality checks (counts, nulls, ranges, freshness) gate Gold; failing rows go to quarantine. A volume check compares rows per tenant per day with a rolling baseline.
4. Phones hashed with a tenant salt in Silver; deletion requests reach every layer through Iceberg deletes.
5. Warehouse roles per consumer (analyst, ML, assistant); row-level security by `tenant_id`; PII columns masked.
6. Retention per layer through lifecycle rules; storage per tenant as a metric.
7. OpenLineage from Airflow and dbt; freshness SLO alerts.

**Done when:** a breaking schema change fails CI; an injected bad batch lands in quarantine with Gold unchanged; a deletion request removes a customer everywhere; the assistant's warehouse role can't read another tenant's rows.

### 52a · A model beats the forecast baseline

**Files:** `ml/features/demand.py`, `ml/training/forecast.py`, `ml/backtest.py`, `ml/labs/leakage.py`, `data/dags/train_forecast.py`; MLflow in Compose

**Tables:** `features.demand_daily` (variant, location, day, `feature_timestamp`, lags 7/14/28, rolling sums, price, promotion flag, stock-out days, weekday)

**Steps**

1. Point-in-time correct features with as-of joins; every row has a `feature_timestamp` earlier than its target day.
2. Reproduce the slice 43 baseline inside the pipeline on a rolling-origin backtest; WAPE per product class.
3. A global LightGBM model on the same backtest; early stopping on the validation fold.
4. Leakage lab: add a future feature, a target encoding fitted on the full set and a random split; record how each inflates validation and collapses on the backtest.
5. Every run tagged with the Iceberg snapshot ID, feature version and git SHA.
6. The pipeline publishes the model only for the classes where it beats the baseline; elsewhere the baseline stays.

**Tests**

- `test_no_feature_timestamp_after_target_day`
- `test_backtest_never_trains_on_future_rows`
- `test_rerun_of_run_id_reproduces_metrics`

**Done when:** the model beats the baseline's WAPE for fast movers; the README shows where it lost; the three planted leaks are caught.

### 52b · The shop knows who is about to leave

**Files:** `ml/features/customer.py`, `ml/training/churn.py`, `docs/adr/NNNN-churn-label.md`

**Steps**

1. Label: no purchase in the 60 days after date `d`, for customers active before `d`. Base rate per tenant.
2. Logistic regression baseline, then LightGBM; folds split by time.
3. Class weights vs oversampling inside the fold.
4. Report PR-AUC, the confusion matrix and the Brier score; calibrate (isotonic or Platt) and check predicted vs observed per decile.
5. Pick the threshold from a cost table (message cost, value of a kept customer).
6. SHAP values for single customers; write down whether the top features make sense.

**Tests**

- `test_feature_window_ends_before_label_window`
- `test_resampling_happens_only_inside_training_fold`
- `test_calibrated_probabilities_match_observed_rate_per_decile`

**Done when:** calibrated probabilities match observed rates per decile; the model finds the churners planted by the simulator better than "days since last visit" alone.

### 52c · Customers fall into stable groups

**Files:** `ml/training/segmentation.py`

**Steps**

1. RFM features, scaled.
2. k-means; choose k by elbow and silhouette; describe each segment in one sentence a shop owner would understand.
3. DBSCAN and hierarchical clustering on the same data; note why they disagree.
4. Relabel clusters against the previous run so segment IDs stay stable; store `segment_version`.

**Tests**

- `test_segment_labels_stable_between_runs_on_same_data`
- `test_every_customer_has_exactly_one_segment`

**Done when:** two nightly runs on nearly identical data move fewer than 2% of customers between segments.

### 53 · Models ship without copying files

**Files:** `services/ml-serving/`, `ml/pipelines/{train,evaluate,promote}.py`, `ml/monitoring/{drift,skew}.py`, `data/dags/ml.py`, `docs/model-cards/*`, Helm chart (after slice 35)

**Steps**

1. Model, feature transform and signature packaged as one artifact; the image is built from the registry version.
2. MLflow registry aliases; serving loads by alias with a 200 ms timeout and a baseline fallback.
3. Nightly batch inference → `forecast.published.v1` (consumed by planning); `customer_segment.changed.v1`.
4. Every prediction logged with features, output, model version and request ID, without PII, partitioned in the lake.
5. Skew check: a nightly sample scored with batch features and with online features; alert on a difference.
6. Shadow mode, then a 10% canary by tenant; `model.deployed.v1`.
7. Drift monitoring (PSI on features and predictions); weekly retraining DAG; rollback alert when live WAPE gets worse; one rehearsed rollback with a postmortem.
8. A model card per production model.

**Tests**

- `test_serving_falls_back_on_timeout`
- `test_shadow_model_does_not_affect_response`
- `test_prediction_log_has_model_version_and_no_pii`
- `test_canary_assignment_is_stable_per_tenant`
- A drift alert fires on an injected shift

**Done when:** a new model goes from training run to canary to production with no manual file copy; breaking the production model leads to a rollback within five minutes.

### 54a · Recommendations beat "most popular" offline

**Files:** `ml/recsys/{popular,cooccurrence,item_item,als,evaluate}.py`, serving route

**Steps**

1. Baselines: most popular per tenant and category; co-occurrence.
2. Item-item similarity on a sparse matrix; ALS with `implicit`; NDCG@10 on a time split.
3. Cold start rules for new products and customers.
4. Nightly top-N per customer and product; out-of-stock items filtered at read time.

**Tests**

- `test_time_split_has_no_future_interactions_in_train`
- `test_out_of_stock_items_never_recommended`
- `test_new_product_gets_category_fallback`

**Done when:** one recommender beats "most popular" on NDCG@10, or the README explains why none did.

### 54b · An experiment reaches an honest decision

**Files:** `modules/experiments/*`, `sim/traffic.py`, `data/dbt/models/marts/experiments/*`, `docs/decisions/*`

**Models:** `experiments` (`key`, `status`, `unit`, `variants`, `metric`, `min_sample`), `experiment_assignments` (derived, not stored, unless overridden)

**Steps**

1. Assignment by `hash(unit, experiment)`; exposure logged as `experiment.exposed.v1`; a kill switch.
2. Before the start: metric, minimum detectable effect, sample size, stopping rule.
3. The simulator sends traffic with a planted effect of known size recorded in `sim/truth.json`.
4. A/A test first. Then a peeking demonstration: check daily and count the false wins.
5. Analysis as a dbt model: difference, confidence interval, p-value, a guardrail metric.
6. A decision record with the numbers.

**Tests**

- `test_same_unit_always_gets_same_variant`
- `test_assignment_split_is_within_tolerance`
- `test_killed_experiment_serves_control`

**Done when:** the A/A test finds nothing; the A/B analysis recovers the planted effect inside its confidence interval.

### 54c · Suspicious cashiers surface on their own

**Files:** `ml/anomaly/{rules,features,isolation_forest}.py`, `modules/anomaly/*`

**Steps**

1. Rules baseline as a pure function with tests.
2. Per-cashier-per-shift features: refund share, discount depth, voids after payment, sales just under the approval threshold.
3. Isolation forest; rank alerts; measure precision in the top ten per day.
4. `anomaly.detected.v1` with evidence; the core writes an audit entry and notifies a manager, never blocks.
5. Manager reviews stored as labels for a later supervised model.

**Tests**

- `test_rules_flag_known_patterns`
- `test_anomaly_event_never_blocks_refund`
- `test_review_decision_stored_as_label`

**Done when:** the cashier planted by the simulator is in the top ten alerts on the first day.

### 55 · Managers ask about numbers in plain language

Reuses the LLM adapter (slice 57), the eval harness (58) and tracing (62) from Phase J. This slice adds only what needs the warehouse.

**Files:** `services/assistant/{api,sql,rag,evals}`

**Steps**

1. Text-to-SQL over Gold only: the slice 51 read-only role with row-level security, allowlisted views, parsed and validated with `sqlglot`, row limit, statement timeout. The SQL is returned with the answer.
2. Grounding check: every number in the answer exists in the query result; otherwise the answer is rejected.
3. RAG over help pages and policies with pgvector; every retrieval filtered by `tenant_id` and the user's permissions.
4. Golden set of 100 questions with expected results; evals in CI; prompt-injection cases inside retrieved documents.

**Tests**

- `test_retrieval_never_crosses_tenants`
- `test_generated_sql_rejected_unless_select_on_allowlisted_views`
- `test_answer_with_number_not_in_result_is_rejected`
- `test_unanswerable_question_says_so`
- An eval regression blocks the deploy
