"""
Feedback Loop Service

Captures user feedback and adjusts scoring weights heuristically.
Implements lightweight continuous improvement without ML training.
"""

import logging
import json
from typing import Any, Dict, Optional
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class FeedbackService:
    """
    Tracks user interactions and adjusts system behavior.
    
    Feedback types:
    - Query refined (user asked follow-up) → Indicates need for more detail
    - Report downloaded → Positive signal, analysis was valuable
    - Query abandoned → Negative signal, relevance issue
    - Explicit rating → Direct user feedback
    """
    
    def __init__(self, feedback_file: str = "feedback_log.json"):
        """Initialize feedback tracking"""
        self.feedback_file = Path(feedback_file)
        self.feedback_history = self._load_history()
        logger.info("✓ Feedback Loop Service initialized")
    
    def _load_history(self) -> list:
        """Load feedback history from file"""
        if self.feedback_file.exists():
            try:
                with open(self.feedback_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def _save_history(self):
        """Save feedback history to file"""
        try:
            with open(self.feedback_file, 'w') as f:
                json.dump(self.feedback_history, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save feedback: {e}")
    
    def record_feedback(
        self,
        query_id: str,
        feedback_type: str,
        details: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Record user feedback event.
        
        Args:
            query_id: Unique query identifier
            feedback_type: One of 'refined', 'downloaded', 'abandoned', 'rated', 'saved'
            details: Additional context (rating, follow-up query, etc.)
        """
        feedback_entry = {
            "query_id": query_id,
            "timestamp": datetime.now().isoformat(),
            "type": feedback_type,
            "details": details or {}
        }
        
        self.feedback_history.append(feedback_entry)
        self._save_history()
        
        logger.info(f"📝 Feedback recorded: {feedback_type} for query {query_id}")
        
        return {"status": "recorded", "entry": feedback_entry}
    
    def calculate_weight_adjustments(self) -> Dict[str, float]:
        """
        Analyze feedback history and suggest weight adjustments.
        
        Heuristic rules:
        - If users frequently refine market questions → Increase market weight
        - If downloads correlate with high patent scores → Increase patent weight
        - If high clinical scores lead to saves → Increase clinical weight
        """
        if len(self.feedback_history) < 10:
            # Not enough data yet
            return {
                "market": 1.0,
                "patent": 1.0,
                "clinical": 1.0,
                "supply_chain": 1.0
            }
        
        # Count feedback types
        downloads = sum(1 for f in self.feedback_history if f["type"] == "downloaded")
        refinements = sum(1 for f in self.feedback_history if f["type"] == "refined")
        saves = sum(1 for f in self.feedback_history if f["type"] == "saved")
        
        # Default adjustments
        adjustments = {
            "market": 1.0,
            "patent": 1.0,
            "clinical": 1.0,
            "supply_chain": 1.0
        }
        
        # If high download rate → Users find analysis valuable, boost current weights
        download_rate = downloads / len(self.feedback_history)
        if download_rate > 0.5:
            adjustments["market"] = 1.1
            adjustments["patent"] = 1.1
        
        # If high refinement rate → Users want more detail, boost clinical/research
        refinement_rate = refinements / len(self.feedback_history)
        if refinement_rate > 0.3:
            adjustments["clinical"] = 1.15
        
        # If high save rate → Analysis quality is good, boost patent
        save_rate = saves / len(self.feedback_history)
        if save_rate > 0.4:
            adjustments["patent"] = 1.1
        
        logger.info(f"✓ Weight adjustments calculated: {adjustments}")
        return adjustments
    
    def get_feedback_stats(self) -> Dict[str, Any]:
        """
        Get feedback statistics for monitoring.
        """
        if not self.feedback_history:
            return {"total_feedback": 0, "breakdown": {}}
        
        breakdown = {}
        for entry in self.feedback_history:
            feedback_type = entry["type"]
            breakdown[feedback_type] = breakdown.get(feedback_type, 0) + 1
        
        return {
            "total_feedback": len(self.feedback_history),
            "breakdown": breakdown,
            "recent_feedback": self.feedback_history[-10:]
        }
    
    def apply_adjustments_to_weights(self, base_weights: Dict[str, float]) -> Dict[str, float]:
        """
        Apply calculated adjustments to base weights.
        
        Ensures weights remain normalized.
        """
        adjustments = self.calculate_weight_adjustments()
        
        adjusted = {}
        for key, base in base_weights.items():
            adjustment = adjustments.get(key, 1.0)
            adjusted[key] = base * adjustment
        
        # Normalize to sum to 1.0
        total = sum(adjusted.values())
        normalized = {k: v / total for k, v in adjusted.items()}
        
        return normalized
