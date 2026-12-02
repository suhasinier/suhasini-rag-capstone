
# ADR 0002 — /ask API Contract

**Status:** Locked from Week 3.
**Defended at:** Design Review #1 (Week 5).
**Owners:** Suhasini
**Date:** 2026-10-04

## Context

By end of W3 the capstone has a FastAPI service. Every later week of this
programme will change something about the answer-generation core — different
models in W4, retrieval added in W6, reranking in W7+, agents in W19+. The
service's HTTP surface, however, needs to stay stable so that callers (the
Streamlit UI today, the evaluation harness in W5, eventually production
consumers) don't have to rewrite their integration each week.

This ADR locks the API contract for /ask, /ask_batched, and /health.

## Decision

### Endpoint: `POST /ask`

**Request body (`Question`):**

| Field    | Type | Required | Notes                              |
|----------|------|:--------:|------------------------------------|
| question | str  |   Yes    | Free text.                         |

**Response:** streamed `text/plain`. FastAPI first receives the complete
answer from the W2 pipeline and then sends it to the client word by word.
The complete response, if you concatenate every chunk, is the full answer.

### Endpoint: `POST /ask_batched`

Same input contract as `/ask`. Returns the full `Answer` body (JSON) without
streaming. Used for testing and for callers that can't consume streams.

**Response body (`Answer`):**

| Field        | Type  | Required | Notes                                       |
|--------------|-------|:--------:|---------------------------------------------|
| content      | str   |   Yes    | The generated answer.                       |
| cost_usd     | float |   Yes    | Cost of this call. Placeholder in W3; real in W4. |
| retries      | int   |   Yes    | Number of retries that fired in this call.  |

**Internal note:** The W2 pipeline that powers these endpoints uses different
field names internally (`text` instead of `question` and `content`). The
translation between the public contract and the internal model lives inside
each endpoint handler in `api/main.py`. This separation is intentional —
the internal model can change in W4+ without breaking the contract.

### Endpoint: `GET /health`

Returns `{"status": "ok"}` with HTTP 200 when the service is alive.

### Endpoint: `GET /metrics`

Returns request counts grouped by endpoint path and the total number of
requests received. This endpoint supports basic observability.

### Error responses

- `422 Unprocessable Entity` — request fails Pydantic validation. Body
  follows FastAPI's default `{detail: [...]}` shape.
- `5xx` — server-side errors, including errors raised while processing
  an upstream LLM request. Exact error handling depends on the exception
  and the server configuration.

## Versioning Rule

- The `/ask` contract is locked from Week 3.
- Don't change the existing public request or response shape in a
  backward-incompatible way.
- **Don't introduce a new API version** for additive or internal changes:
  - New optional fields on Answer
  - Internal model swaps (including changes to the W2 pipeline's `text`-named fields)
  - Logging / observability changes
  - Retry-policy tweaks
  - Internal prompt edits
- **Introduce `/v2/ask`** for breaking changes:
  - Field removal or rename on the public shape (Question, Answer)
  - Type change on a public field
  - Required ↔ optional change
  - Semantic change to a field's meaning
  - Change to the error-response shape
- When `/v2/ask` ships, the existing `/ask` contract runs in parallel for
  **at least 2 weeks** before retirement; consumers get an `X-Deprecation`
  warning header.
- Schema versioning on the response body lands in W4 (`schema_version` field
  added to `Answer`). The endpoint contract is separate from the body schema.

## Consequences

- **Positive.** The Streamlit UI, the W5 eval harness, and any later consumer
  integrate once. W4 → W30 internal changes happen behind the contract.
- **Negative.** We commit to maintaining the existing `/ask` contract even
  when its internals become legacy. Acceptable cost.
- **Open.** Authentication is out of scope for v1. When we layer it in W28/W29
  it will require an `Authorization` header but won't change the request or
  response shape itself.

## Tests securing this contract

- `tests/test_api.py::test_ask_rejects_missing_question` — validation contract.
- `tests/test_api.py::test_health_returns_ok` — /health contract.
- _(In W4)_ `tests/test_contract.py` — snapshot-test the `/openapi.json` to
  detect accidental contract breakage in CI.
