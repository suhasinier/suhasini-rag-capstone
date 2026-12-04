# RAG Evaluation Metrics

This document describes four key metrics used to evaluate a Retrieval-Augmented Generation (RAG) system.

These metrics help identify whether a problem originates in the retrieval layer or the generation layer.

## 1. Faithfulness

**What it measures:** Whether the generated answer is supported by the retrieved context.

- High faithfulness: The answer is consistent with the retrieved documents.
- Low faithfulness: The answer contains claims that are not supported by the retrieved documents.

**Layer implicated:** Generation

**Possible fixes:**
- Strengthen the instruction to answer only from retrieved context.
- Instruct the model to say "I don't know" when the context does not contain the answer.
- Inspect unsupported claims in generated answers.

## 2. Answer Relevance

**What it measures:** Whether the generated answer directly addresses the user's question.

- High relevance: The answer responds to the actual question.
- Low relevance: The answer is unrelated, incomplete, or does not address the user's intent.

**Layer implicated:** Generation

**Possible fixes:**
- Improve the generation prompt.
- Ensure the answer addresses every part of the question.
- Review question interpretation and answer completeness.

## 3. Context Precision

**What it measures:** Whether the retrieved context contains relevant information, especially among the top-ranked results.

- High precision: Most retrieved chunks are relevant to the question.
- Low precision: Retrieved results contain many irrelevant or off-topic chunks.

**Layer implicated:** Retrieval

**Possible fixes:**
- Improve retrieval ranking.
- Tune the number of retrieved chunks (top-k).
- Improve chunking and metadata filtering.
- Evaluate reranking effectiveness.

## 4. Context Recall

**What it measures:** Whether the retrieved context contains the information needed to answer the question.

- High recall: The retrieved context contains the required information.
- Low recall: Important information needed to answer the question is missing from the retrieved results.

**Layer implicated:** Retrieval

**Possible fixes:**
- Review chunking and document coverage.
- Improve query expansion or rewriting.
- Tune retrieval parameters.
- Check whether all relevant documents are indexed.

---

## Quick Reference Table

| Metric | Evaluates | Primary layer | Low score indicates |
|---|---|---|---|
| Faithfulness | Answer supported by context | Generation | Unsupported claims |
| Answer relevance | Answer addresses the question | Generation | Irrelevant or incomplete answer |
| Context precision | Relevance of retrieved chunks | Retrieval | Too many irrelevant chunks |
| Context recall | Coverage of required information | Retrieval | Important information not retrieved |

## Important Distinction

- **Faithfulness:** Did the model stay within the evidence it retrieved?
- **Answer relevance:** Did the model answer the question?
- **Context precision:** Were the retrieved chunks relevant?
- **Context recall:** Did retrieval find all the information needed?

A RAG system should be evaluated across both retrieval and generation. A low score should be investigated at the corresponding layer rather than automatically treated as a model-quality problem.