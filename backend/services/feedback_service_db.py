"""
SQLAlchemy-based Feedback Service
Replaces JSON file storage with SQLite persistence
"""

from typing import Dict, List
from datetime import datetime
from sqlalchemy.orm import Session
from uuid import uuid4

from database import FeedbackLog as DBFeedback


class FeedbackService:
    """SQLite-backed feedback tracking"""
    
    def __init__(self):
        self.weight_adjustments = {
            "market": 1.0,
            "patent": 1.0,
            "clinical": 1.0,
            "supply_chain": 1.0
        }
    
    def record_feedback(
        self,
        db: Session,
        query_id: str,
        feedback_type: str,
        user_id: str = None,
        details: Dict = None
    ) -> Dict:
        """Record user feedback"""
        feedback = DBFeedback(
            feedback_id=str(uuid4()),
            query_id=query_id,
            user_id=user_id,
            feedback_type=feedback_type,
            details=details or {},
            timestamp=datetime.utcnow()
        )
        
        db.add(feedback)
        db.commit()
        
        # Recalculate weight adjustments
        self._update_weights(db)
        
        return {
            "feedback_id": feedback.feedback_id,
            "status": "recorded",
            "weight_adjustments": self.weight_adjustments
        }
    
    def get_feedback_stats(self, db: Session) -> Dict:
        """Get feedback statistics"""
        all_feedback = db.query(DBFeedback).all()
        
        by_type = {}
        for feedback in all_feedback:
            by_type[feedback.feedback_type] = by_type.get(feedback.feedback_type, 0) + 1
        
        return {
            "total_feedback": len(all_feedback),
            "by_type": by_type,
            "weight_adjustments": self.weight_adjustments
        }
    
    def _update_weights(self, db: Session):
        """Update weight adjustments based on feedback patterns"""
        all_feedback = db.query(DBFeedback).all()
        
        if not all_feedback:
            return
        
        # Count feedback types
        type_counts = {}
        for feedback in all_feedback:
            type_counts[feedback.feedback_type] = type_counts.get(feedback.feedback_type, 0) + 1
        
        total = len(all_feedback)
        
        # Heuristic rules
        downloaded_ratio = type_counts.get("downloaded", 0) / total if total > 0 else 0
        refined_ratio = type_counts.get("refined", 0) / total if total > 0 else 0
        saved_ratio = type_counts.get("saved", 0) / total if total > 0 else 0
        
        # High download rate → Users value market/patent data
        if downloaded_ratio > 0.3:
            self.weight_adjustments["market"] = 1.1
            self.weight_adjustments["patent"] = 1.05
        
        # High refinement rate → Clinical data needs more emphasis
        if refined_ratio > 0.2:
            self.weight_adjustments["clinical"] = 1.15
        
        # High save rate → Patent data is valuable
        if saved_ratio > 0.25:
            self.weight_adjustments["patent"] = 1.1
        
        # Normalize weights to sum to 1.0
        total_weight = sum(self.weight_adjustments.values())
        for key in self.weight_adjustments:
            self.weight_adjustments[key] /= total_weight
