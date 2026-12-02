# AI-Powered Education & Curriculum Assistant

A capstone project for building an AI-powered assistant that helps teachers, students, parents, and educators understand the revised CBSE Class IX curriculum for the 2026–27 academic session.


## Corpus

The capstone corpus consists of six official CBSE Class IX curriculum documents for the 2026–27 academic session:

1. Secondary Curriculum Part I — Introduction and Scheme of Studies
2. Class IX English syllabus
3. Class IX Mathematics syllabus
4. Class IX Science syllabus
5. Class IX Social Science syllabus
6. CBSE Circular Acad-33/2026 — Revised language scheme

Source: Official CBSE Academic website (https://cbseacademic.nic.in/).

## Purpose

The assistant will use Retrieval-Augmented Generation (RAG) to provide
grounded answers based on the selected education documents rather than
relying only on the language model's general knowledge.

## Structure

- `src/` — application and Python code
- `docs/adr/` — Architecture Decision Records
- `docs/runs/` — saved LLM outputs and experiment evidence


## Week 1

- [x] Set up repository
- [x] Add `.gitignore`
- [x] Define capstone corpus
- [x] Build `hello_llm.py`
- [x] Save three LLM runs
- [x] Write ADR-0001: Capstone Framing