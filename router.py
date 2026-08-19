
from models import (
    analyze_with_fast_model,
    ask_model,
    FAST_MODEL,
    STRONG_MODEL
)

from cost_tracker import calculate_cost
from logger import log_request


# ==========================================
# Routing configuration
# ==========================================

CONFIDENCE_THRESHOLD = 0.80


# ==========================================
# Decide whether to escalate
# ==========================================
def should_escalate(result):

    confidence = result["confidence"]
    complexity = result["complexity"]

    # Very low confidence
    if confidence < CONFIDENCE_THRESHOLD:
        return True, "Low confidence"

    # High complexity
    if complexity == "high":
        return True, "High complexity"

    # Medium complexity with less than perfect confidence
    if complexity == "medium" and confidence < 0.95:
        return True, "Medium complexity with uncertain confidence"

    return False, "Fast model is sufficient"


# ==========================================
# Main router
# ==========================================

def route_request(user_prompt):

    # --------------------------------------
    # Step 1: Ask fast model
    # --------------------------------------

    fast_result = analyze_with_fast_model(
        user_prompt
    )


    # --------------------------------------
    # Step 2: Decide whether to escalate
    # --------------------------------------

    escalate, reason = should_escalate(
        fast_result
    )


    # ======================================
    # PATH 1: Fast model is sufficient
    # ======================================

    if not escalate:

        result = {

            "answer": fast_result["answer"],

            "model": FAST_MODEL,

            "confidence": fast_result["confidence"],

            "complexity": fast_result["complexity"],

            "input_tokens": fast_result["input_tokens"],

            "output_tokens": fast_result["output_tokens"],

            "total_tokens": fast_result["total_tokens"],

            "cost": calculate_cost(
                FAST_MODEL,
                fast_result["input_tokens"],
                fast_result["output_tokens"]
            ),

            "escalated": False,

            "reason": reason
        }


        # ----------------------------------
        # Save fast-model request to CSV
        # ----------------------------------

        log_request(
            user_prompt,
            result
        )


        return result


    # ======================================
    # PATH 2: Escalate to strong model
    # ======================================

    strong_result = ask_model(
        STRONG_MODEL,
        user_prompt
    )


    # --------------------------------------
    # Step 5: Calculate combined token usage
    # --------------------------------------

    input_tokens = (
        fast_result["input_tokens"]
        + strong_result["input_tokens"]
    )


    output_tokens = (
        fast_result["output_tokens"]
        + strong_result["output_tokens"]
    )


    total_tokens = (
        fast_result["total_tokens"]
        + strong_result["total_tokens"]
    )


    # --------------------------------------
    # Step 6: Calculate individual costs
    # --------------------------------------

    fast_cost = calculate_cost(
        FAST_MODEL,
        fast_result["input_tokens"],
        fast_result["output_tokens"]
    )


    strong_cost = calculate_cost(
        STRONG_MODEL,
        strong_result["input_tokens"],
        strong_result["output_tokens"]
    )


    # --------------------------------------
    # Step 7: Calculate total cost
    # --------------------------------------

    total_cost = (
        fast_cost
        + strong_cost
    )


    # ======================================
    # Step 8: Create final result
    # ======================================

    result = {

        "answer": strong_result["answer"],

        "model": STRONG_MODEL,

        "confidence": fast_result["confidence"],

        "complexity": fast_result["complexity"],

        "input_tokens": input_tokens,

        "output_tokens": output_tokens,

        "total_tokens": total_tokens,

        "cost": total_cost,

        "escalated": True,

        "reason": reason
    }


    # --------------------------------------
    # Save strong-model request to CSV
    # --------------------------------------

    log_request(
        user_prompt,
        result
    )


    # --------------------------------------
    # Return result
    # --------------------------------------

    return result


















