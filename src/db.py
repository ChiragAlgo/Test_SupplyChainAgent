from sqlalchemy import create_engine, Column, String, Float, JSON, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime
from src.config import settings

Base = declarative_base()

class DecisionAuditLog(Base):
    """
    Enterprise audit trail for AI agent decisions.
    """
    __tablename__ = 'decision_audit_log'
    
    id = Column(String, primary_key=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    context_snapshot = Column(JSON)
    rationale = Column(String)
    actions = Column(JSON)
    confidence = Column(Float)

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
