"""
Clinical Trials Agent

Handles active trial analysis, phase distribution, and clinical pathway assessment.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import clinical_trials_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class ClinicalTrialsAgent:
    """
    Clinical trials agent using ClinicalTrials.gov mock API.
    
    Responsibilities:
    - Active trial search
    - Phase distribution analysis
    - Sponsor analysis
    - Pipeline assessment
    """
    
    def __init__(self):
        self.name = "clinical_trials"
        self.description = "Clinical pipeline and trial landscape analysis"
    
    async def execute(
        self,
        query: str,
        indication: Optional[str] = None,
        country: str = "Global",
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute clinical trials analysis.
        
        Args:
            query: User's query
            indication: Medical indication
            country: Target country
            
        Returns:
            AgentOutput with clinical trial intelligence
        """
        logger.info(f"🧬 [CLINICAL] Analyzing trial landscape for {indication or query}")
        
        try:
            # Determine indication
            analysis_indication = indication or self._extract_indication(query)
            
            # Search trials
            trials_data = clinical_trials_service.search_trials(analysis_indication, "recruiting")
            
            # Get pipeline analysis
            pipeline_data = clinical_trials_service.get_pipeline_analysis(analysis_indication)
            
            # Structure output
            output_data = {
                "indication": analysis_indication,
                "total_trials": trials_data.get("total_trials", 0),
                "recruiting_trials": trials_data.get("recruiting_trials", 0),
                "phase_distribution": trials_data.get("phase_distribution", {}),
                "trials": trials_data.get("trials", [])[:10],  # Top 10
                "avg_enrollment": self._calculate_avg_enrollment(trials_data.get("trials", [])),
                "top_sponsors": pipeline_data.get("top_sponsors", []),
                "avg_development_time": pipeline_data.get("avg_development_time", "5-7 years"),
                "success_rates": pipeline_data.get("success_rates", {}),
                "pipeline_stage": self._assess_pipeline_stage(trials_data.get("phase_distribution", {}))
            }
            
            logger.info(f"✓ [CLINICAL] Analysis complete: {output_data['total_trials']} active trials found")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [CLINICAL] Analysis failed: {str(e)}")
            return {
                "agent_name": self.name,
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    @staticmethod
    def _extract_indication(query: str) -> str:
        """Extract medical indication from query"""
        keywords = [
            "diabetes", "oncology", "cancer", "cardiovascular",
            "respiratory", "infectious disease", "depression",
            "alzheimer's", "parkinson's"
        ]
        
        query_lower = query.lower()
        for keyword in keywords:
            if keyword in query_lower:
                return keyword
        
        return "cancer"
    
    @staticmethod
    def _calculate_avg_enrollment(trials: list) -> int:
        """Calculate average enrollment across trials"""
        if not trials:
            return 0
        
        enrollments = [t.get("enrollment", 0) for t in trials if t.get("enrollment")]
        
        return int(sum(enrollments) / len(enrollments)) if enrollments else 0
    
    @staticmethod
    def _assess_pipeline_stage(phase_distribution: dict) -> str:
        """Assess overall pipeline maturity"""
        if not phase_distribution:
            return "Early stage"
        
        phase_3_trials = phase_distribution.get("phase_3", 0)
        total = sum(phase_distribution.values())
        
        if total == 0:
            return "Early stage"
        
        phase_3_pct = (phase_3_trials / total) * 100
        
        if phase_3_pct > 50:
            return "Mature pipeline - multiple Phase 3 trials underway"
        elif phase_distribution.get("phase_3", 0) > 0:
            return "Advanced stage - Phase 3 trials initiated"
        elif phase_distribution.get("phase_2", 0) > 0:
            return "Mid-stage - Phase 2 validation ongoing"
        else:
            return "Early stage - Phase 1 exploration"
