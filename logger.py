import csv
import os
from datetime import datetime


# ==========================================
# Log file location
# ==========================================

LOG_DIR = "logs"

LOG_FILE = os.path.join(
    LOG_DIR,
    "requests.csv"
)


# ==========================================
# Create logs folder
# ==========================================

os.makedirs(
    LOG_DIR,
    exist_ok=True
)


# ==========================================
# CSV columns
# ==========================================

FIELDNAMES = [
    "timestamp",
    "question",
    "model",
    "confidence",
    "complexity",
    "input_tokens",
    "output_tokens",
    "total_tokens",
    "cost",
    "escalated",
    "reason"
]


# ==========================================
# Log one request
# ==========================================

def log_request(
    question,
    result
):

    file_exists = os.path.exists(
        LOG_FILE
    )

    with open(
        LOG_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        # Write header only once
        if not file_exists:

            writer.writeheader()


        # Write request
        writer.writerow({

            "timestamp":
                datetime.now().isoformat(),

            "question":
                question,

            "model":
                result["model"],

            "confidence":
                result["confidence"],

            "complexity":
                result["complexity"],

            "input_tokens":
                result["input_tokens"],

            "output_tokens":
                result["output_tokens"],

            "total_tokens":
                result["total_tokens"],

            "cost":
                result["cost"],

            "escalated":
                result["escalated"],

            "reason":
                result["reason"]
        })