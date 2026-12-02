
# ADR-0001: Capstone Framing — AI-Powered Education & Curriculum Assistant

- **Status:** Draft v1
- **Date:** 2026-08-20
- **Author:** Suhasini Ramachandran

## Context

CBSE has introduced changes to the Class IX curriculum, and teachers, students, parents, and other educators are finding it challenging to understand the revised curriculum and identify what has changed. Understanding these changes requires referring to multiple curriculum documents, which can make it difficult to quickly find accurate and relevant information.

This capstone aims to build an AI-powered education assistant that helps users understand the revised CBSE Class IX curriculum by providing clear, concise, and document-grounded answers based on the selected curriculum documents.

## Corpus

My capstone corpus consists of six official CBSE Class IX curriculum documents for the 2026–27 academic session:

1. Secondary Curriculum Part I — Introduction and Scheme of Studies
2. Class IX English syllabus
3. Class IX Mathematics syllabus
4. Class IX Science syllabus
5. Class IX Social Science syllabus
6. CBSE Circular Acad-33/2026 — Revised language scheme

**Source:** Official CBSE Academic website (https://cbseacademic.nic.in/).

These documents form the knowledge base for the assistant.

## Decision — Solution Framing Canvas

| Box | Our answer |
|-----|------------|
| **Inputs** | A user's natural-language question about the revised CBSE Class IX curriculum for the 2026–27 academic session. |
| **Outputs** | The system produces a concise, grounded answer based on the relevant curriculum documents, with source references where possible. |
| **Tools** | The system will use an OpenAI language model and, in later weeks, a retrieval component over the six selected CBSE Class IX curriculum documents. |
| **Memory** | Version 1 will not retain information between separate user sessions; each question will be treated independently. |
| **Autonomy level** | The system will initially operate as a Retrieval-Augmented Generation (RAG) Q&A assistant: it retrieves relevant information and generates an answer but does not independently take actions. |
| **Decision boundaries** | The system may answer questions supported by the retrieved documents. When sufficient evidence is unavailable or a question requires professional human judgment, it should clearly indicate uncertainty rather than invent an answer. |

## Consequences

- **Positive:** The assistant can provide faster access to information across multiple curriculum documents. Grounding answers in source documents can reduce unsupported answers. The project demonstrates practical RAG engineering in the education domain.
- **Negative / risks:** The quality of answers depends on the quality and currency of the selected documents. Incorrect retrieval can lead to incorrect answers. The system may still hallucinate when the available evidence is insufficient.
- **Things we'll re-visit:** Retrieval quality and answer evaluation strategies will be revisited in later weeks. Memory and more agentic behaviour may be considered later if the core Q&A system proves reliable.