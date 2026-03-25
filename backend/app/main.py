from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import auth, reports, categories, payments, pipeline, seo, admin

app = FastAPI(
    title="MarketPulse API",
    description="Market Research Report Platform API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL,
        "http://localhost:3000",
        "http://localhost:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(reports.router)
app.include_router(categories.router)
app.include_router(payments.router)
app.include_router(pipeline.router)
app.include_router(seo.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {
        "name": "MarketPulse API",
        "version": "1.0.0",
        "status": "operational",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
