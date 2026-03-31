# backend/memory.py
# Memory System — stores and retrieves user history, preferences, and patterns

import json
import os
from datetime import datetime
from pathlib import Path

MEMORY_FILE = Path(__file__).parent.parent / "data" / "memory.json"


def load_memory() -> dict:
    """Load full memory from JSON file."""
    if not MEMORY_FILE.exists():
        return _default_memory()
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(memory: dict):
    """Save updated memory to JSON file."""
    MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)


def update_memory(decision: dict, context_summary: dict):
    """
    Smart memory update — adds new patterns, preferences, and history entries.
    Called after every AI decision.
    """
    memory = load_memory()

    # --- History entry ---
    history_entry = {
        "timestamp": datetime.now().isoformat(),
        "priority_level": decision.get("priority_level", "MEDIUM"),
        "top_priority": decision.get("top_priority", ""),
        "patterns_detected": decision.get("patterns_detected", []),
        "emotional_tone": context_summary.get("emotional_tone", "neutral"),
        "complexity_score": context_summary.get("complexity_score", 5),
    }
    memory["history"].append(history_entry)

    # Keep only last 50 history entries
    memory["history"] = memory["history"][-50:]

    # --- Memory update from AI suggestion ---
    mem_update = decision.get("memory_update", {})

    if mem_update.get("new_preference"):
        pref = mem_update["new_preference"]
        if pref and pref not in memory["preferences"].values():
            memory["preferences"][f"pref_{len(memory['preferences'])}"] = pref

    if mem_update.get("new_pattern"):
        pattern = mem_update["new_pattern"]
        if pattern and pattern not in memory["recurring_patterns"]:
            memory["recurring_patterns"].append(pattern)
            memory["recurring_patterns"] = memory["recurring_patterns"][-20:]

    if mem_update.get("weak_area"):
        weak = mem_update["weak_area"]
        if weak and weak not in memory["weak_areas"]:
            memory["weak_areas"].append(weak)
            memory["weak_areas"] = memory["weak_areas"][-10:]

    # --- Update profile patterns ---
    patterns = decision.get("patterns_detected", [])
    for p in patterns:
        if p and p not in memory["recurring_patterns"]:
            memory["recurring_patterns"].append(p)

    save_memory(memory)
    return memory


def update_profile(profile_data: dict):
    """Update user profile in memory."""
    memory = load_memory()
    for key, value in profile_data.items():
        if value and key != "confidence":
            memory["profile"][key] = value
    save_memory(memory)
    return memory["profile"]


def get_memory_summary() -> str:
    """Return a text summary of memory for AI context enrichment."""
    memory = load_memory()
    profile = memory.get("profile", {})
    prefs = memory.get("preferences", {})
    patterns = memory.get("recurring_patterns", [])
    weak_areas = memory.get("weak_areas", [])
    recent = memory.get("history", [])[-5:]

    summary = f"""
=== USER MEMORY CONTEXT ===
Profile: {json.dumps(profile)}
Preferences: {json.dumps(prefs)}
Recurring Patterns: {patterns}
Weak Areas: {weak_areas}
Recent Activity (last 5): {json.dumps(recent, indent=1)}
===========================
"""
    return summary


def clear_memory():
    """Reset memory to default."""
    save_memory(_default_memory())


def _default_memory() -> dict:
    return {
        "profile": {
            "name": "",
            "focus_area": "",
            "preferred_work_time": "",
            "communication_style": ""
        },
        "history": [],
        "preferences": {
            "priority_style": "deadline-driven",
            "response_depth": "detailed"
        },
        "weak_areas": [],
        "recurring_patterns": []
    }
