# Trade Opportunities API

A FastAPI service that analyzes Indian market sectors and returns structured **markdown trade opportunity reports** — downloadable as `.md` files — powered by Groq LLM (LLaMA 3.3 70B) and live DuckDuckGo web search.

---

## Features

- `GET /analyze/{sector}` — returns a markdown report, downloaded as `{sector}_report.md`
- **JWT Authentication** — secure Bearer token login
- **Rate Limiting** — 5 requests/minute per IP
- **Session Tracking** — in-memory session management
- **Report Caching** — 1-hour TTL cache per sector
- **Live Web Search** — DuckDuckGo for current market data
- **AI Analysis** — Groq API (LLaMA 3.3 70B) for structured reports
- **Fallback Mock** — returns a mock report if no API key is configured

---

## Project Structure

```
trades_api/
├── main.py                     # FastAPI app entry point
├── config.py                   # Configuration & constants
├── requirements.txt
├── .env.example
├── models/
│   ├── __init__.py
│   ├── schemas.py              # Pydantic models
│   └── storage.py              # In-memory storage & caching
├── routers/
│   ├── __init__.py
│   ├── auth_router.py          # /auth/token endpoint
│   └── analysis_router.py     # /analyze/{sector} endpoint
└── services/
    ├── __init__.py
    ├── auth_service.py         # JWT auth logic
    ├── search_service.py       # DuckDuckGo web search
    └── analysis_service.py     # Groq LLM analysis
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Jkm3105/trades_api.git
cd trades_api
```

### 2. Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in your keys:

```env
GROQ_API_KEY=your_groq_api_key_here
SECRET_KEY=your-super-secret-key-change-in-production
```

> Get a free Groq API key at: https://console.groq.com

### 5. Run the server

```bash
uvicorn main:app --reload
```

API will be live at: `http://localhost:8000`  
Swagger docs at: `http://localhost:8000/docs`

---

## API Usage

### Step 1 — Get JWT Token

**Endpoint:** `POST /auth/token`

```bash
curl -X POST http://localhost:8000/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Demo credentials:**

| Username | Password |
|----------|----------|
| admin    | admin123 |
| guest    | guest123 |

---

### Step 2 — Analyze a Sector

**Endpoint:** `GET /analyze/{sector}`

```bash
curl -X GET http://localhost:8000/analyze/pharmaceuticals \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -o pharmaceuticals_report.md
```

This downloads a file named `pharmaceuticals_report.md` containing a full markdown trade analysis report.

**Sample report structure:** 
# Trade Opportunities Report: Pharmaceuticals Sector - India

## 1. Executive Summary
## 2. Current Market Overview
## 3. Top Trade Opportunities
## 4. Key Risks & Challenges
## 5. Recommended Actions
## 6. Data Sources


#Step 3 — Check Session Info

**Endpoint:** `GET /session/info`

```bash
curl -X GET http://localhost:8000/session/info \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

*Response:*
{
  "session_id": "uuid-here",
  "username": "admin",
  "requests_made": 3,
  "created_at": "2025-01-01T10:00:00"
}

# Supported Sectors

| Sector          | Sector         |
|-----------------|----------------|
| pharmaceuticals | technology     |
| agriculture     | automobile     |
| textiles        | chemicals      |
| steel           | energy         |
| finance         | infrastructure |
| fmcg            | it             |
| banking         | real estate    |

---

# Security

| Feature | Implementation |
|---------|---------------|
| Authentication | JWT Bearer tokens (60 min expiry) |
| Password Hashing | Bcrypt (12 rounds) |
| Rate Limiting | 5 requests/minute per IP (SlowAPI) |
| Input Validation | Pydantic + sector whitelist |
| CORS | Configured (restrict in production) |

---

# API Documentation

| Interface | URL |
|-----------|-----|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |



# Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `GROQ_API_KEY` | Yes | Groq API key for LLM analysis |
| `SECRET_KEY` | Yes | JWT signing secret key |



# Tech Stack

- FastAPI — web framework
- Groq API (LLaMA 3.3 70B) — AI analysis
- DuckDuckGo Search — live market data
- SlowAPI — rate limiting
- python-jose — JWT tokens
- passlib — password hashing
- httpx — async HTTP client
