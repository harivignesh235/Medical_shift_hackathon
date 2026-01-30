from fastapi import FastAPI
from sqlalchemy import and_

from .ingestion.rss_fetcher import fetch_all_feeds
from .db.database import engine, SessionLocal
from .db.models import Base, RawEvent
from backend.intelligence.signal_detector import detect_volume_spikes
from backend.db.models import Signal
from backend.intelligence.insight_generator import generate_insight_from_signal
from backend.db.models import Insight
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Pharma Intelligence API",
    description="Always-on pharma market intelligence backend",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


@app.get("/", tags=["System"])
def root():
    return {
        "status": "running",
        "message": "Pharma Intelligence backend is alive"
    }


@app.get("/health", tags=["System"])
def health():
    return {"ok": True}


@app.get("/raw-events", tags=["Market Data"])
def raw_events():
    db = SessionLocal()
    try:
        events = fetch_all_feeds()
        new_added = 0

        for event in events:
            exists = db.query(RawEvent).filter(
                and_(
                    RawEvent.source == event["source"],
                    RawEvent.title == event["title"]
                )
            ).first()

            if not exists:
                db.add(RawEvent(
                    source=event["source"],
                    title=event["title"],
                    summary=event["summary"],
                    published=event["published"]
                ))
                new_added += 1

        db.commit()
        signals = detect_volume_spikes(db)

        for signal in signals:
            generate_insight_from_signal(signal, db)

        latest = (
            db.query(RawEvent)
            .order_by(RawEvent.fetched_at.desc())
            .limit(10)
            .all()
        )

        return {
            "new_events_added": new_added,
            "events": [
                {
                    "source": e.source,
                    "title": e.title,
                    "published": e.published
                }
                for e in latest
            ]
        }

    finally:
        db.close()
@app.get("/signals", tags=["Signals"])
def get_signals():
    db = SessionLocal()
    try:
        signals = (
            db.query(Signal)
            .order_by(Signal.created_at.desc())
            .limit(10)
            .all()
        )

        return [
            {
                "type": s.signal_type,
                "source": s.source,
                "value": s.value,
                "description": s.description,
                "created_at": s.created_at
            }
            for s in signals
        ]
    finally:
        db.close()
    
@app.get("/insights", tags=["Insights"])
def get_insights():
    db = SessionLocal()
    try:
        insights = (
            db.query(Insight)
            .order_by(Insight.created_at.desc())
            .limit(10)
            .all()
        )

        return [
            {
                "type": i.insight_type,
                "impact": i.impact,
                "source": i.source,
                "summary": i.summary,
                "why_it_matters": i.why_it_matters,
                "created_at": i.created_at
            }
            for i in insights
        ]
    finally:
        db.close()


