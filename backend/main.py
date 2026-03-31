# backend/main.py
# FastAPI Backend — All API routes for the AI Digital Twin system

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from backend.context import build_enriched_context
from backend.decision_engine import ai_reasoning, build_user_profile
from backend.memory import (
    load_memory,
    update_memory,
    update_profile,
    get_memory_summary,
    clear_memory
)

app = FastAPI(
    title="AI Digital Twin API",
    description="Context-aware, memory-driven AI assistant that thinks like you.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────
# Request / Response Models
# ─────────────────────────────────────────

class TwinRequest(BaseModel):
    email: Optional[str] = ""
    notes: Optional[str] = ""
    tasks: Optional[str] = ""
    user_name: Optional[str] = ""


class ProfileRequest(BaseModel):
    name: Optional[str] = ""
    focus_area: Optional[str] = ""
    preferred_work_time: Optional[str] = ""
    communication_style: Optional[str] = ""


# ─────────────────────────────────────────
# Routes
# ─────────────────────────────────────────

@app.get("/")
def root():
    return {
        "status": "online",
        "service": "AI Digital Twin",
        "version": "1.0.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/analyze")
def analyze(req: TwinRequest):
    """
    Main endpoint: takes email/notes/tasks → returns AI decision plan.
    Full pipeline: context → memory → AI reasoning → memory update.
    """
    if not any([req.email, req.notes, req.tasks]):
        raise HTTPException(status_code=400, detail="At least one input (email, notes, or tasks) is required.")

    try:
        # Step 1: Load memory context
        memory_summary = get_memory_summary()

        # Step 2: Build enriched context
        enriched_context, context_analysis = build_enriched_context(
            req.email, req.notes, req.tasks, memory_summary
        )

        # Step 3: AI decision making
        decision = ai_reasoning(enriched_context, user_name=req.user_name)

        # Step 4: Auto-build profile on first use or update
        memory = load_memory()
        if not memory["profile"].get("focus_area"):
            raw_input = f"{req.email} {req.notes} {req.tasks}"
            profile_data = build_user_profile(raw_input)
            if req.user_name:
                profile_data["name"] = req.user_name
            update_profile(profile_data)

        # Step 5: Update memory with this session
        update_memory(decision, context_analysis)

        return {
            "success": True,
            "decision": decision,
            "context_analysis": context_analysis,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/memory")
def get_memory():
    """Return current memory state."""
    return load_memory()


@app.post("/memory/update-profile")
def manual_profile_update(req: ProfileRequest):
    """Manually update user profile."""
    profile = update_profile(req.dict(exclude_none=True))
    return {"success": True, "profile": profile}


@app.delete("/memory/clear")
def reset_memory():
    """Clear all memory and start fresh."""
    clear_memory()
    return {"success": True, "message": "Memory cleared. Starting fresh."}


@app.get("/memory/history")
def get_history():
    """Get session history."""
    memory = load_memory()
    return {
        "history": memory.get("history", []),
        "total_sessions": len(memory.get("history", []))
    }
