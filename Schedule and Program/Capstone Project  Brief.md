# Capstone Project Brief — RAG Document Assistant

**Owner:** [intern name] · **Mentor:** Salma Amr Elmasry · **Duration:** 3-4 weeks · **Level:** beginner (Python-comfortable, new to AI)

---

## 1. Summary

Build a **document assistant**: an application where a user uploads a set of documents (PDFs), asks questions in natural language, and gets answers that are grounded in — and cite — the source material. If the documents don't contain the answer, the assistant says so rather than guessing.

This single project deliberately touches the entire practical GenAI stack: LLM APIs, prompting, embeddings, vector search, retrieval, structured output, citations, and evaluation. It's achievable for a beginner in three or four weeks.

## 2. Why this project

- **It teaches the whole stack in one artifact** instead of disconnected exercises.
- **Retrieval-augmented generation (RAG) is the dominant pattern** for grounding LLMs in private documents, so the skills transfer directly to real work.
- **It forces the right habits early** — citing sources, labeling unverified claims, and measuring quality rather than eyeballing it.

## 3. Learning objectives

By the end, the intern should be able to:
1. Explain how an LLM works at a high level and where it fails (hallucination, knowledge cutoff, no access to private data).
2. Call an LLM API from Python and design prompts that reliably produce the desired output, including structured output.
3. Explain and implement embeddings, chunking, vector storage, and top-k retrieval.
4. Assemble a full RAG pipeline and wrap it in a simple interface.
5. Evaluate the system's quality and improve it based on evidence, not vibes.

## 4. What to build (scope)

### MVP (required)
- Ingest a folder of PDFs: extract text, chunk it, embed the chunks, store them in a vector database.
- Accept a natural-language question, retrieve the most relevant chunks, and generate an answer grounded in them.
- **Cite sources** on every answer (which document / chunk the answer came from).
- Handle "not in the documents" honestly — return an explicit unverified / not-found response instead of fabricating.
- A simple UI (Streamlit) to upload documents, ask questions, and view answers with citations.
- A small evaluation set (~10–15 question/answer pairs) and measured results.

### Stretch (Optional)
- Hybrid retrieval (semantic + keyword) and/or a reranking step to improve which chunks reach the model.
- Conversation memory (follow-up questions that reference earlier turns).
- Chunk-size / top-k tuning driven by the eval set.

### Out of scope
- Training or fine-tuning a model.
- Production deployment, auth, multi-user infrastructure.
- Anything requiring real or sensitive internal data (use sanitized / public documents).

## 5. Architecture

```
            ┌─────────────┐     ┌────────────┐     ┌──────────────┐
 PDFs  ───▶ │  Ingestion   │ ──▶ │ Embeddings │ ──▶ │  Vector DB    │
            │ load + chunk │     │ (per chunk)│     │  (Chroma)     │
            └─────────────┘     └────────────┘     └──────┬───────┘
                                                          │ top-k retrieval
 Question ────────────────────────────────────────────────┤
                                                          ▼
                                              ┌────────────────────────┐
                                              │  Prompt = question +    │
                                              │  retrieved chunks       │
                                              └───────────┬────────────┘
                                                          ▼
                                              ┌────────────────────────┐
                                              │   LLM generates a       │
                                              │  grounded, cited answer │
                                              └────────────────────────┘
```

**Components**
1. **Ingestion** — load PDFs, extract text, split into chunks (~500 tokens, ~50 overlap to start).
2. **Embedding** — convert each chunk to a vector with an embedding model.
3. **Vector store** — Chroma (local, beginner-friendly); store vectors + the original text + metadata (filename, page).
4. **Retrieval** — embed the question, return the top-k most similar chunks.
5. **Generation** — build a prompt containing the question and retrieved chunks; instruct the model to answer *only* from that context and cite sources.
6. **Interface** — Streamlit app over the above.
7. **Evaluation** — a question/answer set measured for faithfulness and retrieval relevance.

## 6. Tech stack

- **Language:** Python 3.11+
- **LLM + embeddings:** whichever provider the inter prefers (Anthropic or OpenAI) — keep it consistent
- **Vector DB:** Chroma (FAISS is an acceptable alternative)
- **PDF extraction:** `pypdf` or `pdfplumber`
- **UI:** Streamlit
- **Evaluation:** RAGAS, or a simple hand-rolled check to start
- **Config:** API keys in environment variables, never in code

## 7. Milestones (mapped to the 3 weeks)

| Week | Milestone | Done when… |
|------|-----------|------------|
| 1 | Foundations + CLI chatbot | A multi-turn CLI chatbot runs, with a short prompt-engineering writeup |
| 2 | End-to-end RAG pipeline | A command-line tool answers questions over the documents with basic source attribution |
| 3 | Polished, evaluated app | A Streamlit app with citations, an honest not-found path, an eval set, measured results, and a README |

## 8. Suggested dataset

Use **20–50 PDFs on a single coherent topic** so retrieval has something meaningful to find. Good options: public policy documents, product manuals, a set of regulatory or standards documents, or open research papers on one theme. To make it resemble real team work, sanitized policy/manual-style PDFs are ideal — but nothing sensitive or confidential.

## 9. Acceptance criteria (how we know it's good)

- Answers are grounded in the documents and **cite the specific source**.
- When the answer isn't in the documents, the assistant **says so** instead of fabricating.
- The intern can **explain every component** of the pipeline and why it's there.
- There's a **documented evaluation** with results, and the final version is **measurably better** than the first working version on that eval set.
- A teammate can **clone the repo and run it** from the README alone.

## 10. Guardrails & good habits (build these in from the start)

- **Cite or label.** Every claim either cites a source chunk or is marked unverified.
- **Ground strictly.** The generation prompt should instruct the model to use only the retrieved context and to refuse politely when the context doesn't cover the question.
- **No secrets in code.** Keys and config live in environment variables.
- **Measure before tuning.** Don't change chunking or retrieval without an eval set to tell you whether it helped.

## 11. Common pitfalls

- **Chunks too big or too small.** Too big buries the answer in noise; too small loses context. Start ~500/50 and adjust based on the eval set, not guesswork.
- **The vocabulary gap.** A user's wording often differs from the document's wording, so the right chunk doesn't get retrieved. This is the most common failure — note it, and address it later with reranking or query rephrasing (stretch).
- **Confident wrong answers.** These look identical to good ones from the outside. They're the most valuable failures to study.
- **Reaching for a framework too early.** Build it by hand first; the framework will make sense afterward.
