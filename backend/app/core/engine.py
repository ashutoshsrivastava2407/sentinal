from sqlalchemy.orm import Session
from ..models import User
from .graph import graph_engine

class RiskEngine:
    def evaluate_risk(self, user_id: str, db: Session):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return 0.0

        risk_score = 0.0
        reasons = []

        # 1. Graph Analysis
        cluster_data = graph_engine.detect_connected_components(user_id)
        if cluster_data.get("suspicious"):
            risk_score += 50
            reasons.append(f"Connected to {cluster_data['user_count']} users (Sybil Cluster)")

        # 2. Heuristics (Placeholder for more complex logic)
        # If user has no profile pic, or new account + high rate (not implemented yet)
        
        # Update User
        user.risk_score = min(100.0, risk_score)
        if user.risk_score > 80:
            user.status = "suspended"
        elif user.risk_score > 40:
            user.status = "warning"
        
        db.commit()
        return user.risk_score

risk_engine = RiskEngine()
