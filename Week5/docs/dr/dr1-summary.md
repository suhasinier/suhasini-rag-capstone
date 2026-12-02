# DR#1 – Capstone Design Review Summary

## 1. What I'm Building

I am building an AI-powered CBSE Class 9 Curriculum Assistant for the 2026–27 academic year. It will help users find and understand information from official CBSE curriculum documents. Users can ask questions in natural language and receive concise, evidence-based answers with relevant source references. The system will focus on curriculum requirements, subject-specific information, assessment patterns and learning outcomes. It will not provide unsupported answers when the available documents do not contain sufficient evidence.

## 2. For Whom

The primary stakeholders are CBSE Class 9 teachers who need to locate curriculum information quickly while planning lessons and answering student queries. Students are the secondary stakeholders, using the assistant to understand syllabus requirements and subject-related information. The project sponsor is interested in answer correctness, groundedness, retrieval performance and controlling the cost of generating responses.

## 3. Architecture Today

The current foundation is a FastAPI application with three endpoints: `/ask` for individual questions, `/ask_batched` for batch questions and `/health` for checking service availability. The API uses a six-field Answer schema containing content, cost, retries, confidence, sources and schema version. The current implementation establishes the API contract; retrieval-grounded answer generation is part of the planned architecture. The project uses a selected CBSE curriculum corpus as its knowledge source. Evaluation is supported through a 20-question Golden Set and separate evaluation experiments.

## 4. KPI Targets

The three sponsor KPIs are:

- **Retrieval Hit Rate@5:** Target of at least 85% by Week 12. This has not yet been measured in the current M1 baseline.
- **Answer Groundedness:** Current score is 3.30/4 (82.5%), with a Week 12 target of at least 90% (3.60/4).
- **Answer Correctness:** Current score is 3.35/4 (83.75%), with a Week 12 target of at least 85% (3.40/4).

These current scores come from the Week 5 LLM-as-judge evaluation. They are baseline measurements, not final performance results. The format score was 3.70/4.

## 5. Trade-offs Already Made

I selected `gpt-4o-mini` as the default model because it offers a lower-cost option while providing suitable answer quality for the project. The more capable `gpt-4o` remains a possible fallback for difficult questions. I also adopted API schema version v1, allowing additive changes while requiring a new version for breaking changes. In prompt comparison, V1 won two cases, V2 won three, seven were ties and eight were ambiguous. Therefore, there was no clear winner. The Critic-Creator experiment produced 4/4/4 scores for g019 and g015 in Round 1, but this does not establish consistent improvement.

## 6. What I'm Uncertain About

I still need to determine which retrieval and ranking approach will work best for questions requiring information from multiple sections or documents. I also need to improve confidence calibration and ensure that cited sources genuinely support each answer. The current evaluation results show that some questions need further attention, particularly questions involving information outside the available curriculum scope. I will need additional testing with retrieval-grounded answers to establish whether the planned architecture improves correctness and groundedness while keeping costs within the agreed budget.