from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .api import ingest

# Create Tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="SENTINAL Trust & Safety API", version="1.0.0")

# CORS for Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ingest.router, prefix="/api/v1", tags=["Ingestion"])

@app.get("/")
def root():
    return {"system": "SENTINAL", "status": "operational", "mode": "real-time"}
