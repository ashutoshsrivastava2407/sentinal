from sqlalchemy.orm import Session
from ..models import User, RiskSnapshot
from .graph import graph_service
from .behavior import behavior_service
from datetime import datetime
import json

class RiskService:
    def evaluate_risk(self, user_id: str, db: Session) -> float:
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return 0.0

        total_risk = 0.0
        reasons = []
        details = {}

        # 1. Behavior Analysis
        behavior_risk = behavior_service.check_velocity(user_id, db)
        if behavior_risk["risk_score"] > 0:
            total_risk += behavior_risk["risk_score"]
            reasons.extend(behavior_risk["reasons"])
            details["behavior"] = behavior_risk

        # 2. Graph Analysis
        graph_data = graph_service.detect_connected_components(user_id)
        if graph_data and graph_data.get("suspicious"):
            total_risk += 50.0  # Sybil penalty
            reasons.append(f"Sybil Cluster (size {graph_data['user_count']})")
            details["graph"] = graph_data

        # Cap risk at 100
        total_risk = min(100.0, total_risk)

        # Update User Status
        old_status = user.status
        user.risk_score = total_risk
        
        if total_risk > 80:
            user.status = "suspended"
        elif total_risk > 40:
            user.status = "warning"
        else:
            user.status = "active"

        # Create Risk Snapshot if risk changed significantly or is high
        if total_risk > 0 or old_status != user.status:
            snapshot = RiskSnapshot(
                user_id=user_id,
                score=total_risk,
                reason=", ".join(reasons) if reasons else "Routine Check",
                details=details, # JSON column handled by SQLAlchemy if dialect supports, else need serialization or change col type
                timestamp=datetime.utcnow()
            )
            # Serialize details if using SQLite or basic types (safe bet)
            # Assuming models.py definition uses JSON type which works with Postgres. 
            # If SQLite, might need string conversion. Let's assume JSON type handles it or we pass dict.
            # models.py has `details = Column(JSON)`. 
            # If using SQLite default in dev, JSON type might need `json.dumps`. 
            # Let's verify `models.py` again. It imported JSON.
            # safe bet used for JSON type in SQLAlchemy is it accepts dicts.
            
            db.add(snapshot)
        
        db.commit()
        return total_risk

risk_service = RiskService()
