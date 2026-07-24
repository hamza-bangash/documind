<div align="center">

# 📚 DocuMind
### AI-Powered Retrieval-Augmented Generation (RAG) System for Technical Documentation

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)]()
[![Qdrant](https://img.shields.io/badge/Qdrant-Vector_DB-red)]()
[![License](https://img.shields.io/badge/License-MIT-yellow)]()

Build intelligent documentation assistants using Hybrid Retrieval, Reranking, and Large Language Models.

</div>

---

# Overview

DocuMind is an end-to-end Retrieval-Augmented Generation (RAG) system designed for technical documentation.

Instead of relying on traditional keyword search, DocuMind combines semantic retrieval, keyword retrieval, reranking, and Large Language Models to answer developer questions with grounded responses and source citations.

The project currently focuses on **Stripe API Documentation**, but the architecture is designed to support any technical documentation source.

---

# Features

- Hybrid Retrieval (Dense + BM25)
- Reciprocal Rank Fusion (RRF)
- Cross-Encoder Reranking
- Vector Search using Qdrant
- FastAPI REST API
- Multiple Chunking Strategies
- LLM-powered Question Answering
- Retrieval Evaluation (Recall@K, MRR, NDCG)
- RAGAS Evaluation
- LangFuse Observability
- Prometheus & Grafana Monitoring
- Redis Query Caching
- Docker Deployment

---

# System Architecture

```
Technical Documentation
          │
          ▼
 ┌──────────────────────┐
 │   Data Ingestion     │
 │  Parsing & Chunking  │
 └──────────────────────┘
          │
          ▼
 Sentence Embeddings
          │
          ▼
      Qdrant Vector DB
          │
          ▼
Hybrid Retrieval
(Dense + BM25)
          │
          ▼
RRF Fusion
          │
          ▼
Cross Encoder Reranker
          │
          ▼
Top Relevant Context
          │
          ▼
Large Language Model
          │
          ▼
Answer + Source Citations
```

---

# Technology Stack

| Category | Technologies |
|----------|--------------|
| Language | Python |
| API | FastAPI |
| Vector Database | Qdrant |
| Embeddings | Sentence Transformers |
| Sparse Retrieval | BM25 |
| Reranker | Cross Encoder |
| LLM | OpenAI / Anthropic |
| Cache | Redis |
| Database | PostgreSQL |
| Monitoring | LangFuse, Prometheus, Grafana |
| Deployment | Docker, Docker Compose |

---

# Project Structure

```
documind/
│
├── ingestion/
│   ├── scraper.py
│   ├── chunker.py
│   └── indexer.py
│
├── retrieval/
│   ├── dense.py
│   ├── sparse.py
│   ├── hybrid.py
│   └── reranker.py
│
├── generation/
│   ├── prompts.py
│   └── llm.py
│
├── evaluation/
│
├── api/
│
├── observability/
│
├── infrastructure/
│
├── tests/
│
└── README.md
```

---

# Retrieval Pipeline

```
User Query
      │
      ▼
Query Embedding
      │
      ├──────────────┐
      ▼              ▼
Dense Search     BM25 Search
      │              │
      └──────┬───────┘
             ▼
     Reciprocal Rank Fusion
             ▼
 Cross Encoder Reranker
             ▼
     Top Relevant Chunks
             ▼
      Prompt Assembly
             ▼
          LLM
             ▼
 Answer with Citations
```

---

# Evaluation

DocuMind evaluates both retrieval quality and generation quality.

### Retrieval Metrics

- Recall@K
- Mean Reciprocal Rank (MRR)
- NDCG@K

### Generation Metrics

- Faithfulness
- Answer Relevance
- Context Precision
- Context Recall

using the **RAGAS** evaluation framework.

---

# API Endpoints

| Method | Endpoint | Description |
|---------|----------|------------|
| POST | `/query` | Ask a question |
| POST | `/ingest` | Process documentation |
| GET | `/health` | Health check |
| GET | `/metrics` | System metrics |
| POST | `/feedback` | User feedback |

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/documind.git

cd documind
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create environment variables

```bash
cp .env.example .env
```

Run

```bash
python api/main.py
```

---

# Roadmap

- [x] Documentation Scraper
- [x] Chunking Pipeline
- [x] Dense Retrieval
- [x] Hybrid Retrieval
- [ ] Cross Encoder Optimization
- [ ] RAGAS Evaluation
- [ ] LangFuse Integration
- [ ] Docker Deployment
- [ ] CI/CD Pipeline
- [ ] AWS Deployment

---

# Future Improvements

- Multi-document support
- Incremental indexing
- Streaming responses
- Multi-agent retrieval
- Multi-modal documentation
- Conversation memory
- Automatic documentation updates
- Enterprise authentication

---

# Why DocuMind?

Unlike many basic RAG demos, DocuMind focuses on building a production-oriented retrieval system by combining:

- Hybrid Search
- Reranking
- Quantitative Evaluation
- Observability
- API-first Architecture
- Modular Components

This project demonstrates practical techniques used in modern enterprise Retrieval-Augmented Generation systems.

---

# License

MIT License

---

# Author

**Hamza Khan**

Computer Science Graduate | AI Engineer | Machine Learning | NLP | Retrieval-Augmented Generation (RAG)

GitHub: https://github.com/hamza-bangash

LinkedIn: https://linkedin.com/in/hamza-bangash