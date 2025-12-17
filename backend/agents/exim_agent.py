"""
EXIM Trends Agent

Handles import-export data, supply chain risk, and API sourcing analysis.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import exim_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class EXIMAgent:
    """
    EXIM (Import-Export) agent for supply chain intelligence.
    
    Responsibilities:
    - API import source analysis
    - Formulation export trends
    - Supply chain risk assessment
    - Country dependency analysis
    """
    
    def __init__(self):
        self.name = "exim_trends"
        self.description = "Supply chain and import-export analysis"
    
    async def execute(
        self,
        query: str,
        country: str = "Global",
        molecule: Optional[str] = None,
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute EXIM analysis.
        
        Args:
            query: User's query
            country: Target country
            molecule: Drug molecule
            indication: Medical indication
            
        Returns:
            AgentOutput with supply chain intelligence
        """
        logger.info(f"📦 [EXIM] Analyzing supply chain for {molecule or query}")
        
        try:
            # Determine ingredient/molecule
            ingredient = molecule or self._extract_ingredient(query)
            
            # Get import trends
            import_trends = exim_service.get_api_import_trends(country, ingredient)
            
            # Get export data
            export_data = exim_service.get_formulation_export_data(ingredient, country)
            
            # Analyze supply chain risk
            risk_analysis = exim_service.analyze_supply_chain_risk(ingredient)
            
            # Structure output
            output_data = {
                "ingredient": ingredient,
                "target_country": country,
                "import_sources": import_trends.get("import_sources", {}),
                "supply_concentration": self._calculate_concentration(
                    import_trends.get("import_sources", {})
                ),
                "supply_concentration_index": import_trends.get("supply_concentration_index", 0),
                "trend": import_trends.get("trend", "stable"),
                "export_volume_mt": export_data.get("export_volume_mt", 0),
                "export_value_usd_m": export_data.get("value_usd_million", 0),
                "risk_level": risk_analysis.get("risk_level", "MEDIUM"),
                "concentration_risk": risk_analysis.get("concentration_risk", "MEDIUM"),
                "geopolitical_risk": risk_analysis.get("geopolitical_risk", "MEDIUM"),
                "alternative_sources": risk_analysis.get("alternative_sources", 1),
                "recommendations": risk_analysis.get("recommendations", [])
            }
            
            logger.info(f"✓ [EXIM] Supply chain analysis complete: Risk level {output_data['risk_level']}")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [EXIM] Analysis failed: {str(e)}")
            return {
                "agent_name": self.name,
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    @staticmethod
    def _extract_ingredient(query: str) -> str:
        """Extract ingredient/molecule from query"""
        keywords = ["api", "ingredient", "compound", "molecule", "drug", "pharmaceutical"]
        parts = query.split()
        
        for i, part in enumerate(parts):
            if any(kw in part.lower() for kw in keywords) and i + 1 < len(parts):
                return parts[i + 1]
        
        return "Active_Ingredient_A"
    
    @staticmethod
    def _calculate_concentration(sources: dict) -> str:
        """Assess supply concentration risk"""
        if not sources:
            return "Unknown"
        
        values = list(sources.values())
        total = sum(values)
        
        if total == 0:
            return "Unknown"
        
        percentages = [v / total * 100 for v in values]
        percentages.sort(reverse=True)
        
        # HHI-like calculation
        hhi = sum(p**2 for p in percentages)
        
        if hhi > 2500:
            return "Highly concentrated - Supply from 1-2 countries"
        elif hhi > 1500:
            return "Moderately concentrated - Geographic concentration risk"
        else:
            return "Diversified - Multiple sources available"
