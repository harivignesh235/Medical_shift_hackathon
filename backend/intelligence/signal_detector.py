from datetime import datetime, timedelta
from sqlalchemy.orm import Session

from backend.db.models import RawEvent, Signal


VOLUME_SPIKE_THRESHOLD = 1


def detect_volume_spikes(db: Session):
    """
    Detects sources with unusually high number of articles
    in the last 24 hours.
    """
    now = datetime.utcnow()
    since = now - timedelta(hours=24)

    recent_events = (
        db.query(RawEvent)
        .filter(RawEvent.fetched_at >= since)
        .all()
    )

    counts = {}

    for event in recent_events:
        counts[event.source] = counts.get(event.source, 0) + 1

    signals_created = []

    for source, count in counts.items():
        if count >= VOLUME_SPIKE_THRESHOLD:
            description = (
                f"{count} articles detected from {source} "
                f"in the last 24 hours."
            )

            signal = Signal(
                signal_type="volume_spike",
                source=source,
                value=count,
                description=description
            )

            db.add(signal)
            signals_created.append(signal)

    db.commit()
    return signals_created
