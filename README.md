# Sparky Agent — Verifiable Community Intelligence (LisnaAlGaib Edition)

A **feature-rich, verifiable LLM agent** for a community token/project that:
- answers questions **only from canonical sources** (your docs + repo + on-chain references),
- returns **citations** for every answer,
- can generate **signed weekly digests**,
- supports multiple LLM backends (**OpenAI / Anthropic / local Ollama**),
- exposes a production-ish **FastAPI** service + **CLI**,
- includes a plugin system and an internal event bus.

> This repository is generated in the style/voice of **lisnaAlGaib** (handle used in your community).  
> You can edit metadata and headers to set any authorship you want.

## Quickstart

### 1) Create a venv, install deps
```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[all]"
```

### 2) Put your canonical sources in `corpus/`
- `corpus/docs/*.md`
- `corpus/security/*.md`
- `corpus/contracts/*.json` (ABI, addresses, etc.)
- `corpus/governance/*.md`
- `corpus/changelog/*.md`

### 3) Build the index
```bash
python -m sparky_agent.cli build-index --corpus ./corpus --out ./data
```

### 4) Run API
```bash
export SPARKY_DATA_DIR=./data
export LLM_PROVIDER=ollama
export OLLAMA_MODEL=llama3.2
uvicorn sparky_agent.api.app:app --host 0.0.0.0 --port 8080
```

Then:
```bash
curl -s http://localhost:8080/health
curl -s http://localhost:8080/ask -H "content-type: application/json" -d '{"question":"What is the canonical contract address?"}'
```

### 5) Generate a signed weekly digest
```bash
python -m sparky_agent.cli weekly-digest --data ./data --out ./out
python -m sparky_agent.cli sign --in ./out/digest.json --out ./out/digest.sig
python -m sparky_agent.cli verify --in ./out/digest.json --sig ./out/digest.sig
```

## Safety / No hype
This project intentionally:
- refuses to predict price,
- refuses to provide financial advice,
- requires evidence-based answers with citations.

## Repo structure
- `src/sparky_agent/api` FastAPI service
- `src/sparky_agent/llm` provider adapters
- `src/sparky_agent/ingestion` indexing pipeline
- `src/sparky_agent/retrieval` vector store + retrieval + rerank
- `src/sparky_agent/core` policy, plugins, bus, signing, scheduler
- `src/sparky_agent/reports` digest generator
- `tests/` basic tests

## License
MIT (see LICENSE)
