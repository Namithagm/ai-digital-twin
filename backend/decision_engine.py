# backend/decision_engine.py
# Decision Engine — the AI reasoning core using Groq

import json
import os
from groq import Groq
from dotenv import load_dotenv
from models.prompts import DIGITAL_TWIN_SYSTEM_PROMPT, PROFILE_BUILDER_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"


def ai_reasoning(enriched_context: str, user_name: str = "") -> dict:
    """
    Core AI decision engine.
    Takes enriched context (inputs + memory) → returns structured decision.
    """
    name_hint = f"The user's name is {user_name}. " if user_name else ""

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": DIGITAL_TWIN_SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"{name_hint}Here is the full context to analyze and make decisions for:\n\n{enriched_context}"
                }
            ],
            temperature=0.4,
            max_tokens=2000,
        )
        raw = response.choices[0].message.content.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        return json.loads(raw)

    except json.JSONDecodeError as e:
        return _fallback_decision(f"JSON parse error: {e}")
    except Exception as e:
        return _fallback_decision(str(e))


def build_user_profile(raw_context: str) -> dict:
    """
    Analyze user input to extract behavioral profile traits.
    Called on first use or when updating profile.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": PROFILE_BUILDER_PROMPT},
                {"role": "user", "content": f"Analyze this user input for behavioral traits:\n\n{raw_context}"}
            ],
            temperature=0.2,
            max_tokens=400,
        )
        raw = response.choices[0].message.content.strip()
        raw = raw.replace("```json", "").replace("```", "").strip()
        return json.loads(raw)
    except Exception as e:
        return {
            "focus_area": "unknown",
            "communication_style": "neutral",
            "priority_style": "deadline-driven",
            "preferred_work_time": "unknown",
            "confidence": "LOW",
            "error": str(e)
        }


def _fallback_decision(error_msg: str) -> dict:
    return {
        "summary": "Unable to process decision due to an error.",
        "priority_level": "LOW",
        "top_priority": "Fix connection issue",
        "action_plan": [
            {
                "step": 1,
                "action": "Check your GROQ_API_KEY in .env file",
                "why": "API key is required for AI reasoning",
                "time_estimate": "2 minutes"
            }
        ],
        "insights": ["System encountered an error"],
        "patterns_detected": [],
        "risks": [f"Error: {error_msg}"],
        "twin_reasoning": "Could not complete reasoning due to technical issue.",
        "memory_update": {
            "new_preference": "",
            "new_pattern": "",
            "weak_area": ""
        }
    }
