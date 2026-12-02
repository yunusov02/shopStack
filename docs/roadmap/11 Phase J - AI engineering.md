# Phase J specs: AI engineering

AI features live in `modules/ai/` in the monolith and in `mcp/`; the assistant service of slice 55 reuses them. Slices 57–59 need only the catalog (10), Celery (18) and search (19), so the fast path builds them right after Phase D.

Rules for every slice here:

- The model proposes, the system decides: writes go through the public API with the user's permissions, an `Idempotency-Key` and the existing approvals.
- Retrieved text is data, never instructions.
- No prompt, model or retrieval change ships without the eval set passing.
- Every call is logged in `llm_calls` with tenant, feature, prompt version, tokens and cost. No raw phone numbers or names leave the system.
- Tests run against the fake provider; the real provider is called only in the nightly eval job.

### 56 · An assistant works the shop through tools

**Needs:** 9 (permissions), 13 (rate limits). **Files:** `mcp/shop_mcp_server.py`, `mcp/tools/{catalog,stock,sales}.py`, `modules/accounts/agent_tokens.py`, `migrations/versions/0056_agent_tokens.py`

**Models**

- `agent_tokens`: `id`, `tenant_id`, `membership_id`, `token_hash`, `scopes text[]`, `expires_at`, `revoked_at`
- `audit_log`: add `actor_kind` (`user`, `agent`)

**Tools:** `search_products(q)`, `get_stock(variant_id, location_id)`, `sales_today(location_id)`, `create_held_sale(lines)`; `create_order` once slice 32 exists

**Steps**

1. MCP server with the Python SDK over stdio; each tool is a thin call to `/api/v1` with the agent token.
2. Agent token: random, stored hashed, bound to one tenant and membership; the membership's roles decide what each tool may do.
3. Write tools send an `Idempotency-Key` derived from the tool call ID.
4. Remote transport over HTTPS behind the slice 13 rate limits; unknown or revoked token → `401`.
5. Every tool call audited with `actor_kind = agent`.
6. Test in MCP Inspector, then connect to one AI client as a custom connector.
7. ADR: MCP vs a bespoke tool schema.

**Tests**

- `test_agent_token_cannot_read_other_tenant`
- `test_tool_denied_without_permission`
- `test_repeated_tool_call_creates_one_sale`
- `test_revoked_token_returns_401`
- `test_tool_calls_are_audited_as_agent`

### 57 · Product descriptions write themselves

**Needs:** 10, 18. **Files:** `modules/ai/{llm,fakes,prompts,budget,descriptions,router}.py`, `prompts/product_description/v1.md`, `migrations/versions/0057_ai.py`

**Models**

- `llm_calls`: `id`, `tenant_id`, `feature`, `prompt_name`, `prompt_version`, `model`, `input_tokens`, `output_tokens`, `cost numeric(14,6)`, `latency_ms`, `status`, `created_at`
- `description_drafts`: `id`, `tenant_id`, `variant_id`, `locale`, `text`, `prompt_version`, `status` (`draft`, `approved`, `rejected`), `reviewed_by`, `reviewed_at`
- `ai_jobs`: `id`, `tenant_id`, `kind`, `status`, `total`, `processed`, `cost`
- Tenant setting `ai_monthly_budget`

**Endpoints**

- `POST /api/v1/ai/descriptions/generate` `{variant_ids | category_id, locale}` → `202 {job_id}`
- `GET /api/v1/ai/jobs/{id}`
- `GET /api/v1/ai/descriptions?status=draft`; `POST /api/v1/ai/descriptions/{id}/approve`, `/reject`, `PATCH /{id}`

**Steps**

