import json

from router import route_request
from models import ask_model, STRONG_MODEL
from cost_tracker import calculate_cost


# ==========================================
# Load test dataset
# ==========================================

with open(
    "data/test_set.json",
    "r",
    encoding="utf-8"
) as file:

    test_data = json.load(file)


# ==========================================
# Statistics
# ==========================================

router_total_cost = 0.0
router_total_tokens = 0

router_escalations = 0
router_fast_requests = 0

baseline_total_cost = 0.0
baseline_total_tokens = 0

router_correct = 0
baseline_correct = 0


# ==========================================
# Simple answer evaluator
# ==========================================

def evaluate_answer(
    answer,
    expected
):
    """
    Simple keyword-based quality check.

    This is not a full semantic evaluator.
    It gives us a basic automated quality metric.
    """

    answer = answer.lower()
    expected = expected.lower()

    # --------------------------------------
    # Exact / near-exact match
    # --------------------------------------

    if expected in answer:
        return True

    # --------------------------------------
    # Keyword matching
    # --------------------------------------

    expected_words = set(
        expected.replace(
            ",", ""
        ).replace(
            ".", ""
        ).split()
    )

    answer_words = set(
        answer.replace(
            ",", ""
        ).replace(
            ".", ""
        ).split()
    )

    if not expected_words:
        return False

    overlap = (
        len(expected_words & answer_words)
        / len(expected_words)
    )

    return overlap >= 0.60


# ==========================================
# Evaluation
# ==========================================

print("\n")
print("=" * 60)
print("COST-AWARE ROUTER QUALITY EVALUATION")
print("=" * 60)


for item in test_data:

    question_id = item["id"]
    question = item["question"]
    expected = item["expected_answer"]


    print("\n" + "-" * 60)

    print(
        f"Question {question_id}/{len(test_data)}"
    )

    print(question)


    # ======================================
    # Strategy A: Cost-aware router
    # ======================================

    router_result = route_request(
        question
    )


    router_total_cost += (
        router_result["cost"]
    )

    router_total_tokens += (
        router_result["total_tokens"]
    )


    if router_result["escalated"]:

        router_escalations += 1

    else:

        router_fast_requests += 1


    # Evaluate router answer

    router_is_correct = evaluate_answer(
        router_result["answer"],
        expected
    )


    if router_is_correct:

        router_correct += 1


    # ======================================
    # Strategy B: Always 70B
    # ======================================

    baseline_result = ask_model(
        STRONG_MODEL,
        question
    )


    baseline_cost = calculate_cost(
        STRONG_MODEL,
        baseline_result["input_tokens"],
        baseline_result["output_tokens"]
    )


    baseline_total_cost += (
        baseline_cost
    )

    baseline_total_tokens += (
        baseline_result["total_tokens"]
    )


    # Evaluate baseline answer

    baseline_is_correct = evaluate_answer(
        baseline_result["answer"],
        expected
    )


    if baseline_is_correct:

        baseline_correct += 1


    # ======================================
    # Show comparison
    # ======================================

    print(
        f"Router model: "
        f"{router_result['model']}"
    )

    print(
        f"Escalated: "
        f"{router_result['escalated']}"
    )

    print(
        f"Router quality: "
        f"{'PASS' if router_is_correct else 'FAIL'}"
    )

    print(
        f"70B quality: "
        f"{'PASS' if baseline_is_correct else 'FAIL'}"
    )

    print(
        f"Router cost: "
        f"${router_result['cost']:.8f}"
    )

    print(
        f"70B cost: "
        f"${baseline_cost:.8f}"
    )


# ==========================================
# Calculate metrics
# ==========================================

total_questions = len(test_data)


# ------------------------------------------
# Accuracy
# ------------------------------------------

router_accuracy = (
    router_correct
    / total_questions
) * 100


baseline_accuracy = (
    baseline_correct
    / total_questions
) * 100


# ------------------------------------------
# Escalation rate
# ------------------------------------------

escalation_rate = (
    router_escalations
    / total_questions
) * 100


# ------------------------------------------
# Cost savings
# ------------------------------------------

cost_savings = (
    baseline_total_cost
    - router_total_cost
)


if baseline_total_cost > 0:

    savings_percentage = (
        cost_savings
        / baseline_total_cost
    ) * 100

else:

    savings_percentage = 0


# ------------------------------------------
# Average costs
# ------------------------------------------

router_average_cost = (
    router_total_cost
    / total_questions
)


baseline_average_cost = (
    baseline_total_cost
    / total_questions
)


# ==========================================
# Final report
# ==========================================

print("\n")

print("=" * 60)
print("FINAL EVALUATION RESULTS")
print("=" * 60)


print(
    f"\nTotal questions: "
    f"{total_questions}"
)


print(
    f"Fast model requests: "
    f"{router_fast_requests}"
)


print(
    f"Strong model requests: "
    f"{router_escalations}"
)


print(
    f"Escalation rate: "
    f"{escalation_rate:.2f}%"
)


print("\n" + "-" * 60)

print(
    f"Router correct answers: "
    f"{router_correct}/{total_questions}"
)


print(
    f"70B correct answers: "
    f"{baseline_correct}/{total_questions}"
)


print(
    f"Router accuracy: "
    f"{router_accuracy:.2f}%"
)


print(
    f"70B accuracy: "
    f"{baseline_accuracy:.2f}%"
)


print("\n" + "-" * 60)

print(
    f"Router total tokens: "
    f"{router_total_tokens:,}"
)


print(
    f"70B baseline tokens: "
    f"{baseline_total_tokens:,}"
)


print("\n" + "-" * 60)

print(
    f"Router total cost: "
    f"${router_total_cost:.8f}"
)


print(
    f"70B baseline cost: "
    f"${baseline_total_cost:.8f}"
)


print(
    f"Router average cost: "
    f"${router_average_cost:.8f}"
)


print(
    f"70B average cost: "
    f"${baseline_average_cost:.8f}"
)


print("\n" + "-" * 60)

print(
    f"Estimated savings: "
    f"${cost_savings:.8f}"
)


print(
    f"Savings percentage: "
    f"{savings_percentage:.2f}%"
)


print("=" * 60)