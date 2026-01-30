import os
import requests

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-pro:generateContent"
)


def call_gemini(prompt: str) -> str:
    if not GEMINI_API_KEY:
        # Fallback if key is missing
        return ""

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    response = requests.post(
        f"{GEMINI_URL}?key={GEMINI_API_KEY}",
        json=payload,
        timeout=20
    )

    if response.status_code != 200:
        return ""

    try:
        return response.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return ""
