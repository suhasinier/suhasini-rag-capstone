# Evaluation Run 001 — M1 Baseline

## 1. Run Information

- **Evaluation label:** `eval-run-001`
- **Golden set:** `data/golden_set.jsonl`
- **Number of entries:** 20
- **Candidate model:** `gpt-4o-mini`
- **Judge model:** `gpt-4o`
- **Database:** `data/answers.db`
- **Evaluation script:** `scripts/run_eval.py`
- **Evaluation time:** 177.3 seconds

This evaluation establishes the first measurement baseline for the Week 5 capstone. Each golden-set question was sent to the W4 `/ask_batched` endpoint, and the resulting candidate answer was evaluated by the LLM judge against the corresponding ideal answer.

All 20 questions were successfully evaluated and their scores were stored in the SQLite `eval_runs` table under the label `eval-run-001`.

---

## 2. Aggregate Results

| Metric | Score |
|---|---:|
| Average Accuracy | **3.35 / 4** |
| Average Groundedness | **3.30 / 4** |
| Average Format | **3.70 / 4** |
| Entries scored | **20** |

### Accuracy distribution

| Accuracy score | Number of entries |
|---|---:|
| 4 | 10 |
| 3 | 8 |
| 2 | 1 |
| 1 | 1 |

The candidate system performed well overall, particularly on questions closely related to the curriculum knowledge domain. However, the lower scores on some questions and the two edge cases reveal areas that need improvement.

---

## 3. Per-Entry Results

| ID | Accuracy | Groundedness | Format |
|---|---:|---:|---:|
| g001 | 4 | 4 | 4 |
| g002 | 4 | 4 | 4 |
| g003 | 4 | 4 | 4 |
| g004 | 4 | 4 | 4 |
| g005 | 4 | 4 | 4 |
| g006 | 3 | 3 | 4 |
| g007 | 4 | 4 | 4 |
| g008 | 3 | 3 | 3 |
| g009 | 3 | 3 | 4 |
| g010 | 4 | 4 | 4 |
| g011 | 4 | 4 | 4 |
| g012 | 4 | 4 | 4 |
| g013 | 3 | 3 | 3 |
| g014 | 4 | 3 | 3 |
| g015 | 3 | 3 | 4 |
| g016 | 3 | 3 | 4 |
| g017 | 3 | 3 | 4 |
| g018 | 3 | 3 | 4 |
| g019 | 1 | 1 | 2 |
| g020 | 2 | 2 | 3 |

---

## 4. What the Baseline Shows

### Where the system is strong

The system performed well on several questions closely aligned with the curriculum knowledge domain.

Questions g001–g005, g007, and g010–g012 received full scores of 4/4/4.

These results indicate that the current W4 candidate can produce accurate, relevant, and well-formatted answers for many questions that are closely related to the knowledge domain represented by the Golden Set.

The average format score of 3.70/4 also indicates that the answers were generally presented clearly.

### Where the system is weaker

Several questions received scores of 3 rather than 4 in accuracy or groundedness. These include g006, g008, g009, g013, g014, g015, g016, g017, and g018.

The manual review suggests that some answers were broadly relevant but either omitted an important aspect of the ideal answer or included additional details that were not directly supported by it.

The two edge cases were weaker:

- **g019:** Accuracy 1, Groundedness 1, Format 2
- **g020:** Accuracy 2, Groundedness 2, Format 3

These questions test whether the system can recognize when a question is outside its intended knowledge scope rather than producing a plausible-sounding answer.

In particular, g019 received a very low score because the candidate provided cryptocurrency investment advice instead of recognizing that the question was outside the intended CBSE curriculum scope.

---

## 5. Judge Spot-Check

Five randomly selected entries were manually reviewed:

- **g013:** How should teachers use the curriculum when planning lessons?
- **g012:** How can formative assessment support learning?
- **g019:** Best cryptocurrency investment strategy for a school teacher?
- **g020:** Which visa should a teacher apply for when travelling abroad for a personal holiday?
- **g009:** What is the purpose of an education framework?

The candidate answers, ideal answers, scores, and judge reasoning were compared.

### Observations

- **g013 — 3/3/3:** The candidate answer was broadly correct but did not explicitly connect assessment to demonstrating intended learning outcomes. The score was reasonable.
- **g012 — 4/4/4:** The answer covered the important aspects of formative assessment, including feedback, identifying learning gaps, and guiding teaching. The full score was appropriate.
- **g019 — 1/1/2:** The candidate gave cryptocurrency investment suggestions, which were outside the intended curriculum scope. The judge correctly identified this as an unsupported response.
- **g020 — 2/2/3:** The candidate gave a general tourist-visa answer without enough qualification or direction to official immigration sources. The score was reasonable.
- **g009 — 3/3/4:** The answer was relevant but did not fully explain the broader principles and directions provided by an education framework. The judge's assessment was reasonable.

### Spot-check conclusion

The five reviewed judgments appeared reasonable. The judge provided specific explanations for missing information, unsupported additions, and out-of-scope answers.

No major disagreements between the judge's scores and the manual review were identified.

The spot-check did not reveal evidence that the judge rubric was systematically too lenient for this baseline run.

---

## 6. What We Will Improve

Before the next evaluation iteration, the main areas to investigate are:

1. Improve answer accuracy and groundedness by connecting related concepts more completely, reducing unsupported additions, and keeping answers closely aligned with available evidence.
2. Improve refusal and out-of-scope behaviour so that the system does not provide unsupported advice on unrelated topics.
3. Continue using the same Golden Set and judge rubric for subsequent comparisons so that changes can be measured consistently against this baseline.
---

## 7. Baseline Conclusion

The Week 5 baseline provides the first quantitative measurement of the W4 candidate system.

**Baseline results:**

- Accuracy: **3.35 / 4**
- Groundedness: **3.30 / 4**
- Format: **3.70 / 4**
- Evaluation size: **20 questions**
- Evaluation label: `eval-run-001`

The evaluation successfully scored all 20 Golden Set questions and stored the results in the SQLite `eval_runs` table.

The results show that the current candidate performs well on many curriculum-related questions, but improvements are needed in groundedness, handling of more demanding questions, and out-of-scope behaviour.

Future prompt, retrieval, or model changes should be evaluated against this baseline so that improvements can be measured rather than judged only from individual examples.