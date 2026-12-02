# DR #1 Summary — M1

## 1. What You Built

This capstone is an AI-powered CBSE Class 9 Curriculum Assistant for teachers and students. Teachers can use it to find curriculum information while planning lessons and assessments, while students can directly ask questions to clarify curriculum-related concepts. The goal is to reduce manual searching across CBSE curriculum documents and provide concise, evidence-grounded answers. By M1, the W4 API foundation (`/ask`, `/ask_batched`, and `/health`) is in place, along with a 20-question Golden Set and an evaluation layer using LLM-as-judge, pairwise prompt comparison, and Critic-Creator experiments. This establishes a baseline for measuring the impact of retrieval and later RAG improvements.

## 2. What You Measured

The W5 `eval-run-001` baseline evaluated all 20 Golden Set questions. Average accuracy was **3.35/4.00**, average groundedness was **3.30/4.00**, and average format was **3.70/4.00**. Accuracy scores were 4 for 10 entries, 3 for 8, 2 for 1, and 1 for 1. The weaker results were concentrated mainly in harder and edge questions, particularly g019 and g020.

The pairwise comparison produced 2 V1 wins, 3 V2 wins, 7 ties, and 8 ambiguous results, with a 40% position-bias indicator. The result is inconclusive; neither prompt can be declared the winner. The Critic-Creator experiments on g019 and g015 both converged in Round 1 with scores of 4/4/4. These runs demonstrate early convergence, but not improvement through critic feedback.

## 3. Top 3 Things I Want to Discuss

1. **Evaluation:** Are the current accuracy and groundedness results suitable as the M1 baseline, or should the evaluation rubric be refined before later retrieval experiments?

2. **Prompt comparison:** Given the 40% position-bias indicator and eight ambiguous results, what changes would make future prompt comparisons more reliable?

3. **RAG improvement:** Which retrieval strategy should be prioritised to improve answers to harder and edge questions while keeping cost under control?

## 4. What I’ll Defend If Asked

- **Why gpt-4o-mini?** W4 showed broadly similar answer quality to gpt-4o at substantially lower cost. Therefore, gpt-4o-mini is the default, while gpt-4o can be considered for harder cases.

- **Why a 20-question Golden Set?** It provides a fixed evaluation baseline covering 14 happy-path, 4 harder, and 2 edge questions, allowing later improvements to be measured consistently.

- **Why not declare a prompt winner?** The pairwise experiment had eight ambiguous cases and a 40% position-bias indicator. Although V2 had three wins against V1's two, the evidence is insufficient to declare either prompt superior.