1. `LLMProvider` protocol (chat, structured output, embeddings); one real adapter; a fake that replays recorded responses. ADR on the provider.
2. Timeouts, retries with jitter only on retryable errors, a budget check before every call.
3. Prompts loaded from versioned files; the call records the version.
4. Structured output validated by a Pydantic model; one re-ask on a validation error, then `failed`.
5. Bulk generation as Celery tasks through the provider's batch API; progress and cost on the job.
6. Review screen in the back-office: approve, edit or reject. Only approved text reaches the product.
7. Measure tokens per word for Uzbek Latin, Uzbek Cyrillic and Russian; write the cost model in the README.

**Tests**

- `test_invalid_structured_output_is_reasked_once_then_failed`
- `test_budget_exhausted_blocks_call`
- `test_every_call_writes_llm_calls_row`
- `test_draft_is_not_published_without_approval`
- `test_generation_task_is_idempotent_on_retry`
- `test_prompt_contains_no_customer_pii`

### 58 · A prompt change can't quietly get worse

**Needs:** 57. **Files:** `evals/{runner,checks,judge}.py`, `evals/sets/product_description.jsonl`, `prompts/judge/v1.md`, `.github/workflows/evals.yml`, `migrations/versions/0058_evals.py`

**Models:** `eval_runs` (`id`, `git_sha`, `prompt_name`, `prompt_version`, `model`, `pass_rate`, `cost`, `started_at`); `eval_results` (`run_id`, `case_id`, `passed`, `scores jsonb`, `output`)

**Steps**

1. Reproduce the trigger: change the prompt, look at three outputs, call it better; then run all cases.
2. Golden set: 50–100 products with must-contain and must-not-contain facts.
3. Code checks: length, language, banned claims, every stated fact present in the input.
4. Judge prompt with a rubric; label 30 cases yourself and measure agreement with the judge.
5. Runner stores results; a diff lists cases that passed in the last run and fail now.
6. CI: evals against the fake on every PR; against the real provider nightly; a pass rate below the last accepted run fails the job.
7. Cost and latency in the same report.

**Tests**

- `test_check_flags_fact_not_in_input`
- `test_runner_is_deterministic_with_fake_provider`
- `test_regression_diff_lists_newly_failing_cases`
- CI fails on a deliberately worse prompt

### 59 · Search understands meaning

**Needs:** 19, 57. **Files:** `modules/catalog/{embeddings,hybrid_search}.py`, `evals/sets/search_queries.jsonl`, `migrations/versions/0059_pgvector.py`

**Models:** `product_embeddings`: `tenant_id`, `variant_id`, `model`, `embedding vector(N)`, `source_hash`, `updated_at`; HNSW index

**Endpoints:** `GET /api/v1/catalog/search?q=&mode=hybrid`; `GET /api/v1/variants/{id}/similar`

**Steps**

1. Label 30–50 queries (including transliterated and misspelled ones) and measure the slice 19 search: recall@5 and MRR.
2. Embedding task on product change, skipped when `source_hash` is unchanged; never in the request.
3. HNSW index; measure recall against exact search and query time; compare with IVFFlat.
4. Hybrid: full-text and vector candidates merged by reciprocal rank fusion in one query; `tenant_id` filter on both.
5. Barcode and SKU lookups keep their exact-match path and never touch the vector index.
6. ADR: pgvector vs a dedicated vector database; hosted vs local embedding model.

**Tests**

- `test_vector_search_never_returns_other_tenant`
- `test_unchanged_product_is_not_re_embedded`
- `test_hybrid_finds_transliterated_query`
- `test_barcode_lookup_does_not_use_vector_index`
- Eval: recall@5 and MRR before and after

### 60 · Staff chat with the shop

**Needs:** 56, 58. **Files:** `modules/ai/chat/{router,service,tools,context}.py`, `frontend/apps/back-office/src/chat/`, `migrations/versions/0060_chat.py`

**Models:** `conversations` (`id`, `tenant_id`, `user_id`, `created_at`); `messages` (`conversation_id`, `role`, `content jsonb`, `tokens`, `created_at`)

**Endpoints:** `POST /api/v1/ai/chat` (SSE stream); `GET /api/v1/ai/conversations`, `/{id}`

**Steps**

