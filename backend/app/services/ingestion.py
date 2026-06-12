from sqlalchemy.orm import Session
from ..models import User, Activity
from ..schemas import ActivityEvent
from datetime import datetime

class IngestionService:
    def process_event(self, db: Session, event: ActivityEvent):
        """
        Core ingestion logic:
        1. Ensure User exists (or create)
        2. Log Activity
        3. Trigger downstream processors (Graph, Risk) - returned for async handling
        """
        
        # 1. User Management
        user = db.query(User).filter(User.id == event.user_id).first()
        if not user:
            # Create new user
            user = User(
                id=event.user_id,
                username=event.username or f"user_{event.user_id}",
                created_at=datetime.utcnow(),
                status="active"
            )
            db.add(user)
            db.flush() # Flush to get ID if needed, but here ID is manual strings
        
        # 2. Activity Logging
        new_activity = Activity(
            user_id=event.user_id,
            event_type=event.event_type,
            ip_address=event.ip_address,
            device_id=event.device_id,
            session_id=event.session_id,
            geo_location=event.geo_location,
            timestamp=event.timestamp or datetime.utcnow(),
            metadata_json=event.metadata
        )
        db.add(new_activity)
        db.commit()
        db.refresh(user)
        
        return user

ingestion_service = IngestionService()
