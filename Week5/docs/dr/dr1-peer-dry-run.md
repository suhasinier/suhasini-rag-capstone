# DR #1 Peer Dry-Run Record

**Project:** CBSE Class 9 Curriculum Assistant  
**Review:** Design Review #1 — Peer Dry-Run  
**Purpose:** Review project framing, implementation evidence, evaluation results and readiness for the design review.

## 1. Project Presentation

The project aims to develop a CBSE Class 9 Curriculum Assistant for teachers and students.

The assistant is intended to help users understand curriculum information using the selected CBSE curriculum documents. It should provide clear explanations, remain within the available document scope and avoid inventing information.

The stakeholder map identifies teachers as primary users and students as direct secondary users. It also identifies the academic coordinator, assessment coordinator and school IT/data-privacy coordinator as additional stakeholders.

The Week 5 work established an initial evaluation baseline using a 20-question Golden Set:

- Average accuracy: 3.35/4
- Average groundedness: 3.30/4
- Average format: 3.70/4
- Accuracy score distribution: 10 questions scored 4, 8 scored 3, 1 scored 2 and 1 scored 1.

The pairwise prompt experiment produced 2 V1 wins, 3 V2 wins, 7 ties and 8 ambiguous outcomes. The position-bias rate was 40%. Therefore, the experiment did not establish that either prompt was reliably better.

Critic-Creator experiments were conducted on selected questions. Both recorded runs converged in the first round.

## 2. `/ask` Demonstration

The planned demonstration is to submit a curriculum-related question through the existing `/ask` endpoint and show the returned answer.

The Week 4 API health check was previously successful, and the Week 4 API contract was verified during the Week 5 evaluation setup.

The live demonstration should show the submitted question, generated answer and available response fields. The demonstration should also explain how the assistant handles questions outside the CBSE Class 9 curriculum scope.

## 3. Reviewer Questions and Responses

### Question 1: How will you ensure that answers are supported by the CBSE documents?

**Response:**

The intended system will retrieve relevant information from the selected CBSE documents and use that information to generate answers. Source references should be provided when available.

The current Week 5 evaluation provides an initial answer-quality baseline, but it does not yet establish retrieval quality or citation correctness. These need to be tested against the actual CBSE corpus in the next development phase.

**Action to address the concern:**

Measure Retrieval Hit Rate@5 and source-citation correctness during the retrieval evaluation phase.

### Question 2: Your pairwise experiment has a 40% position-bias rate. How can you decide which prompt is better?

**Response:**

The current experiment does not justify selecting V2 as the better prompt. Although V2 won three comparisons and V1 won two, eight comparisons were ambiguous and the position-bias rate was high.

The decision is to retain the result as inconclusive and improve the experiment before locking a production prompt.

**Action to address the concern:**

Conduct a more reliable prompt comparison before choosing the final prompt.

### Question 3: How will you ensure that the assistant is useful to both teachers and students?

**Response:**

The stakeholder map identifies teachers as primary users and students as direct secondary users. Both groups should be able to ask questions directly.

Teachers may need curriculum interpretation and lesson-planning support, while students may need simpler explanations of curriculum topics. Separate teacher-oriented and student-oriented test questions should be included in future evaluation.

**Action to address the concern:**

Expand the Golden Set to include questions representing both teacher and student use cases, and evaluate their performance separately.

## 4. Reviewer Feedback

### Strengths

- The educational use case and user groups are clearly identified.
- The project has a documented stakeholder map and measurable proposed KPIs.
- The Week 5 evaluation includes a Golden Set, quantitative scores and manual inspection.
- Inconclusive results are recorded honestly instead of being presented as successful improvements.
- The Critic-Creator experiment provides an initial test of iterative answer improvement.

### Risks and Concerns

- Retrieval quality and source-citation correctness are not yet established.
- The Golden Set needs broader coverage of actual CBSE Class 9 subject content.
- The pairwise experiment is inconclusive because of high position bias.
- Teacher and student needs require separate evaluation.

### Recommendation

**Ready to proceed with minor changes.**

Continue development while prioritising retrieval grounding, source citations, subject-specific evaluation and separate teacher/student test cases.

## 5. Questions Requiring Further Investigation

1. What is the measured retrieval hit rate on the selected CBSE corpus?
2. How reliably can the assistant cite the exact source document and section?
3. Does the assistant provide appropriately different explanations for teachers and students?

These questions remain open for the next development phase.

## 6. Reflection

The review helped identify gaps that are not visible from aggregate evaluation scores alone. In particular, the current Week 5 experiments assess answer and prompt behaviour but do not establish retrieval performance against the actual CBSE corpus.

The pairwise comparison also demonstrates why an inconclusive result should not be presented as evidence that a new prompt is better.

The next development phase should focus on validating document retrieval, grounding and source citations, while expanding subject-specific and user-group-specific evaluation.

## 7. Follow-up Actions

- Establish retrieval evaluation against the selected CBSE corpus.
- Validate source references and citation correctness.
- Expand subject-specific Golden Set coverage.
- Include separate teacher and student evaluation questions.
- Revisit prompt selection after obtaining more reliable comparison results.