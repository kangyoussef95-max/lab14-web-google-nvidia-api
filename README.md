# Lab 14 - Web API, GenAI, and RAG Python Apps

This repository now contains several standalone Python applications:

1. REST API client example (`country-webapi.py`)
2. Direct Google Gemini examples (simple + long-context needle-in-a-haystack)
3. Direct NVIDIA examples (simple + long-context needle-in-a-haystack)
4. RAG examples with local embeddings + ChromaDB (Google and NVIDIA generation)

All scripts share one Python environment and one `requirements.txt` file.

## Project Layout

- `country-webapi.py` - Country information lookup using https://restcountries.com
- `google-genai.py` - Simple Gemini generation demo
- `nvidia-ai.py` - Simple NVIDIA Integrate API generation demo (OpenAI-compatible client)
- `ask_norag_google.py` - Long-context prompt test with Google (no retrieval)
- `ask_norag_nvidia.py` - Long-context prompt test with NVIDIA (no retrieval)
- `ask_rag_google.py` - RAG pipeline with local embeddings + ChromaDB, generation with Google
- `ask_rag_nvidia.py` - RAG pipeline with local embeddings + ChromaDB, generation with NVIDIA
- `docs/` - Source texts used by the demos
- `chroma_db/` - Persistent local vector database for RAG runs
- `requirements.txt` - Shared dependencies
- `.env.example` - Environment variable template

## Prerequisites

- Python 3.10+
- `pip`
- Internet access (API calls and initial model downloads)
- API keys for GenAI scripts:
   - `GOOGLE_API_KEY` from Google AI Studio
   - `NVIDIA_API_KEY` from NVIDIA Build

## Setup

### 1. Create and activate a virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Then set your real keys in `.env`.

## Run Each Application

### REST Countries API

```bash
python country-webapi.py
```

### Simple Google Gemini

```bash
python google-genai.py
```

### Simple NVIDIA Integrate API

```bash
python nvidia-ai.py
```

### No-RAG Long-Context Prompts

```bash
python ask_norag_google.py
python ask_norag_nvidia.py
```

### RAG Pipelines (Local Embeddings + ChromaDB)

```bash
python ask_rag_google.py
python ask_rag_nvidia.py
```

## Notes on RAG Scripts

- RAG scripts use local sentence-transformer embeddings (`all-MiniLM-L6-v2`).
- The first run may download the embedding model.
- ChromaDB is persistent in `./chroma_db`, so indexing can be reused across runs.

## Troubleshooting

### Missing imports or package errors

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Missing API key errors

- Verify `.env` exists in project root.
- Ensure variable names are exactly:
   - `GOOGLE_API_KEY`
   - `NVIDIA_API_KEY`

### API/network errors

- Verify network connectivity.
- Retry after a short delay if rate-limited.
- Confirm your API keys are valid and model access is enabled.

## Security Notes

- Keep `.env` private and never commit real API keys.
- Commit only `.env.example` as a template.


# Free books from Project Gutenberg
- https://www.gutenberg.org/
# Crime and Punishment by Fyodor Dostoevsky
- https://www.gutenberg.org/ebooks/2554
# Huckleberry Finn by Mark Twain
- https://www.gutenberg.org/ebooks/76