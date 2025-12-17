"""
Patent Landscape Agent

Handles IP protection analysis, freedom-to-operate, and patent expiry timelines.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import patent_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class PatentAgent:
    """
    Patent landscape agent using USPTO mock API.
    
    Responsibilities:
    - Patent search
    - Freedom-to-operate analysis
    - Patent expiry timelines
    - IP risk assessment
    """
    
    def __init__(self):
        self.name = "patent_landscape"
        self.description = "IP protection and freedom-to-operate analysis"
    
    async def execute(
        self,
        query: str,
        molecule: Optional[str] = None,
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute patent analysis.
        
        Args:
            query: User's query
            molecule: Drug molecule
            indication: Medical indication
            
        Returns:
            AgentOutput with patent intelligence
        """
        logger.info(f"📜 [PATENT] Analyzing IP landscape for {molecule or query}")
        
        try:
            # Determine compound from molecule or query
            compound = molecule or self._extract_compound(query)
            analysis_indication = indication or self._extract_indication(query)
            
            # Search for patents
            patents_data = patent_service.search_patents(compound, analysis_indication)
            
            # Get FTO status
            fto_data = patent_service.get_fto_status(compound)
            
            # Structure output
            output_data = {
                "compound": compound,
                "indication": analysis_indication,
                "total_patents_found": patents_data.get("total_patents_found", 0),
                "active_patents": patents_data.get("active_patents", 0),
                "patents": patents_data.get("patents", [])[:5],  # Top 5
                "fto_clear": fto_data.get("fto_clear", True),
                "fto_risk_score": fto_data.get("risk_score", "LOW"),
                "blocking_patents": fto_data.get("blocking_patents", []),
                "expiry_timeline": self._calculate_expiry_timeline(patents_data.get("patents", [])),
                "recommendations": fto_data.get("recommendations", [])
            }
            
            logger.info(f"✓ [PATENT] Analysis complete: FTO {'clear' if output_data['fto_clear'] else 'not clear'}")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [PATENT] Analysis failed: {str(e)}")
            return {
                "agent_name": self.name,
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    @staticmethod
    def _extract_compound(query: str) -> str:
        """Extract compound/molecule from query"""
        # Simple extraction - in production, use drug database
        keywords = ["drug", "molecule", "compound", "agent", "therapeutic"]
        parts = query.split()
        
        for i, part in enumerate(parts):
            if any(kw in part.lower() for kw in keywords) and i + 1 < len(parts):
                return parts[i + 1]
        
        return "Compound_A"
    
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
        
        return "multiple indications"
    
    @staticmethod
    def _calculate_expiry_timeline(patents: list) -> str:
        """Calculate patent expiry timeline"""
        if not patents:
            return "Unknown"
        
        expiry_dates = [p.get("expiry_date", "2030") for p in patents if p.get("expiry_date")]
        
        if expiry_dates:
            earliest = min(expiry_dates)
            latest = max(expiry_dates)
            return f"{earliest} - {latest}"
        
        return "2025-2035"
