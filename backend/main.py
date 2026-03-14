from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from database import engine, Base
import models
from routers import router as api_router
import os

app = FastAPI(title="Competitive Intelligence Agent")

# Allow connections from any frontend (local or network)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

# Serve frontend static files
frontend_dir = os.path.join(os.path.dirname(__file__), "..", "marketintel")
app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="static")

@app.on_event("startup")
async def startup():
    # Only for demonstration/dev: auto-create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
def read_root():
    return {"message": "Competitive Intelligence Agent is running. Monitor, Analyze, Pivot."}
