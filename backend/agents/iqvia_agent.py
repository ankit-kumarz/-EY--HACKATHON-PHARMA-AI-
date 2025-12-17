"""
IQVIA Insights Agent

Handles market intelligence, competitor analysis, and therapy dynamics.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import iqvia_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class IQVIAAgent:
    """
    Market intelligence agent using IQVIA mock API.
    
    Responsibilities:
    - Market size and CAGR
    - Competitor landscape
    - Therapy dynamics
    - Market segmentation
    """
    
    def __init__(self):
        self.name = "iqvia_insights"
        self.description = "Market intelligence and competitive analysis"
    
    async def execute(
        self,
        query: str,
        country: str = "Global",
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute IQVIA analysis.
        
        Args:
            query: User's query
            country: Target country
            indication: Medical indication
            
        Returns:
            AgentOutput with market intelligence
        """
        logger.info(f"🔍 [IQVIA] Analyzing market for {indication or query}")
        
        try:
            # Determine indication from query or parameter
            analysis_indication = indication or self._extract_indication(query)
            
            # Fetch market size
            market_size_data = iqvia_service.get_market_size(
                analysis_indication,
                country
            )
            
            # Fetch competitors
            competitors_data = iqvia_service.get_competitors(
                analysis_indication,
                country
            )
            
            # Fetch therapy landscape
            therapy_data = iqvia_service.get_therapy_landscape(
                analysis_indication
            )
            
            # Structure output
            output_data = {
                "market_size": market_size_data.get("market_size_usd_billion"),
                "cagr": market_size_data.get("cagr_percent"),
                "currency": market_size_data.get("currency"),
                "forecast_period": market_size_data.get("forecast_period"),
                "competitors": competitors_data.get("top_competitors", []),
                "market_concentration": competitors_data.get("market_concentration", {}),
                "therapy_dynamics": competitors_data.get("therapy_dynamics", ""),
                "therapy_landscape": therapy_data.get("therapy_types", {}),
                "innovation_areas": therapy_data.get("innovation_areas", [])
            }
            
            logger.info(f"✓ [IQVIA] Market analysis complete: ${output_data['market_size']}B market")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [IQVIA] Analysis failed: {str(e)}")
            return {
                "agent_name": self.name,
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    @staticmethod
    def _extract_indication(query: str) -> str:
        """Extract medical indication from query"""
        # Simple extraction - in production, use NER
        keywords = [
            "diabetes", "oncology", "cancer", "cardiovascular",
            "respiratory", "infectious disease", "depression",
            "alzheimer's", "parkinson's"
        ]
        
        query_lower = query.lower()
        for keyword in keywords:
            if keyword in query_lower:
                return keyword
        
        # Default
        return "oncology"
