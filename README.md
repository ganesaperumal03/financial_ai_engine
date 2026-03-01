# AI Financial Statement Intelligence Engine

> A RAG-based financial analysis platform that ingests annual report PDFs, extracts structured financial metrics, computes deterministic ratios, detects risk flags, and generates investment insight reports — all exposed through an async FastAPI backend.

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Module Reference](#module-reference)
- [API Documentation](#api-documentation)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Docker Setup](#docker-setup)
- [Design Philosophy](#design-philosophy)
- [Future Roadmap](#future-roadmap)
- [License](#license)

---

## Overview

This project is an AI-powered financial intelligence system designed to analyze company annual reports. Unlike simple document Q&A chatbots, it combines **semantic retrieval (RAG)** with **deterministic financial computations** and **rule-based risk detection** to produce reliable, explainable investment analysis.

The system is built to demonstrate production-grade AI engineering — separating what the LLM should handle (semantic extraction, report generation) from what must be computed deterministically (financial ratios, risk thresholds).

---

## Key Features

- **PDF Ingestion** — Extracts raw text from uploaded annual report PDFs using PyMuPDF.
- **Text Chunking** — Splits extracted text into fixed-size chunks (1000 characters) for embedding.
- **Vector Search (RAG)** — Embeds chunks using Google Generative AI embeddings and indexes them in a FAISS vector store for similarity-based retrieval.
- **LLM-Powered Metric Extraction** — Uses Google Gemini to extract structured financial metrics (revenue, net profit, total assets, total liabilities, operating cash flow) from retrieved context.
- **Deterministic Ratio Calculation** — Computes profit margin and debt ratio using pure Python, avoiding LLM hallucination on numerical outputs.
- **Rule-Based Risk Detection** — Flags risks such as low profitability (profit margin < 5%) and high leverage (debt ratio > 70%) through deterministic rules.
- **Investment Report Generation** — Generates a professional investment analysis report using Gemini, informed by the extracted metrics, ratios, and risk flags.
- **Async API** — Fully asynchronous FastAPI backend with Pydantic request/response schemas.
- **PostgreSQL Persistence** — Stores analysis results using async SQLAlchemy with support for create and retrieve operations.
- **Redis Caching** — Async Redis client for caching results as serialized JSON.
- **Docker-Ready** — Includes `docker-compose.yml` for containerized deployment.

---

## System Architecture

```
User Uploads Annual Report (PDF)
            |
            v
   PDF Text Extraction (PyMuPDF)
            |
            v
   Text Chunking (1000-char windows)
            |
            v
   Embedding Generation (Google Generative AI)
            |
            v
   Vector Indexing (FAISS)
            |
            v
   Semantic Retrieval (top-5 similar chunks)
            |
            v
   Financial Metric Extraction (Gemini LLM)
            |
            v
   Deterministic Ratio Calculation (Python)
            |
            v
   Rule-Based Risk Detection (Python)
            |
            v
   Investment Report Generation (Gemini LLM)
            |
            v
   Structured JSON Response via FastAPI
```

---

## Tech Stack

| Category              | Technology                              |
|-----------------------|-----------------------------------------|
| LLM                   | Google Gemini (`gemini-2.5-flash`)       |
| Embeddings            | Google Generative AI (`embedding-001`)  |
| Vector Store          | FAISS (via LangChain)                   |
| Web Framework         | FastAPI (async)                         |
| Data Validation       | Pydantic / Pydantic Settings            |
| ORM                   | SQLAlchemy (async with asyncpg)         |
| Database              | PostgreSQL                              |
| Caching               | Redis (async via `redis.asyncio`)       |
| PDF Parsing           | PyMuPDF (`fitz`)                        |
| Containerization      | Docker / Docker Compose                 |

---

## Project Structure

```
financial_ai_engine/
├── app/
│   ├── api/
│   │   ├── routes.py             # API endpoint definitions
│   │   └── schemas.py            # Pydantic request/response models
│   ├── cache/
│   │   └── redis_cache.py        # Async Redis caching client
│   ├── database/
│   │   ├── crud.py               # Create and retrieve operations
│   │   ├── db_session.py         # Async engine and session setup
│   │   └── models.py             # SQLAlchemy ORM models
│   ├── finance/
│   │   ├── metric_extractor.py   # LLM-based financial metric extraction
│   │   ├── ratio_calculator.py   # Deterministic ratio computation
│   │   ├── report_generator.py   # LLM-based investment report generation
│   │   └── risk_detector.py      # Rule-based risk flag detection
│   ├── ingestion/
│   │   ├── chunking.py           # Fixed-size text chunking
│   │   └── pdf_loader.py         # PDF-to-text extraction using PyMuPDF
│   ├── rag/
│   │   ├── rag_pipeline.py       # Semantic chunk retrieval
│   │   └── vector_store.py       # FAISS vector store construction
│   ├── utils/
│   │   └── llm_provider.py       # Gemini LLM wrapper (async-compatible)
│   ├── config.py                 # Application settings via Pydantic Settings
│   └── main.py                   # FastAPI application entry point
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## Module Reference

### `app/api`

- **`routes.py`** — Defines the `POST /analyze` endpoint. Accepts a PDF file upload, orchestrates the full analysis pipeline (ingestion → RAG → finance → report), and returns a structured JSON response.
- **`schemas.py`** — Pydantic models for `FinancialMetrics`, `FinancialRatios`, `RiskFlags`, and `FinancialAnalysisResponse`.

### `app/ingestion`

- **`pdf_loader.py`** — Opens PDF bytes using PyMuPDF and extracts text from all pages.
- **`chunking.py`** — Splits text into fixed-size chunks of 1000 characters.

### `app/rag`

- **`vector_store.py`** — Builds a FAISS vector store from text chunks using Google Generative AI embeddings (`embedding-001`).
- **`rag_pipeline.py`** — Retrieves the top-5 most relevant chunks from the vector store for a given query.

### `app/finance`

- **`metric_extractor.py`** — Prompts Gemini to extract structured financial metrics (revenue, net profit, total assets, total liabilities, operating cash flow) from retrieved context. Returns parsed JSON.
- **`ratio_calculator.py`** — Computes profit margin (`net_profit / revenue`) and debt ratio (`total_liabilities / total_assets`) deterministically.
- **`risk_detector.py`** — Flags `"Low profitability"` if profit margin < 5% and `"High leverage"` if debt ratio > 70%.
- **`report_generator.py`** — Generates a professional investment analysis report using Gemini, given the metrics, ratios, and detected risks.

### `app/database`

- **`db_session.py`** — Configures the async SQLAlchemy engine and session factory. Automatically converts `postgresql://` URLs to `postgresql+asyncpg://`.
- **`models.py`** — Defines the `FinancialReport` ORM model with columns: `id`, `company_name`, `report_text`, `investment_summary`, `profit_margin`, `debt_ratio`.
- **`crud.py`** — Provides `create_financial_report` and `get_financial_report` async operations.

### `app/cache`

- **`redis_cache.py`** — `RedisCache` class wrapping `redis.asyncio` for async `set` (JSON serialized) and `get` operations.

### `app/utils`

- **`llm_provider.py`** — Configures the Gemini SDK and exposes an async `call_llm()` function that runs the synchronous Gemini SDK in a thread pool via `asyncio.to_thread`.

### `app/config.py`

- Loads environment variables using Pydantic Settings: `GEMINI_API_KEY`, `GEMINI_MODEL` (default: `gemini-2.5-flash`), `DATABASE_URL`, `REDIS_URL`.

### `app/main.py`

- Creates the FastAPI application with a lifespan event that initializes database tables on startup. Includes the API router.

---

## API Documentation

### Analyze Financial Report

```
POST /analyze
Content-Type: multipart/form-data
```

**Request:** Upload a PDF file as form data (`file` field).

**Response:**

```json
{
  "metrics": {
    "revenue": 1000000000,
    "net_profit": 150000000,
    "total_assets": 5000000000,
    "total_liabilities": 2000000000,
    "operating_cash_flow": 300000000
  },
  "ratios": {
    "profit_margin": 0.15,
    "debt_ratio": 0.4
  },
  "risks": [],
  "investment_report": "The company demonstrates strong profitability with a 15% profit margin..."
}
```

**Interactive Docs:** Once the server is running, visit `http://localhost:8000/docs` for the auto-generated Swagger UI.

---

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Redis
- A Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/financial_ai_engine.git
cd financial_ai_engine
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
DATABASE_URL=postgresql://user:password@localhost:5432/financial_db
REDIS_URL=redis://localhost:6379
```

### 5. Start the Server

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive documentation is at `http://localhost:8000/docs`.

---

## Environment Variables

| Variable         | Required | Default              | Description                          |
|------------------|----------|----------------------|--------------------------------------|
| `GEMINI_API_KEY` | Yes      | —                    | Google Gemini API key                |
| `GEMINI_MODEL`   | No       | `gemini-2.5-flash`   | Gemini model identifier              |
| `DATABASE_URL`   | Yes      | —                    | PostgreSQL connection string         |
| `REDIS_URL`      | Yes      | —                    | Redis connection string              |

---

## Docker Setup

A `docker-compose.yml` is included for containerized deployment. Configure your environment variables and run:

```bash
docker-compose up --build
```

---

## Design Philosophy

This system is intentionally **not** a generic PDF chatbot. The architecture enforces a clear separation of concerns:

| Concern                    | Approach           | Rationale                                                     |
|----------------------------|--------------------|---------------------------------------------------------------|
| Text extraction            | PyMuPDF            | Reliable, fast PDF parsing without external service calls     |
| Semantic search            | RAG (FAISS + LLM)  | Context-aware retrieval for accurate metric extraction         |
| Financial metric extraction| LLM (Gemini)       | Semantic understanding of unstructured financial language      |
| Ratio calculation          | Deterministic Python| Eliminates LLM hallucination on numerical computation         |
| Risk detection             | Rule-based Python  | Transparent, auditable, and deterministic risk flagging        |
| Report generation          | LLM (Gemini)       | Natural language synthesis of structured analysis results      |

This hybrid approach ensures that the system is both **intelligent** (leveraging LLM capabilities where appropriate) and **reliable** (using deterministic logic where correctness is critical).

---

## Future Roadmap

- Multi-year financial trend comparison across reports
- FAISS index persistence to disk for reuse across sessions
- Portfolio-level comparison between multiple companies
- Prometheus metrics and health check endpoints
- Background task processing for large PDF uploads
- Financial dashboard API with visualization-ready data
- Authentication and rate limiting for production deployment

---

## License

This project is available for personal and educational use. See the [LICENSE](LICENSE) file for details.
