"""
Groq AI agent layer.

Takes a natural-language query from the user, asks Groq to classify the
intent and pull out any relevant entities (dates, times, reason, etc.),
and returns structured JSON the backend can act on.

Kept deliberately simple: one prompt, one call, no multi-step agent loop,
no tool-calling framework. Good enough for a college project; can be
made more sophisticated later if you need it.
"""

import json
import logging
from datetime import datetime, timedelta, timezone

from groq import AsyncGroq

from config import settings

logger = logging.getLogger(__name__)

client = AsyncGroq(api_key=settings.GROQ_API_KEY)

# Intents the agent is allowed to return. Anything else gets mapped to "unknown".
SUPPORTED_INTENTS = [
    "book_appointment",
    "cancel_appointment",
    "reschedule_appointment",
    "check_availability",
    "list_my_bookings",
    "unknown",
]

# Intents mentioned in the project's flow diagram that don't have a real
# data model behind them yet. Rather than letting the AI invent medical
# information, we recognize the intent but return an honest "not available"
# message instead of a real answer.
NOT_IMPLEMENTED_INTENTS = {
    "fetch_prescription": "Prescription lookup isn't implemented yet - there's no prescription data stored in this system.",
    "disease_lookup": "Disease lookup isn't implemented yet - this system doesn't have a medical knowledge base connected.",
    "medicine_lookup": "Medicine lookup isn't implemented yet - this system doesn't have a medicine database connected.",
    "emergency_check": "Emergency triage isn't implemented yet. If this is a real emergency, please contact emergency services directly.",
    "send_reminder": "Automatic reminders aren't implemented yet - bookings only send an email on creation and on accept/reject.",
}

def _build_system_prompt() -> str:
    now = datetime.now(timezone.utc)
    return f"""You are an intent-classification assistant for a clinic booking system.

The current real date and time is: {now.strftime('%A, %Y-%m-%d %H:%M')} (UTC).
Use this to resolve relative dates like "tomorrow", "next Monday", "in 2 hours" etc.
Never guess a year from your training data - always base it on the current date given above.

Given a user's message, respond with ONLY a JSON object (no other text, no markdown fences) with this exact shape:
{{
  "intent": "<one of: {', '.join(SUPPORTED_INTENTS + list(NOT_IMPLEMENTED_INTENTS.keys()))}>",
  "entities": {{
    "customer_name": "<string or null>",
    "customer_email": "<string or null>",
    "reason": "<string or null>",
    "start_time": "<ISO 8601 datetime string or null>",
    "end_time": "<ISO 8601 datetime string or null>",
    "booking_id": "<string or null>"
  }},
  "message": "<a short, friendly one-sentence reply to show the user>"
}}

Rules:
- Only use dates/times the user actually mentioned or clearly implied. Don't invent a date/time if none was given - leave it null.
- If the message doesn't clearly match a supported intent, use "unknown".
- Never include any medical advice, diagnosis, or treatment information in "message" - that's out of scope for this system.
"""


async def detect_intent(user_query: str) -> dict:
    """Calls Groq and returns a parsed dict: {intent, entities, message}."""
    try:
        response = await client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[
                {"role": "system", "content": _build_system_prompt()},
                {"role": "user", "content": user_query},
            ],
            temperature=0,
            response_format={"type": "json_object"},
        )
        raw = response.choices[0].message.content
        parsed = json.loads(raw)

        # Basic shape safety - don't trust the model blindly
        parsed.setdefault("entities", {})
        parsed.setdefault("message", "")
        if "intent" not in parsed:
            parsed["intent"] = "unknown"

        # If the user gave a start time but no end time, default to a
        # 30-minute appointment instead of forcing them to state both.
        entities = parsed["entities"]
        if entities.get("start_time") and not entities.get("end_time"):
            try:
                start = datetime.fromisoformat(entities["start_time"])
                entities["end_time"] = (start + timedelta(minutes=30)).isoformat()
            except ValueError:
                pass

        return parsed

    except json.JSONDecodeError:
        logger.error("Groq returned non-JSON output: %s", raw)
        return {"intent": "unknown", "entities": {}, "message": "Sorry, I couldn't understand that request."}
    except Exception as e:
        logger.error("Groq call failed: %s", e)
        return {"intent": "unknown", "entities": {}, "message": "The AI agent is temporarily unavailable."}
