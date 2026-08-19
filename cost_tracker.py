# ==========================================
# Cost Tracker
# ==========================================

# These are example prices.
# We will update them with the exact current
# Groq pricing when we finalize the dashboard.

MODEL_PRICES = {

    "openai/gpt-oss-20b": {
        "input": 0.075,
        "output": 0.30
    },

    "openai/gpt-oss-120b": {
        "input": 0.15,
        "output": 0.60
    }
}


def calculate_cost(
    model,
    input_tokens,
    output_tokens
):
    """
    Calculate the estimated cost of one API request.

    Prices are expressed as dollars per
    1 million tokens.
    """

    if model not in MODEL_PRICES:

        raise ValueError(
            f"Unknown model: {model}"
        )

    input_price = MODEL_PRICES[model]["input"]

    output_price = MODEL_PRICES[model]["output"]


    input_cost = (
        input_tokens / 1_000_000
    ) * input_price


    output_cost = (
        output_tokens / 1_000_000
    ) * output_price


    total_cost = (
        input_cost + output_cost
    )


    return total_cost