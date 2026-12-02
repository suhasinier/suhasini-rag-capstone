# Stakeholder Map — CBSE Class 9 Curriculum Assistant

## 1. Primary User

**Meena — CBSE Class 9 Subject Teacher**

Meena teaches Class 9 and regularly refers to official CBSE curriculum documents while planning lessons, checking prescribed topics and learning outcomes, and preparing assessments. She needs to find specific information across multiple curriculum PDFs quickly. The assistant should provide concise, document-grounded answers with relevant source references.

## 2. Secondary Stakeholders

**Arjun — CBSE Class 9 Student (Direct Secondary User)**

Arjun directly asks questions about prescribed Class 9 topics and curriculum requirements. He needs clear explanations suitable for his learning level, supported by the available CBSE documents.

**Kavitha — Academic Coordinator (Decision Maker / Sponsor)**

Kavitha oversees academic planning and evaluates whether the assistant improves access to curriculum information for teachers and students. She is interested in its usefulness, reliability, and alignment with CBSE requirements.

**Ramesh — Assessment Coordinator (Augmented Role)**

Ramesh supports teachers with assessment planning and curriculum alignment. The assistant helps him locate relevant topics and learning outcomes, while he retains responsibility for reviewing assessment decisions.

**Priya — School IT / Data-Privacy Coordinator (Gatekeeper)**

Priya reviews access, document handling, and data privacy before wider school deployment. She is particularly concerned about responsible use when students access the assistant directly.

## 3. Before-AI Workflow

Teachers and students currently need to search CBSE websites, open curriculum PDFs, locate relevant subject sections, and read the surrounding content to understand specific requirements. When information is spread across multiple documents, they must repeat this process.

The earlier draft estimated approximately 5–10 minutes to locate information for one question, excluding additional reading and interpretation time. This is a working estimate, not a measured baseline, and needs validation with actual users.

## 4. Desired After-State

Teachers and students should be able to ask natural-language questions and receive useful answers based on the CBSE Class 9 documents available in the assistant's corpus.

Teachers can use it to check syllabus coverage, prescribed topics, and learning outcomes while planning lessons and assessments. Students can directly ask questions to clarify curriculum topics and understand relevant information.

Answers should include supporting document references wherever possible. If the corpus does not contain sufficient information, the assistant should communicate this clearly rather than inventing an answer. It supports users but does not replace teachers' academic judgement.

## 5. Top 3 Sponsor Metrics

The following are proposed evaluation targets, not achieved results.

1. **Retrieval Hit Rate@5 — Target: ≥85%.** Percentage of answerable questions for which at least one relevant document chunk appears among the top five retrieved chunks. Measures retrieval effectiveness.

2. **Answer Groundedness — Target: ≥90%.** Percentage of evaluated answers whose factual claims are supported by retrieved CBSE document passages. Measures faithfulness to the source material.

3. **Answer Correctness — Target: ≥85%.** Percentage of answerable golden-set questions receiving answers that meet the human-reviewed expected answers. Measures final answer quality.

All three metrics will be evaluated using a reviewed golden set containing questions and supporting evidence. The targets will be compared against the initial evaluation baseline.