
import re
from difflib import SequenceMatcher
from src.data_loader import load_dataset


def clean_text(text):
    """Convert text to lowercase and remove punctuation."""
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()


def retrieve_answer(user_question):
    """Find the most similar question in the dataset."""

    dataset = load_dataset()

    best_match = None
    highest_score = 0

    cleaned_question = clean_text(user_question)

    for item in dataset:
        dataset_question = clean_text(item["question"])

        score = SequenceMatcher(
            None,
            cleaned_question,
            dataset_question
        ).ratio()

        if score > highest_score:
            highest_score = score
            best_match = item

    if best_match is None or highest_score < 0.70:
        return None

    return {
        "question": best_match["question"],
        "answer": best_match["answer"],
        "reference": best_match["reference"],
        "similarity": round(highest_score, 2)
    }
