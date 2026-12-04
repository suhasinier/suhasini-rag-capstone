# Week 11 Activity — Diagnose the Broken Eval Report

## 1. Diagnose

| Symptom | Layer | Most likely cause | Evidence to confirm |
|---|---|---|---|
| Task success rate: 0.55 | Process / Overall | The assistant is failing a significant number of evaluation tasks. | Inspect failed golden-set questions and expected answers. |
| Faithfulness: 0.61; hallucination rate: 0.39; g019 faithfulness: 0.20 | Generation | The model generates unsupported information instead of refusing when the documents do not contain an answer. | Inspect retrieved context, prompt, and generated answer for g019. |
| Answer relevance: 0.74 | Generation | Some answers do not fully address the user's question. | Compare generated answers against the complete questions and expected answers. |
| Context precision: 0.44; g004, g008, g011 | Retrieval | Top-3 retrieval includes irrelevant chunks, indicating poor ranking. | Inspect retrieved top-3 chunks and their relevance to each question. |
| Context recall: 0.58; g015 recall: 0.33 | Retrieval | Retrieval misses information needed for multi-part or multi-hop questions. | Inspect retrieved chunks and compare them with all reference facts required for g015. |
| Tool success rate: 0.00 | Process / Tool | Tool usage may be unimplemented, unavailable, or incorrectly measured. A zero alone does not prove tool failure. | Check whether any tool calls were expected and inspect tool-call logs. |
| Cache hit rate: 12% | Cache | Cache reuse is low, possibly because cache entries were cleared, keys changed, or questions differed. | Inspect cache lookup logs, keys, and hit/miss counts. |
| Cache-hit accuracy: 0.70 vs cache-miss accuracy: 0.83 | Cache | Cached answers are less accurate than newly generated answers, possibly due to stale entries or incorrect invalidation. | Compare cached answers with current answers and inspect cache versioning and invalidation logs. |
| KB contains both v2.w10 and v3.w11 | Process | The knowledge base changed during evaluation, so results do not represent one consistent corpus version. | Inspect ingestion timestamps and source-version metadata. |
| Escalation rate: 0.00 | Process | Escalation may not be implemented or instrumented. Zero does not establish that escalation behaviour is correct. | Check escalation requirements, triggers, and logs. |

## 2. Prescribe

| Problem | Fix | Layer |
|---|---|---|
| Low task success | Investigate failed golden-set questions and fix the underlying retrieval or generation failures. | Overall |
| Unsupported answers | Tighten the generation prompt to answer only from retrieved evidence and abstain when evidence is missing. | Generation |
| Incomplete answers | Require the model to address every part of a multi-part question. | Generation |
| Low context precision | Improve reranking, tune top-k, and filter irrelevant chunks. | Retrieval |
| Low context recall | Improve chunk coverage and use query decomposition for multi-hop questions. | Retrieval |
| Tool success is zero | Mark as N/A if tools are not in scope; otherwise test tool execution and logging. | Process / Tool |
| Low cache hit rate | Check cache keys, persistence, and invalidation before changing cache settings. | Cache |
| Lower cache-hit accuracy | Invalidate stale entries after document updates and include KB versioning in cache keys. | Cache |
| Mixed KB versions | Freeze one corpus version and rerun the complete evaluation. | Process |
| Escalation is zero | Mark as N/A if escalation is not implemented; otherwise define triggers and test escalation behaviour. | Process |

## 3. Set Defensible Thresholds

Sam's thresholds of 0.30 are too low to demonstrate acceptable quality. They allow seriously weak evaluation results to pass.

Proposed initial thresholds:

| Metric | Proposed threshold |
|---|---:|
| Task success rate | ≥ 0.85 |
| Grounded response rate | ≥ 0.90 |
| Hallucination rate | ≤ 0.05 |
| Context precision | ≥ 0.80 |
| Faithfulness | ≥ 0.90 |
| Answer relevance | ≥ 0.85 |
| Context recall | ≥ 0.80 |
| Cache-hit accuracy | ≥ 0.90 |

Tool success rate and escalation rate should be reported as **N/A** when those capabilities are not implemented or not applicable, rather than reporting misleading zero values.

**Rule:** Use stricter thresholds for safety-related measures such as faithfulness and hallucination, and set retrieval thresholds high enough to demonstrate that relevant evidence is being found.

These are provisional targets, not proven baselines. Final thresholds should be established by running a representative golden set against a stable KB version, reviewing failure cases, and measuring repeatability across evaluation runs.

## 4. DR #2 Statement — Defend Your Numbers

This assistant is not ready to ship for M2. The task success rate of 0.55, faithfulness of 0.61, and hallucination rate of 0.39 indicate that the assistant cannot yet provide consistently reliable answers. The first priority is to fix retrieval quality, particularly low context precision and recall, because the model cannot produce reliable answers if relevant evidence is missing or irrelevant chunks are retrieved. The second priority is to fix generation grounding and cache correctness, especially unsupported answers such as g019 and the lower accuracy of cache hits compared with cache misses. The evaluation must then be rerun using a single frozen KB version with defensible thresholds. Until these issues are resolved and verified, the claim that all tests are green is not sufficient evidence for an M2 release.