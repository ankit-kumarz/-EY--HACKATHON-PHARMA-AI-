"""
Web Intelligence Agent

Handles research, guidelines, publications, news, and real-world evidence.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import web_intelligence_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class WebIntelligenceAgent:
    """
    Web intelligence agent for research and external data.
    
    Responsibilities:
    - Regulatory guideline search
    - Scientific publication discovery
    - News and market updates
    - Real-world evidence signals
    """
    
    def __init__(self):
        self.name = "web_intelligence"
        self.description = "Research, guidelines, publications, and market intelligence"
    
    async def execute(
        self,
        query: str,
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute web intelligence analysis.
        
        Args:
            query: User's query
            indication: Medical indication
            
        Returns:
            AgentOutput with research intelligence
        """
        logger.info(f"🔍 [WEB] Searching research and guidelines for {indication or query}")
        
        try:
            # Determine indication
            analysis_indication = indication or self._extract_indication(query)
            
            # Search guidelines
            guidelines_data = web_intelligence_service.search_guidelines(analysis_indication)
            
            # Search publications
            publications_data = web_intelligence_service.search_publications(query, top_k=10)
            
            # Search news
            news_data = web_intelligence_service.search_news(analysis_indication, period_days=90)
            
            # Structure output
            output_data = {
                "indication": analysis_indication,
                "guidelines": guidelines_data.get("guidelines", []),
                "guidelines_count": guidelines_data.get("guidelines_found", 0),
                "publications": publications_data.get("publications", []),
                "publications_total": publications_data.get("total_publications_found", 0),
                "trending_topics": publications_data.get("trending", []),
                "news_articles": news_data.get("news_articles", []),
                "regulatory_updates": news_data.get("regulatory_updates", 0),
                "competitor_activities": news_data.get("competitor_activities", 0),
                "rwe_signals": self._extract_rwe_signals(news_data, publications_data),
                "latest_insights": self._compile_insights(
                    guidelines_data,
                    publications_data,
                    news_data
                )
            }
            
            logger.info(f"✓ [WEB] Web research complete: {output_data['guidelines_count']} guidelines, "
                       f"{output_data['publications_total']} publications found")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [WEB] Analysis failed: {str(e)}")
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
        
        return "general"
    
    @staticmethod
    def _extract_rwe_signals(news_data: dict, publications_data: dict) -> list:
        """Extract real-world evidence signals from data"""
        signals = []
        
        # From news
        if news_data.get("competitor_activities", 0) > 3:
            signals.append("High competitive activity indicates strong market interest")
        
        # From publications
        trending = publications_data.get("trending", [])
        if trending:
            signals.extend([f"Emerging evidence on: {t}" for t in trending[:2]])
        
        if not signals:
            signals = ["Limited RWE signals in recent data"]
        
        return signals
    
    @staticmethod
    def _compile_insights(guidelines_data: dict, publications_data: dict, news_data: dict) -> list:
        """Compile key insights from all web sources"""
        insights = []
        
        # From guidelines
        if guidelines_data.get("guidelines"):
            latest_guideline = guidelines_data["guidelines"][0]
            insights.append(
                f"Latest regulatory guidance: {latest_guideline.get('source')} {latest_guideline.get('year')}"
            )
        
        # From publications
        if publications_data.get("publications"):
            top_paper = publications_data["publications"][0]
            insights.append(
                f"High-impact research: {top_paper.get('journal')} "
                f"({top_paper.get('citations', 0)} citations)"
            )
        
        # From news
        if news_data.get("news_articles"):
            latest_news = news_data["news_articles"][0]
            insights.append(
                f"Recent news: {latest_news.get('source')} - "
                f"{latest_news.get('date', 'Recent')}"
            )
        
        return insights
