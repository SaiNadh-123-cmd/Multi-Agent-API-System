import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from dotenv import load_dotenv

load_dotenv()

from database.connection import engine, Base, get_db
from database.crud import get_tasks, get_notes, get_events
import agents.graph as agent_graph

# Initialize database tables
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup actions
    print("Starting multi-agent system API...")
    yield
    # Shutdown actions
    print("Shutting down API...")

app = FastAPI(title="Multi-Agent System API", lifespan=lifespan)

# --- Request Models ---
class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    response: str

# --- Endpoints ---
@app.post("/chat", response_model=ChatResponse)
def execute_agent_query(request: ChatRequest):
    """Submits a natural language query to the orchestrator agent."""
    try:
        response_text = agent_graph.run_agent(request.query)
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks")
def list_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """API endpoint to directly fetch tasks bypassing the agent."""
    return get_tasks(db, skip=skip, limit=limit)

@app.get("/notes")
def list_notes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """API endpoint to directly fetch notes bypassing the agent."""
    return get_notes(db, skip=skip, limit=limit)

@app.get("/events")
def list_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """API endpoint to directly fetch events bypassing the agent."""
    return get_events(db, skip=skip, limit=limit)

@app.get("/health")
def health_check():
    return {"status": "ok"}
