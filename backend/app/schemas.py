from pydantic import BaseModel
from typing import Optional, Dict, List, Any
from datetime import datetime

class ActivityEvent(BaseModel):
    user_id: str
    username: Optional[str] = None # Optional, if creating new user
    event_type: str # login, post, message, follow
    
    # Fingerprinting
    ip_address: str
    device_id: str
    session_id: Optional[str] = None
    geo_location: Optional[str] = None
    
    timestamp: Optional[datetime] = None
    metadata: Optional[Dict[str, Any]] = {}

class RiskUpdate(BaseModel):
    user_id: str
    score: float
    reason: str
    details: Dict[str, Any]

class UserResponse(BaseModel):
    id: str
    username: str
    risk_score: float
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True
