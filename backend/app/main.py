"""
TaxGPT FastAPI application entrypoint.
Run locally with: uvicorn app.main:app --reload --port 8000
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.core.config import settings
from loguru import logger

from app.core.database import close_mongo_connection, connect_to_mongo, ensure_indexes, get_database
from app.core.limiter import limiter


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongo()
    await ensure_indexes()
    try:
        # Imported here to keep module import order simple; never let KB setup block the API from starting.
        from app.repositories.knowledge_base_repository import KnowledgeBaseRepository
        from app.services.knowledge_base_service import KnowledgeBaseService

        await KnowledgeBaseService(KnowledgeBaseRepository(get_database())).ensure_ready()
    except Exception as exc:  # noqa: BLE001
        logger.error(f"Knowledge base startup check failed (API will still start): {exc}")
    yield
    await close_mongo_connection()


is_production = settings.APP_ENV == "production"

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-Powered Tax Assistant for India",
    version="1.0.0",
    lifespan=lifespan,
    # Interactive API docs are handy in development but shouldn't be public in production.
    docs_url=None if is_production else "/api/docs",
    redoc_url=None if is_production else "/api/redoc",
    openapi_url=None if is_production else "/openapi.json",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# FRONTEND_URL may hold several comma-separated origins (production domain + previews).
allowed_origins = [o.strip().rstrip("/") for o in settings.FRONTEND_URL.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    if is_production:
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains"
    return response


@app.get("/api/health", tags=["Health"])
async def health_check():
    return {"status": "ok", "app": settings.APP_NAME, "env": settings.APP_ENV}


from app.api.v1.admin.routes import router as admin_router  # noqa: E402
from app.api.v1.auth.routes import router as auth_router  # noqa: E402
from app.api.v1.chat.routes import router as chat_router  # noqa: E402
from app.api.v1.dashboard.routes import router as dashboard_router  # noqa: E402
from app.api.v1.documents.routes import router as documents_router  # noqa: E402
from app.api.v1.feedback.routes import router as feedback_router  # noqa: E402
from app.api.v1.knowledge.routes import router as knowledge_router  # noqa: E402
from app.api.v1.reports.routes import router as reports_router  # noqa: E402
from app.api.v1.tax_calculations.routes import router as tax_calc_router  # noqa: E402

prefix = settings.API_V1_PREFIX
app.include_router(auth_router, prefix=f"{prefix}/auth", tags=["Auth"])
app.include_router(dashboard_router, prefix=f"{prefix}/dashboard", tags=["Dashboard"])
app.include_router(tax_calc_router, prefix=f"{prefix}/tax-calculations", tags=["Tax Calculator"])
app.include_router(chat_router, prefix=f"{prefix}/chat", tags=["Chat"])
app.include_router(documents_router, prefix=f"{prefix}/documents", tags=["Documents"])
app.include_router(knowledge_router, prefix=f"{prefix}/knowledge", tags=["Knowledge Base"])
app.include_router(reports_router, prefix=f"{prefix}/reports", tags=["Reports"])
app.include_router(admin_router, prefix=f"{prefix}/admin", tags=["Admin"])
app.include_router(feedback_router, prefix=f"{prefix}/feedback", tags=["Feedback"])
