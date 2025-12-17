"""
Molecule Viability Scoring (MVS) Agent

Computes a composite viability score from:
- Market Attractiveness (40%)
- Patent Freedom (30%)
- Clinical Readiness (20%)
- Supply Chain Risk (10%)

Returns a weighted score (0-100) indicating overall opportunity viability.
"""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class MoleculeViabilityAgent:
    """
    Scores molecule/indication opportunities using weighted criteria.
    
    Formula:
    MVS Score = 
        0.4 × Market Score +
        0.3 × Patent Score +
        0.2 × Clinical Score +
        0.1 × Supply Chain Score
    """
    
    def __init__(self):
        """Initialize the MVS agent"""
        self.weights = {
            "market": 0.4,
            "patent": 0.3,
            "clinical": 0.2,
            "supply_chain": 0.1
        }
        logger.info("✓ Molecule Viability Scoring Agent initialized")
    
    async def execute(
        self,
        aggregated_data: Dict[str, Any],
        **kwargs
    ) -> Dict[str, Any]:
        """
        Calculate viability score from aggregated agent outputs.
        
        Args:
            aggregated_data: Results from all agents
            
        Returns:
            Agent output with viability score and breakdown
        """
        try:
            logger.info("🎯 Computing molecule viability score...")
            
            # Extract scores from each dimension
            market_score = self._score_market(aggregated_data.get("market_opportunity"))
            patent_score = self._score_patent(aggregated_data.get("patent_landscape"))
            clinical_score = self._score_clinical(aggregated_data.get("clinical_pathway"))
            supply_chain_score = self._score_supply_chain(aggregated_data.get("supply_chain_risk"))
            
            # Calculate weighted total
            total_score = (
                self.weights["market"] * market_score +
                self.weights["patent"] * patent_score +
                self.weights["clinical"] * clinical_score +
                self.weights["supply_chain"] * supply_chain_score
            )
            
            # Determine recommendation tier
            recommendation = self._determine_recommendation(total_score)
            
            # Identify strengths and weaknesses
            scores_breakdown = {
                "market": market_score,
                "patent": patent_score,
                "clinical": clinical_score,
                "supply_chain": supply_chain_score
            }
            
            strengths = [k for k, v in scores_breakdown.items() if v >= 75]
            weaknesses = [k for k, v in scores_breakdown.items() if v < 60]
            
            logger.info(f"✓ MVS Score calculated: {total_score:.1f}/100 ({recommendation})")
            
            return {
                "agent_name": "molecule_viability",
                "status": "completed",
                "data": {
                    "total_score": round(total_score, 1),
                    "recommendation": recommendation,
                    "breakdown": scores_breakdown,
                    "weights": self.weights,
                    "strengths": strengths,
                    "weaknesses": weaknesses,
                    "confidence_level": self._calculate_confidence(scores_breakdown)
                },
                "execution_time_ms": 50
            }
            
        except Exception as e:
            logger.error(f"✗ MVS Agent error: {str(e)}")
            return {
                "agent_name": "molecule_viability",
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    def _score_market(self, market_data: Optional[Dict]) -> float:
        """
        Score market attractiveness (0-100).
        
        Factors:
        - Market size (large = better)
        - Growth rate (high CAGR = better)
        - Competition intensity (low = better)
        """
        if not market_data:
            return 50.0  # Neutral score if no data
        
        score = 50.0  # Start at midpoint
        
        # Market size contribution
        market_size = market_data.get("market_size", 0)
        if isinstance(market_size, str):
            market_size = float(market_size.replace("B", "").replace("$", ""))
        
        if market_size > 10:
            score += 20
        elif market_size > 5:
            score += 15
        elif market_size > 1:
            score += 10
        
        # Growth rate contribution
        growth_rate = market_data.get("growth_rate", "")
        if isinstance(growth_rate, str):
            if "%" in growth_rate:
                cagr = float(growth_rate.replace("%", "").split()[0])
                if cagr > 15:
                    score += 20
                elif cagr > 10:
                    score += 15
                elif cagr > 5:
                    score += 10
        
        # Competition contribution
        competitors = market_data.get("competitors", [])
        if len(competitors) < 3:
            score += 10
        elif len(competitors) < 5:
            score += 5
        
        return min(100.0, score)
    
    def _score_patent(self, patent_data: Optional[Dict]) -> float:
        """
        Score patent freedom and IP protection (0-100).
        
        Factors:
        - FTO status (clear = best)
        - Active patents (more = better for protection)
        - Expiry timeline (longer = better)
        """
        if not patent_data:
            return 50.0
        
        score = 50.0
        
        # FTO status - critical factor
        fto_status = patent_data.get("fto_status")
        if fto_status is True or fto_status == "clear":
            score += 30
        elif fto_status == "unclear":
            score += 10
        
        # Active patents for protection
        active_patents = patent_data.get("active_patents", 0)
        if active_patents > 5:
            score += 15
        elif active_patents > 2:
            score += 10
        elif active_patents > 0:
            score += 5
        
        # Expiry timeline
        expiry = patent_data.get("expiry_timeline", "")
        if "10+ years" in str(expiry) or "extended" in str(expiry):
            score += 5
        
        return min(100.0, score)
    
    def _score_clinical(self, clinical_data: Optional[Dict]) -> float:
        """
        Score clinical readiness (0-100).
        
        Factors:
        - Number of active trials
        - Phase distribution (Phase 3/4 = better)
        - Timeline to market
        """
        if not clinical_data:
            return 50.0
        
        score = 50.0
        
        # Number of trials
        active_trials = clinical_data.get("active_trials", 0)
        if active_trials > 10:
            score += 20
        elif active_trials > 5:
            score += 15
        elif active_trials > 0:
            score += 10
        
        # Phase distribution
        phase_dist = clinical_data.get("phase_distribution", {})
        if isinstance(phase_dist, dict):
            phase_3_4 = phase_dist.get("Phase 3", 0) + phase_dist.get("Phase 4", 0)
            if phase_3_4 > 5:
                score += 20
            elif phase_3_4 > 0:
                score += 10
        
        # Timeline
        timeline = clinical_data.get("timeline", "")
        if "fast track" in str(timeline).lower() or "accelerated" in str(timeline).lower():
            score += 10
        
        return min(100.0, score)
    
    def _score_supply_chain(self, supply_data: Optional[Dict]) -> float:
        """
        Score supply chain reliability (0-100).
        
        Factors:
        - Risk level (low = best)
        - Source diversification
        - API availability
        """
        if not supply_data:
            return 70.0  # Assume reasonable supply by default
        
        score = 70.0
        
        # Risk level assessment
        risk_level = supply_data.get("risk_level", "").lower()
        if risk_level == "low":
            score += 20
        elif risk_level == "medium":
            score += 10
        elif risk_level == "high":
            score -= 20
        
        # Source diversification
        concentration = supply_data.get("concentration", "")
        if "diversified" in str(concentration).lower():
            score += 10
        elif "concentrated" in str(concentration).lower():
            score -= 10
        
        return max(0.0, min(100.0, score))
    
    def _determine_recommendation(self, score: float) -> str:
        """
        Convert numerical score to recommendation tier.
        """
        if score >= 80:
            return "Strongly Recommended"
        elif score >= 65:
            return "Recommended"
        elif score >= 50:
            return "Conditionally Recommended"
        elif score >= 35:
            return "Further Analysis Required"
        else:
            return "Not Recommended"
    
    def _calculate_confidence(self, scores: Dict[str, float]) -> str:
        """
        Determine confidence level based on score consistency.
        """
        if not scores:
            return "Low"
        
        values = list(scores.values())
        avg = sum(values) / len(values)
        variance = sum((x - avg) ** 2 for x in values) / len(values)
        
        if variance < 100:
            return "High"
        elif variance < 300:
            return "Medium"
        else:
            return "Low"
