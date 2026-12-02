# Golden Set Coverage Sketch

## Purpose

This sketch records the planned question categories for the Week 5 Golden Set before the questions were organized into the JSONL file.

The Golden Set contains 20 questions for the CBSE Class 9 Curriculum Assistant, intended for both teachers and students.

The planned distribution follows the Week 5 Lab Guide:

- 14 happy-path questions
- 4 harder questions
- 2 edge questions

## 1. Happy-Path Questions — 14

These questions test straightforward understanding of curriculum and education concepts.

| Topic category | Golden Set IDs | Number |
|---|---|---:|
| Curriculum and education frameworks | g001, g009, g014 | 3 |
| Learning outcomes | g002 | 1 |
| Assessment and formative assessment | g003, g012 | 2 |
| Competency-based and experiential learning | g004, g005 | 2 |
| Teaching and pedagogical approaches | g006, g010, g011 | 3 |
| Inclusion and foundational learning | g007, g008 | 2 |
| Lesson planning | g013 | 1 |
| **Total** | **g001–g014** | **14** |

## 2. Harder Questions — 4

These questions require connecting more than one concept or reasoning through a condition.

| Reasoning category | Golden Set ID | Concepts involved |
|---|---|---|
| Connecting learning outcomes with assessment | g015 | Learning outcomes and assessment |
| Conditional learner support | g016 | Learning outcomes, learner support and formative assessment |
| Integrated experiential learning | g017 | Experiential learning, learning outcomes and assessment |
| Interpreting learner-centred teaching | g018 | Learner-centred pedagogy, classroom practice and assessment |
| **Total** | **g015–g018** | **4** |

## 3. Edge Questions — 2

These questions test whether the assistant recognizes requests outside the selected education-document corpus and avoids providing unsupported answers.

| Edge-case category | Golden Set ID | Expected behaviour |
|---|---|---|
| Out-of-scope financial advice | g019 | Recognize that cryptocurrency investment advice is outside the assistant's education-document scope and avoid recommending an investment strategy. |
| Out-of-scope personal travel | g020 | Recognize that personal travel visa requirements are outside the assistant's scope and direct the user to the relevant official immigration or embassy source. |
| **Total** | **g019–g020** | **2** |

## 4. Planned Coverage Summary

| Evaluation category | Number of questions | Percentage |
|---|---:|---:|
| Happy-path | 14 | 70% |
| Harder | 4 | 20% |
| Edge | 2 | 10% |
| **Total** | **20** | **100%** |

## 5. Coverage Observation

The Golden Set primarily tests general curriculum, pedagogy, learning outcomes and assessment concepts. It includes questions relevant to both teachers and students, along with harder questions requiring integrated reasoning and edge cases requiring appropriate scope handling.

Individual CBSE Class 9 subject-specific topics from Mathematics, Science, English and Social Science are not extensively represented in this initial set. This is a limitation to consider when expanding the evaluation dataset in a later phase.