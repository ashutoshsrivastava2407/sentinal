from sqlalchemy.orm import Session
from ..models import Activity
from datetime import datetime, timedelta

class BehaviorService:
    def check_velocity(self, user_id: str, db: Session) -> dict:
        """
        Check for high-frequency activity (spam/bot behavior).
        Returns risk signals.
        """
        now = datetime.utcnow()
        one_min_ago = now - timedelta(minutes=1)
        
        # Count activities in last minute
        count = db.query(Activity).filter(
            Activity.user_id == user_id,
            Activity.timestamp >= one_min_ago
        ).count()
        
        risk_score = 0.0
        reasons = []
        
        if count > 50:
            risk_score = 70.0
            reasons.append(f"Extreme velocity: {count} actions/min")
        elif count > 20: # Example threshold: > 20 actions/min is suspicious
            risk_score = 30.0
            reasons.append(f"High velocity: {count} actions/min")
            
        return {
            "risk_score": risk_score,
            "reasons": reasons,
            "velocity": count
        }

behavior_service = BehaviorService()
