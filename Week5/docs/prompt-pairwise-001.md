# Week 5 — Pairwise Prompt Comparison

## 1. What Changed

This experiment compared two system prompts for the CBSE Class 9 Curriculum Assistant, intended for both teachers and students.

**Prompt V1 — Baseline**

V1 instructs the assistant to:
- Help teachers and students understand the CBSE Class 9 curriculum.
- Use simple, student-friendly language.
- Keep explanations relevant and appropriate for Class 9.
- Clearly acknowledge questions outside the curriculum or answers it does not know.
- Avoid inventing facts.

**Prompt V2 — Citation instruction added**

V2 retains all V1 instructions and adds one specific requirement:

When answering, cite the source document and section number when that information is available. Never invent a source or section number. If no source reference is available, clearly state that no source citation is available.

**Single change:** V2 adds a source-citation instruction. All other prompt instructions remain unchanged.

## 2. Aggregate Results

The comparison used 20 questions from `data/golden_set.jsonl`.

- Candidate model: `gpt-4o-mini`
- Judge model: `gpt-4o`
- Results file: `data/pairwise-001-results.json`
- Total questions compared: 20

| Result | Count |
|---|---:|
| V1 wins | 2 |
| V2 wins | 3 |
| Ties | 7 |
| Ambiguous | 8 |
| Position-bias rate | 40% |

The position-bias rate is 8 out of 20, or 40%.

The Lab Guide identifies a rate below 15% as healthy and recommends investigation when it exceeds 25%. Therefore, this experiment has a significant position-bias concern. The small difference between V1 and V2 wins is not sufficient to establish that V2 is better.

## 3. Findings

### Cases where V2 performed better

**g007 — Inclusive education**

V2 provides a more organized explanation by identifying diversity, participation, support and collaboration. However, some specific examples, such as resource teachers and specialist involvement, are not accompanied by CBSE source references.

**g012 — Formative assessment**

V2 explains how assessment results can help teachers adjust future lessons and provide differentiated instruction. These additions make the answer useful for teachers planning classroom activities.

**g016 — Supporting a student who struggles**

V2 includes parent or guardian involvement and clearly states that the CBSE Class 9 curriculum documents do not provide detailed procedures for individual learning outcomes. This is a useful example of acknowledging the limits of the available curriculum information.

### Cases where V1 performed better

**g004 — Competency-based education**

V1 explicitly explains skill mastery, personalized learning, real-life application and practical assessment. V2 covers several of these ideas but does not explain practical assessment as clearly.

**g005 — Experiential learning**

V1 provides a concrete science-class example and clearly identifies three stages: Experience, Reflection and Application. These make the explanation easier for a Class 9 learner to understand. The judge's reverse-order explanation was inconsistent about which answer contained this three-stage structure, so the manual comparison was important.

### Overall observations

- V2 can encourage more structured and context-aware answers.
- V1 sometimes provides clearer examples and explanations.
- Adding a citation instruction does not automatically produce a genuine source citation.
- Some V2 answers state that no specific CBSE citation is available rather than citing an actual source.
- The judge's position-bias rate is too high to make a confident prompt selection.

**Important experiment limitation:** The answer-generation script called the language model directly with each system prompt. It did not retrieve passages from the CBSE corpus. Therefore, this experiment compares prompt behaviour, not the quality of answers grounded in retrieved CBSE documents.

## 4. Decision

**Decision: Iterate before locking the prompt.**

V2 is a useful direction because it encourages source awareness and discourages invented citations. However, the results do not establish that it is consistently better than V1.

The next iteration should be tested through the actual CBSE retrieval pipeline. The assistant should cite the source document and section when retrieved evidence provides that information, and should not invent citations when evidence is unavailable.

The 40% position-bias result should also be investigated before making a final decision about the prompt.

For now, V2 is retained as the experimental candidate, but it is not declared the final production prompt.