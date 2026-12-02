# DR #1 Peer Review Form — Simulated Review

> **Review status:** AI-simulated peer dry-run  
> **Important:** This is a simulated review for preparation. It is not feedback from an actual cohort peer.

## Project

**CBSE Class 9 Curriculum Assistant**

## Reviewer

**Name:** AI-simulated independent reviewer (not a human peer)

## Date

**2 December 2026**

## 1. Problem and User

**Is the target user clearly defined?**

**Comments:**

The project identifies two user groups: CBSE Class 9 teachers as primary users and students as direct secondary users. The stakeholder map also identifies an academic coordinator, assessment coordinator and school IT/data-privacy coordinator.

The use case is understandable. However, the project should explain more clearly how the needs of teachers and students differ and how the assistant will serve both groups without providing unsupported information.

## 2. Solution

**Is the proposed solution appropriate for the identified user and problem?**

**Comments:**

A curriculum assistant that answers questions using CBSE-related documents is an appropriate solution for helping teachers and students find curriculum information.

The project should ensure that answers are grounded in the selected documents, use understandable language and provide source references when available. It should also acknowledge when a question is outside the document scope.

The current evaluation demonstrates prompt behaviour, but the pairwise experiment does not yet test retrieval-grounded answers from the actual CBSE corpus.

## 3. Evidence

**Does the project provide sufficient evidence for its M1 decisions?**

**Comments:**

The project has useful experimental evidence:

- W4 model and cost comparison was completed.
- W5 evaluation baseline contains 20 scored questions.
- The LLM-as-judge produced average scores of 3.35 for accuracy, 3.30 for groundedness and 3.70 for format.
- Pairwise comparison produced 2 V1 wins, 3 V2 wins, 7 ties and 8 ambiguous results.
- The pairwise position-bias rate was 40%, indicating that the prompt comparison is inconclusive.
- Critic-Creator experiments were completed on selected harder questions.

The evaluation baseline is a useful starting point. However, the pairwise experiment does not establish that V2 is better than V1. Further testing with actual document retrieval is necessary.

## 4. Evaluation

**Are the evaluation metrics and golden set appropriate for measuring system quality?**

**Comments:**

The 20-question Golden Set follows the required 14 happy-path, 4 harder and 2 edge distribution. It tests curriculum concepts, learning outcomes, assessment, pedagogy and out-of-scope questions.

The evaluation metrics cover accuracy, groundedness and format. These are useful dimensions for assessing answer quality.

However, the current Golden Set focuses mainly on general education concepts. It does not extensively cover individual CBSE Class 9 subjects such as Mathematics, Science, English and Social Science.

Future evaluation should include subject-specific questions, document retrieval performance and source-citation correctness.

## 5. Questions / Challenges

### Question 1

How will you ensure that the assistant's answers are actually supported by the CBSE documents rather than relying on the language model's general knowledge?

### Question 2

Your pairwise experiment shows a 40% position-bias rate. How will you decide which prompt is better when the current experiment does not provide a reliable winner?

### Question 3

How will you evaluate whether the assistant gives equally useful and understandable answers to teachers and Class 9 students, whose information needs may differ?

## 6. Strengths

**What is the strongest aspect of the project?**

The project has a clearly identified educational use case and a structured evaluation approach. It does not rely only on demonstrations; it includes a Golden Set, quantitative evaluation, manual inspection of judge results and prompt-comparison experiments.

The project also identifies limitations instead of presenting inconclusive results as successful improvements.

## 7. Risks / Concerns

**What is the biggest risk or concern you see?**

The main concern is whether the assistant can consistently provide accurate, document-grounded answers from the selected CBSE corpus.

The current W5 experiments primarily assess general answer and prompt behaviour. They do not yet establish retrieval quality or reliable source attribution.

The Golden Set also needs broader coverage of actual Class 9 subject-specific curriculum content.

## 8. Recommendation

**Select one:**

- [ ] Ready to proceed
- [x] Ready to proceed with minor changes
- [ ] Needs further work before proceeding

**Reason:**

The project has a defined use case, documented design decisions and an initial evaluation baseline. It is reasonable to proceed to the next development phase, provided that retrieval grounding, source citations and subject-specific evaluation receive attention.

## 9. Additional Feedback

The project should preserve the current evaluation results as its baseline rather than modifying scores to make the system appear better.

The 40% pairwise position-bias result should remain documented as an unresolved limitation.

During the next phase, prioritize testing the assistant against actual CBSE Class 9 curriculum documents. Include questions that require retrieving information from specific sections and verify that the answers and citations match the source documents.

The distinction between teacher-facing and student-facing answers should also be explored through separate test questions.