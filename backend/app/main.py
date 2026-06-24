"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.bfhl import router as bfhl_router

app = FastAPI(
    title="BFHL Hierarchy API",
    description="Chitkara Full Stack Engineering Challenge — Hierarchy Processing API",
    version="1.0.0",
)

# CORS — allow the Vite dev server and any deployed frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(bfhl_router)


@app.get("/")
async def health() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "ok", "service": "bfhl-hierarchy-api"}
