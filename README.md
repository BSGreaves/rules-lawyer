# rules-lawyer

Ask questions about board game rulebooks and get answers **grounded in the actual text**, with citations.

LLMs confidently hallucinate rules. Ask an ungrounded model about Twilight Imperium combat resolution or Arkham Horror timing windows and you'll often get a polished, wrong answer. Rules Lawyer fixes this by retrieving the relevant sections of the rulebook before generating an answer, then validating that every claim maps to a real passage — so the answer either cites the page or admits it doesn't know.

---

## Architecture

```
Upload PDF
    │
    ▼
hash / dedup ──► already indexed? skip
    │
    ▼
PyMuPDF extract text
    │
    ▼
section-aware chunker
    │
    ▼
OpenAI embeddings (text-embedding-3-small)
    │
    ▼
Chroma vector store
    
──────────────────────────────────────────

User question
    │
    ▼
hybrid retrieval: vector search + BM25
    │
    ▼
Cohere rerank → top-N chunks
    │
    ▼
litellm → Claude (claude-sonnet-4-6)
    │
    ▼
citation validator (invented-citation detection)
    │
    ▼
answer + clickable citations [§X.X, p.Y]
```

The pipeline is intentionally modular — each stage is a replaceable function. LLM provider, embedding model, and vector store are all swappable via config.

---

## Tech stack

| Component | Choice | Why |
|---|---|---|
| Backend | Python 3.11 + FastAPI | Standard for AI services, async-friendly |
| Vector DB | Chroma | File-based, zero setup, easy to swap |
| PDF parsing | PyMuPDF | Fast, reliable, preserves layout |
| LLM | litellm (default: Claude) | Provider-agnostic; swap Claude/GPT/Gemini via config |
| Embeddings | OpenAI `text-embedding-3-small` | Cheap, good, well-supported |
| Reranker | Cohere Rerank API | Free tier, no local overhead |
| Observability | Langfuse | Industry-standard LLM tracing |
| Python tooling | uv | Fast, modern dependency manager |

---

## Quickstart

> **Work in progress.** Instructions will be filled in as the pipeline lands.

```bash
# coming in Week 1
```

---

## Roadmap

| Week | Focus | Deliverable |
|---|---|---|
| 1 | Skeleton + naive RAG | End-to-end working (upload → answer) |
| 2 | Chunking + citations | Section-aware chunks, citation validation |
| 3 | Hybrid retrieval | Vector + BM25 + Cohere rerank |
| 4 | Eval harness | Golden question set with scoring |
| 5 | Langfuse observability | Traces for all queries + dashboard |
| 6 | Iteration | Fix issues revealed by evals |
| 7 | Ambiguity detection | Flag conflicting rules instead of confabulating |
| 8 | Frontend polish | shadcn/ui, streaming, error handling |
| 9 | Multi-provider | Swap Claude/GPT/Gemini via selector |
| 10 | Writeup | Final README + architecture docs |

---

## What this is not

- Multi-user / auth — single local user only
- Cloud deployment — runs locally for now
- General-purpose document Q&A — tuned for rulebook structure
- Pre-loaded rulebook database — you bring your own PDFs
