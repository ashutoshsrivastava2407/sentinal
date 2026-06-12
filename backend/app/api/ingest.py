from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import ActivityEvent
from ..services.ingestion import ingestion_service
from ..services.graph import graph_service
from ..services.risk import risk_service
from datetime import datetime, timedelta

router = APIRouter()

def process_event_background(event: ActivityEvent, db: Session):
    """
    Background worker to process the event pipeline.
    1. Ingest (DB Log)
    2. Graph Update (Network Analysis)
    3. Risk Evaluation (Scoring)
    """
    # 1. Ingest
    # Note: process_event commits the transaction for User/Activity
    ingestion_service.process_event(db, event)
    
    # 2. Graph Update
    # Real-time update of the in-memory graph
    graph_service.update_graph(user_id=event.user_id, ip=event.ip_address, device=event.device_id)

    # 3. Risk Evaluation
    # Re-calculate risk score based on new data
    risk_score = risk_service.evaluate_risk(event.user_id, db)
    
    # Log for debug
    print(f"[Sentinel] Processed Event for {event.user_id} | Risk Score: {risk_score}")

@router.post("/events", status_code=202)
def ingest_event(event: ActivityEvent, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """
    Ingest a real-time user activity event.
    Returns 202 Accepted immediately.
    Processing happens in background.
    """
    background_tasks.add_task(process_event_background, event, db)
    return {"status": "accepted", "event_id": f"{event.user_id}_{event.event_type}"}

# --- Data Retrieval Endpoints ---

from ..models import User, Activity
from sqlalchemy import desc

@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    total_users = db.query(User).count()
    high_risk_users = db.query(User).filter(User.risk_score > 40).count()
    active_now = db.query(Activity).filter(Activity.timestamp >= datetime.utcnow() - timedelta(minutes=5)).count()
    
    return {
        "total_users": total_users,
        "high_risk_users": high_risk_users,
        "active_now_5m": active_now
    }

@router.get("/activities/recent")
def get_recent_activities(limit: int = 50, db: Session = Depends(get_db)):
    activities = db.query(Activity).order_by(desc(Activity.timestamp)).limit(limit).all()
    return activities

@router.get("/users/risk")
def get_risky_users(limit: int = 20, db: Session = Depends(get_db)):
    users = db.query(User).filter(User.risk_score > 0).order_by(desc(User.risk_score)).limit(limit).all()
    return users
