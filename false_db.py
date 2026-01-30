from backend.db import SessionLocal
from backend.models import Insight
from datetime import datetime

db = SessionLocal()

insight = Insight(
    insight_type="Market Signal",
    impact="High",
    source="FDA News",
    summary="FDA approves a new oncology drug.",
    why_it_matters="This could shift market share in cancer therapeutics.",
    created_at=datetime.utcnow()
)

db.add(insight)
db.commit()
db.close()
