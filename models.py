import os
import json

from dotenv import load_dotenv
from groq import Groq


# ==========================================
# Load environment variables
# ==========================================

load_dotenv()


# ==========================================
# Get Groq API key
# ==========================================

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY was not found. "
        "Check your .env file."
    )


# ==========================================
# Create Groq client
# ==========================================

client = Groq(api_key=api_key)


# ==========================================
# Models
# ==========================================

FAST_MODEL = "openai/gpt-oss-20b"

STRONG_MODEL = "openai/gpt-oss-120b"


# ==========================================
# Basic model call
# ==========================================

def ask_model(model, prompt, json_mode=False):

    request_params = {
        "model": model,

        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],

        "temperature": 0,

        "max_tokens": 1000
    }

    # Enable JSON response when requested
    if json_mode:
        request_params["response_format"] = {
            "type": "json_object"
        }

    response = client.chat.completions.create(
        **request_params
    )

    answer = response.choices[0].message.content

    usage = response.usage

    return {
        "answer": answer,
        "input_tokens": usage.prompt_tokens,
        "output_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens
    }


# ==========================================
# Analyze request using fast model
# ==========================================

def analyze_with_fast_model(user_prompt):

    prompt = f"""
You are the first-stage AI model in a
cost-aware multi-model routing system.

Your job is to answer the user's question
and evaluate the difficulty of the request.

Return a JSON object with exactly these fields:

{{
    "answer": "your answer",
    "confidence": 0.0,
    "complexity": "low",
    "reason": "short explanation"
}}

Rules:

1. "answer" must contain the best possible
   answer to the user's question.

2. "confidence" must be a number between 0 and 1.

3. "complexity" must be exactly one of:

   "low"
   "medium"
   "high"

4. Use "low" for simple factual questions,
   basic classification, extraction, or short
   explanations.

5. Use "medium" for questions requiring
   multiple steps, reasoning, comparison,
   or moderate technical knowledge.

6. Use "high" for complex system design,
   architecture, advanced technical reasoning,
   long analysis, or multi-part questions.

7. "reason" should briefly explain why you
   selected the confidence and complexity.

8. Return ONLY valid JSON.

9. Do NOT use markdown code fences.

User question:

{user_prompt}
"""

    # ======================================
    # Ask fast model
    # ======================================

    model_response = ask_model(
        FAST_MODEL,
        prompt,
        json_mode=True
    )

    raw_response = model_response["answer"]

    # ======================================
    # Parse JSON
    # ======================================

    try:

        result = json.loads(raw_response)

    except json.JSONDecodeError:

        raise ValueError(
            "Fast model did not return valid JSON.\n"
            f"Model response:\n{raw_response}"
        )

    # ======================================
    # Validate required fields
    # ======================================

    required_fields = [
        "answer",
        "confidence",
        "complexity",
        "reason"
    ]

    for field in required_fields:

        if field not in result:

            raise ValueError(
                f"Fast model JSON is missing "
                f"required field: {field}"
            )

    # ======================================
    # Validate confidence
    # ======================================

    try:

        result["confidence"] = float(
            result["confidence"]
        )

    except (TypeError, ValueError):

        raise ValueError(
            "Fast model returned invalid confidence."
        )

    if not 0 <= result["confidence"] <= 1:

        raise ValueError(
            "Confidence must be between 0 and 1."
        )

    # ======================================
    # Validate complexity
    # ======================================

    if result["complexity"] not in [
        "low",
        "medium",
        "high"
    ]:

        raise ValueError(
            "Complexity must be low, medium, or high."
        )

    # ======================================
    # Add token information
    # ======================================

    result["input_tokens"] = (
        model_response["input_tokens"]
    )

    result["output_tokens"] = (
        model_response["output_tokens"]
    )

    result["total_tokens"] = (
        model_response["total_tokens"]
    )

    return result