"""AI coach: uses Google Gemini (free tier) if GEMINI_API_KEY is set."""
import os


def get_ai_advice(breakdown, diet, travel_km, language="English"):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None  # app will show rule-based tips instead

    from google import genai
    client = genai.Client(api_key=key)
    prompt = (
        f"You are a friendly climate coach for people in India. Reply in {language}, in simple words.\n"
        f"Monthly carbon footprint (kg CO2e): {breakdown}\n"
        f"Diet: {diet}. Travel km by mode: {travel_km}.\n"
        "Give 4 specific, practical and affordable actions for an Indian household, "
        "each with an estimated monthly CO2 saving. Mention the biggest source first. "
        "Keep it under 150 words."
    )
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    resp = client.models.generate_content(model=model, contents=prompt)
    return resp.text
