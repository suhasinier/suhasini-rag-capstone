# Week 9 KPI Snapshot — Hybrid Retrieval + Reranking

**Date:** 2026-12-04

**Project:** CBSE/NCERT Education and Curriculum Assistant

**Qdrant collection:** `capstone_chunks_v2`

## 1. Retrieval Stack

- **Dense retrieval:** `text-embedding-3-small` (1536 dimensions)
- **Vector store:** Qdrant Cloud
- **Sparse retrieval:** BM25 using `rank-bm25` / `BM25Okapi`
- **Fusion:** Reciprocal Rank Fusion (RRF), `k=60`
- **Reranker:** `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **Hybrid candidate pool:** Up to 10 candidates
- **Final results:** Top 3 after cross-encoder reranking

## 2. Headline Retrieval Results

| Metric | W8 — Dense only | W9 — Hybrid + Rerank | Delta |
|---|---:|---:|---:|
| Precision@3 | 0.667 (66.7%) | 0.556 (55.6%) | -0.111 |
| Precision@5 | 0.833 (83.3%) | 0.778 (77.8%) | -0.056 |

**Interpretation:** W9 did not improve either precision measure over the W8 baseline on this evaluation set.

## 3. Standard KPI Snapshot

The same eight KPI categories introduced in Week 6 are retained for consistent weekly tracking.

| KPI | W8 Baseline / Status | W9 Value / Status | Notes |
|---|---|---|---|
| Task success rate | Not available here | Not measured | Answer acceptability was not evaluated in this W9 run |
| Grounded response rate | Pending measurement | Not measured | No W9 grounded-response evaluation was run |
| Retrieval hit rate | 88.89% (16/18) | Not directly comparable | W9 reports Precision@3 and Precision@5 separately |
| Cost per query | Pending measurement | Not measured | No W9 cost measurement collected |
| Latency p50 / p95 | Pending measurement | Not measured | Cross-encoder latency has not been benchmarked |
| Tool / function success | N/A | N/A | Not applicable to this retrieval evaluation |
| Escalation rate | N/A | N/A | Human escalation was not evaluated |
| Stakeholder NPS | N/A | N/A | Stakeholder feedback was not collected |

## 4. Evaluation Method

- Used the existing 20-question golden set.
- 18 questions were in-corpus.
- 2 questions were out-of-corpus.
- Compared the W8 dense retrieval baseline with W9 hybrid retrieval and cross-encoder reranking.
- Precision calculations used the 18 in-corpus questions.
- Out-of-corpus questions g019 and g020 were excluded from the precision calculations.
- Per-question results are recorded in `docs/wk9-precision-delta.md`.

## 5. What Changed in Week 9?

- W8 used pure dense retrieval.
- W9 introduced BM25 sparse retrieval alongside dense retrieval.
- RRF combined the two ranked result lists.
- A local cross-encoder reranked the hybrid candidate pool.
- The Qdrant collection `capstone_chunks_v2` was preserved.
- The existing answer-generation flow was retained.

## 6. Key Findings and Limitations

- Precision@3 decreased from 66.7% to 55.6%.
- Precision@5 decreased from 83.3% to 77.8%.
- Questions g004 and g018 changed from top-3 hits in W8 to misses in W9.
- No questions were fixed at top 3 by W9.
- Out-of-corpus abstention behaviour for g019 and g020 has not yet been evaluated.
- The BM25 index is built from the Qdrant collection when the retrieval module loads.
- Cross-encoder inference is local, but its latency has not been benchmarked.

**Important:** These results show that this particular W9 implementation scored below the W8 baseline on this 18-question in-corpus evaluation set. They do not establish that hybrid retrieval is generally worse than dense retrieval.

## 7. Overall Week 9 Conclusion

Week 9 introduced a hybrid retrieval and reranking architecture, but the measured precision results did not improve over the Week 8 dense-only baseline.

The next improvement should focus on investigating the retrieval failures, especially g004 and g018, and evaluating out-of-corpus abstention behaviour.

Operational measurements such as grounded response rate, cost per query and latency remain pending and should be collected in a future evaluation.