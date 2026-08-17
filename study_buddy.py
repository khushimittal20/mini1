"""
Mini Project 1 -- AI Study Buddy (Day 2)

The point of this project: prove that Python can talk to a real AI model.
There is NO agent logic here -- no decisions, no tools, just:

    input -> prompt -> AI response

This is intentionally the simplest possible AI-powered script, so
students get a working result before anything gets more complex on
Day 3 (agents) and Day 4-5 (the major project).
"""

import os
from google import genai

MODEL = "gemini-3.6-flash"


def get_client() -> genai.Client:
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("Set GOOGLE_API_KEY before running this script.")
    return genai.Client(api_key=api_key)


def ask_study_buddy(topic: str, mode: str = "explain") -> str:
    """Asks Gemini to either explain a topic simply, or quiz the student on it.

    Args:
        topic: The topic the student wants help with, e.g. "photosynthesis".
        mode: "explain" for a simple explanation, "quiz" for 3 practice questions.
    """
    client = get_client()

    if mode == "quiz":
        prompt = (
            f"Write 3 short beginner-friendly practice questions about "
            f"'{topic}', with the answers listed separately below the questions."
        )
    else:
        prompt = (
            f"Explain '{topic}' in simple, beginner-friendly language, "
            f"in 3-4 short sentences. Avoid jargon."
        )

    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text


if __name__ == "__main__":
    topic = input("What topic do you want help with? ")
    mode = input("Type 'explain' or 'quiz': ").strip().lower()

    print("\nThinking...\n")
    result = ask_study_buddy(topic, mode)
    print(result)