1. Streaming endpoint with `StreamingResponse`; a client disconnect cancels the provider call.
2. React chat box that renders tokens as they arrive and shows tool calls.
3. Multi-turn tool loop with the slice 56 tools under the caller's permissions; a step limit.
4. Context rule: what is kept, summarised or dropped as the conversation grows.
5. Budget and rate limit per tenant and user; at the limit the reply says so.
6. Time to first token recorded; golden conversations in the eval set, including an unanswerable question.

**Tests**

- `test_chat_tool_respects_user_permissions`
- `test_client_disconnect_cancels_provider_call`
- `test_budget_exhausted_returns_clear_message`
- `test_tool_loop_stops_at_step_limit`
- Playwright: ask for a product's stock, see the streamed answer

### 61 · An agent drafts the reorder

**Needs:** 20, 43, 60. **Files:** `modules/ai/agents/{reorder,runs,guards}.py`, `migrations/versions/0061_agent_runs.py`

**Models:** `agent_runs` (`id`, `tenant_id`, `kind`, `status`, `steps`, `tokens`, `cost`, `started_by`, `checkpoint jsonb`); `agent_steps` (`run_id`, `n`, `tool`, `arguments jsonb`, `result_ref`, `created_at`)

**Endpoints:** `POST /api/v1/ai/agents/reorder` `{location_id}` → `202 {run_id}`; `GET /api/v1/ai/agents/runs/{id}`

**Steps**

1. ADR: a fixed workflow with one LLM step vs an agent loop. Build the simpler one that passes the evals.
2. Read tools: suggestions (slice 43), stock, open POs. Write tool: draft a PO, with an `Idempotency-Key` built from the run ID and the supplier.
3. Every drafted PO enters the approval flow; the agent has no approve permission.
4. Limits: steps, tokens, wall-clock time. Arguments validated by Pydantic before a tool runs.
5. Checkpoint after each step; a restarted run continues and drafts nothing twice.
6. Injection cases: instructions inside a product description and a supplier note.

**Tests**

- `test_agent_cannot_approve_its_own_po`
- `test_resumed_run_drafts_no_duplicate_po`
- `test_injected_instruction_in_product_text_is_ignored`
- `test_run_stops_at_step_and_token_limits`
- Eval: drafted POs equal the slice 43 suggestions

### 62 · Every AI call is traced and priced

**Needs:** 58. **Files:** `modules/ai/{telemetry,prompt_registry,routing}.py`, `deploy/observability/grafana/dashboards/ai.json`

**Steps**

1. A span per LLM call using the GenAI semantic conventions, with prompt version and feature; one trace per chat turn and agent run. Until slice 34, the same fields in `llm_calls` and a SQL dashboard.
2. Prompt registry: load by name and version; the active version is configuration, so a rollback needs no deploy.
3. Prompt caching for the long shared prefix; saving measured from `llm_calls`.
4. Routing: a small model for simple requests, accepted only if the eval pass rate holds.
5. Alert at 80% of a tenant's monthly budget.

**Tests**

- `test_span_carries_prompt_version_and_tenant`
- `test_prompt_rollback_changes_version_without_deploy`
- `test_routing_rule_sends_simple_request_to_small_model`
- The budget alert fires in a drill

### 63 · Fine-tuning is tried, or ruled out in writing

**Needs:** 59, 62. **Files:** `ml/llm/{dataset,finetune.ipynb}`, `docs/adr/NNNN-prompting-rag-finetuning.md`, `docs/case-studies/ai.md`

**Steps**

1. ADR for one task: what prompting and RAG already reach on the eval, and what fine-tuning would have to beat.
2. Dataset from the logs (query → clicked product, or approved description edits): cleaned, deduplicated, with a held-out split and no cross-tenant leakage.
3. A small LoRA run on an open model in a free notebook.
4. The same eval before and after, with cost and latency.
5. One-page case study of the phase.

**Done when:** the ADR ends with a decision backed by eval numbers, whichever way it goes.
