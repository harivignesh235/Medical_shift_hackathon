from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base




class RawEvent(Base):
    __tablename__ = "raw_events"

    id = Column(Integer, primary_key=True)
    source = Column(String, index=True)
    title = Column(String, index=True)
    summary = Column(Text)
    published = Column(String)
    fetched_at = Column(DateTime, default=datetime.utcnow)



class Signal(Base):
    __tablename__ = "signals"

    id = Column(Integer, primary_key=True)
    signal_type = Column(String, index=True)
    source = Column(String, index=True)
    value = Column(Integer)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class Insight(Base):
    __tablename__ = "insights"

    id = Column(Integer, primary_key=True)
    insight_type = Column(String, index=True)
    impact = Column(String)
    source = Column(String)
    summary = Column(Text)
    why_it_matters = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


    
