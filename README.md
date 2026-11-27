# TaxGPT: AI-Powered Tax Assistant for India

Full-stack app: **Next.js 14 + TypeScript + Tailwind** frontend, **FastAPI + MongoDB** backend, **OpenAI + ChromaDB (RAG)** for the AI assistant.

**👉 To run and deploy it, follow [`DEPLOYMENT.md`](./DEPLOYMENT.md)** (VS Code, MongoDB Atlas, Render, Vercel).

## What's included

| Area | Status |
|---|---|
| Auth: email OTP, Google sign-in, JWT access/refresh, password reset | ✅ |
| Landing page (hero, features, AI demo, testimonials, pricing, FAQ) | ✅ (sample marketing content) |
| Dashboard (tax status, recommendations, documents, progress, deadlines, notifications) | ✅ (recommendation/notification generators not built) |
| Tax calculator: old vs new regime, slabs, cess, 87A rebate + marginal relief, surcharge, HRA/80C/80D/NPS/home loan/education loan, equity capital gains | ✅ FY 2025-26 |
| AI chat: streaming (SSE), markdown, history, RAG citations | ✅ |
| Document upload: Form 16, payslips, AIS/TIS, bank statements, investment proofs, capital gains (pdfplumber + OCR) | ✅ |
| Knowledge base (RAG with ChromaDB, keyword fallback) | ✅ |
| Tax reports with PDF and Excel export | ✅ |
| Admin panel: users, analytics, documents, AI logs, feedback, tax rules (read-only), audit log | ✅ |
| Tax Saving Planner, Compliance Center, Profile, Settings pages | ⏳ placeholders |

## Quick start

```bash
# backend
cd backend && python -m venv venv && source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt && cp .env.example .env           # then edit .env
uvicorn app.main:app --reload --port 8000

# frontend (new terminal)
cd frontend && npm install && cp .env.example .env.local && npm run dev
```

## Project layout

```
taxgpt/
├── backend/            FastAPI app (api → services → repositories → MongoDB), tests, Dockerfile
│   ├── app/services/tax_engine/   versioned tax rules + calculator
│   ├── app/ai/                    OpenAI client, prompts, RAG (chunking, ingestion, retriever)
│   └── scripts/                   make_admin, seed_knowledge_base
├── frontend/           Next.js App Router (marketing / auth / dashboard / admin route groups)
├── render.yaml         Render Blueprint (backend)
├── .github/workflows/  CI
└── .vscode/            recommended extensions, debug configs
```

## Tests

```bash
cd backend && pip install pytest pytest-asyncio mongomock-motor && pytest -q
cd frontend && npx tsc --noEmit && npm run lint && npm run build
```

*Informational tool only; not professional tax advice.*
