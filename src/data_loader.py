
import csv
from pathlib import Path

# Locate the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the dataset
DATASET_PATH = BASE_DIR / "data" / "academic_support_chatbot_dataset.csv"


def load_dataset():
    """Load and clean the academic support chatbot dataset."""

    questions = []

    with open(DATASET_PATH, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            question = (row.get("Question") or row.get("Question ") or "").strip()
            answer = (row.get("Answer") or row.get("Answer ") or "").strip()
            reference = (row.get("References") or "").strip()

            if question and answer:
                questions.append({
                    "question": question,
                    "answer": answer,
                    "reference": reference
                })

    return questions
