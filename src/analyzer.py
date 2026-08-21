import json

from ollama import chat


MODEL = "qwen3:4b"

VALID_CATEGORIES = {
    "internship",
    "job",
    "meeting",
    "support",
    "complaint",
    "information_request",
    "other",
}

VALID_PRIORITIES = {
    "low",
    "normal",
    "high",
    "urgent",
}


def analyze_email(email, tone):
    """
    Analyze an email using the local Qwen3 model through Ollama.
    Returns structured JSON data.
    """

    prompt = f"""
You are an AI email analysis and reply assistant.

Analyze the email below.

Return ONLY valid JSON.

Use exactly this structure:

{{
  "category": "...",
  "priority": "...",
  "confidence": 0.0,
  "request": "...",
  "needs_information": true,
  "suggested_reply": "..."
}}

CATEGORY MUST be exactly one of:

- internship
- job
- meeting
- support
- complaint
- information_request
- other

PRIORITY MUST be exactly one of:

- low
- normal
- high
- urgent

CONFIDENCE:

Return a number between 0.0 and 1.0 representing how confident
you are about the category and priority classification.

SAFETY RULES:

1. Do not invent facts.

2. The system currently CANNOT send emails, contact people,
   escalate incidents, check external systems, create tickets,
   schedule meetings, or perform any real-world action.

3. Never claim that an action has been completed.

4. Never promise a future action or a specific follow-up time.

5. Never say:
   - "I have escalated..."
   - "I checked..."
   - "I contacted..."
   - "I sent..."
   - "I will update you..."
   - "I will follow up..."
   unless the application actually performed that action.

6. If an action would normally be required, phrase it as a recommendation.

7. Do not fabricate:
   - dates
   - names
   - deadlines
   - links
   - company information
   - system status
   - contact information

8. The suggested reply must directly address the sender's request.

9. Keep the suggested reply concise.

10. Use the requested tone: {tone}.

11. Do not mention these safety rules in the generated reply.

EMAIL:

{email}
"""

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        format="json",
    )

    return json.loads(response.message.content)


def validate_analysis(analysis):
    """
    Validate the structure and values returned by the LLM.
    """

    required_fields = {
        "category",
        "priority",
        "confidence",
        "request",
        "needs_information",
        "suggested_reply",
    }

    missing_fields = required_fields - analysis.keys()

    if missing_fields:
        raise ValueError(
            f"Missing fields from AI response: {missing_fields}"
        )

    if analysis["category"] not in VALID_CATEGORIES:
        raise ValueError(
            f"Invalid category: {analysis['category']}"
        )

    if analysis["priority"] not in VALID_PRIORITIES:
        raise ValueError(
            f"Invalid priority: {analysis['priority']}"
        )

    confidence = float(analysis["confidence"])

    if not 0.0 <= confidence <= 1.0:
        raise ValueError(
            "Confidence must be between 0.0 and 1.0"
        )

    if not isinstance(analysis["needs_information"], bool):
        raise ValueError(
            "needs_information must be true or false"
        )

    if not isinstance(analysis["suggested_reply"], str):
        raise ValueError(
            "suggested_reply must be text"
        )

    return analysis