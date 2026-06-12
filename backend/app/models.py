from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, nullable=True) # Optional verification
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Risk Profile
    risk_score = Column(Float, default=0.0) # 0.0 to 100.0
    status = Column(String, default="active") # active, warning, suspended, banned
    
    # Relations
    activities = relationship("Activity", back_populates="user")
    reviews = relationship("ReviewDecision", back_populates="user")
    risk_history = relationship("RiskSnapshot", back_populates="user")

class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    
    # Event Details
    event_type = Column(String) # login, post, message, follow
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    # Fingerprinting & Metadata
    ip_address = Column(String)
    device_id = Column(String)
    session_id = Column(String, nullable=True)
    geo_location = Column(String, nullable=True) # "US", "CN", etc.
    
    metadata_json = Column(JSON, nullable=True) # Flexible JSON for event-specific data (e.g. message content len)

    user = relationship("User", back_populates="activities")

class RiskSnapshot(Base):
    """
    Immutable record of a user's risk score at a specific point in time.
    Used for trend analysis and explainability.
    """
    __tablename__ = "risk_snapshots"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    
    score = Column(Float)
    reason = Column(String) # Summary reason e.g. "Spike in posting rate"
    details = Column(JSON) # Detailed breakdown e.g. {"graph_risk": 40, "behavior_risk": 20}
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="risk_history")

class ReviewDecision(Base):
    """
    Audit log of human-in-the-loop actions.
    """
    __tablename__ = "review_decisions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"))
    
    analyst_id = Column(String) # ID of the human reviewer
    action = Column(String) # BAN, WARN, SAFE, SUSPEND
    notes = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="reviews")
