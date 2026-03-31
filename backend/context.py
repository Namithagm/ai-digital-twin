# backend/context.py
# Context Aggregator — combines email, notes, tasks into enriched AI context

import json
import os
from groq import Groq
from dotenv import load_dotenv
from models.prompts import CONTEXT_SUMMARY_PROMPT

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"


def combine_inputs(email: str, notes: str, tasks: str) -> str:
    """Combine raw inputs into a single structured context string."""
    parts = []
    if email.strip():
        parts.append(f"[EMAIL]\n{email.strip()}")
    if notes.strip():
        parts.append(f"[NOTES]\n{notes.strip()}")
    if tasks.strip():
        parts.append(f"[TASKS]\n{tasks.strip()}")
    return "\n\n".join(parts) if parts else "No input provided."


def analyze_context(raw_context: str) -> dict:
    """
    Use Groq LLM to analyze and structure the raw context.
    Returns urgent/important/background items, key themes, emotional tone, complexity.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": CONTEXT_SUMMARY_PROMPT},
                {"role": "user", "content": f"Analyze this context:\n\n{raw_context}"}
            ],
            temperature=0.3,
            max_tokens=800,
        )
        raw = response.choices[0].message.content.strip()
        # Strip markdown fences if present
        raw = raw.replace("```json", "").replace("```", "").strip()
        return json.loads(raw)
    except Exception as e:
        return {
            "urgent_items": [],
            "important_items": [],
            "background_items": [],
            "key_themes": ["Unable to analyze"],
            "emotional_tone": "neutral",
            "complexity_score": 5,
            "error": str(e)
        }


def build_enriched_context(email: str, notes: str, tasks: str, memory_summary: str) -> tuple[str, dict]:
    """
    Full pipeline: combine → analyze → enrich with memory.
    Returns (enriched_context_string, context_analysis_dict)
    """
    raw_context = combine_inputs(email, notes, tasks)
    context_analysis = analyze_context(raw_context)

    enriched = f"""
{raw_context}

=== CONTEXT ANALYSIS ===
Urgent: {context_analysis.get('urgent_items', [])}
Important: {context_analysis.get('important_items', [])}
Themes: {context_analysis.get('key_themes', [])}
Emotional Tone: {context_analysis.get('emotional_tone', 'neutral')}
Complexity: {context_analysis.get('complexity_score', 5)}/10
=========================

{memory_summary}
"""
    return enriched, context_analysis
