from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import Base, engine
from . import models  # registers SQLAlchemy models
from .api import auth, student, internship, resume, matching, ai, admin

Base.metadata.create_all(bind=engine)
app = FastAPI(title="InternPilot AI API", version="1.0.0", description="Internship search and matching assistant")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
for router in (auth.router, student.router, internship.router, resume.router, matching.router, ai.router, admin.router):
    app.include_router(router, prefix="/api")

@app.get("/")
def root(): return {"name": "InternPilot AI", "status": "running", "docs": "/docs"}

@app.get("/health")
def health(): return {"status": "ok"}
