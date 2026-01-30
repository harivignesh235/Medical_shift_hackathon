from backend.db.models import Insight
DEMO_MODE = True
from backend.utils.gemini_client import call_gemini




def generate_insight_from_signal(signal, db):
    """
    Converts a signal into a business-level insight.
    """

    if signal.signal_type == "volume_spike" or DEMO_MODE:

        impact = "HIGH" if signal.value >= 7 else "MEDIUM"

        summary = f"Unusual surge in pharma-related communications from {signal.source}."

        base_why = (
            f"{signal.value} articles were published in a short time window. "
            "Such spikes often indicate strategic announcements, regulatory updates, "
            "or competitive moves that require monitoring."
        )

        prompt = f"""
    Rewrite the following explanation for a pharma strategy executive.
    Keep it factual. Do NOT speculate. Do NOT add new facts.

    Text:
    {base_why}
    """

        gemini_text = call_gemini(prompt)

        why = gemini_text.strip() if gemini_text else base_why


        insight = Insight(
            insight_type="market_activity_spike",
            impact=impact,
            source=signal.source,
            summary=summary,
            why_it_matters=why
        )

        db.add(insight)
        db.commit()

        return insight

    return None
