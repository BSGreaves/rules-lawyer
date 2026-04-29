# rules-lawyer — Claude Code guide

RAG pipeline that answers board game rulebook questions with citations. Upload a PDF → ask a question → get an answer grounded in the actual text.

## Key commands

```bash
# backend (run from backend/)
uv sync                          # install deps
uvicorn app.main:app --reload    # start dev server (http://localhost:8000)
pytest                           # run tests
ruff check .                     # lint
ruff format .                    # format
```

## Repo layout

```
backend/app/
  main.py          FastAPI app entry point
  config.py        pydantic-settings Settings (reads .env)
  routes/          HTTP endpoints: health, upload, query
  pipeline/        RAG stages — one file per stage
    ingest.py      PDF → pages (PyMuPDF)
    chunk.py       pages → section-aware chunks
    retrieve.py    hybrid search: vector + BM25 + Cohere rerank
    generate.py    litellm → Claude (default: claude-sonnet-4-6)
    cite.py        validate citations against retrieved chunks
  stores/
    vector_store.py  Chroma persistent-client wrapper

data/
  pdfs/    uploaded rulebooks (gitignored — bring your own)
  chroma/  vector store on disk (gitignored)

ignore/    local working notes, never committed
```

## Environment

Copy `backend/.env.example` to `backend/.env` and fill in keys:
- `ANTHROPIC_API_KEY` — required for generation
- `OPENAI_API_KEY` — required for embeddings (`text-embedding-3-small`)
- `COHERE_API_KEY` — required for rerank (free tier works)
- `LANGFUSE_*` — optional, enables tracing

## Architecture

Every pipeline stage is a plain function with typed signatures. Stubs raise `NotImplementedError` until implemented. Implement in order:

1. `ingest.py` → `chunk.py` → `vector_store.py` (store side)
2. `retrieve.py` → `generate.py` → `cite.py` (query side)
3. Wire into `routes/upload.py` and `routes/query.py`

## Conventions

- Provider-agnostic LLM calls via `litellm` — never import `anthropic` directly in pipeline code; use `litellm.completion` so the model is swappable via `settings.llm_model`.
- No tests for LLM code — test deterministic logic only (chunker, citation parser, hash).
- `data/` dirs are gitignored; add `.gitkeep` if creating new subdirs.
- `ignore/` is gitignored — put scratch work and working notes there.
