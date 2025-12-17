"""
Internal Knowledge Agent

Handles company's internal documents, strategy alignment, and proprietary insights.
"""

import logging
from typing import Any, Dict, Optional

from services.mock_apis import internal_knowledge_service
from models.schemas import AgentOutput

logger = logging.getLogger(__name__)


class InternalKnowledgeAgent:
    """
    Internal knowledge agent for company proprietary data.
    
    Responsibilities:
    - Internal document search (vector DB)
    - Strategy alignment assessment
    - Related program discovery
    - Capability gap analysis
    """
    
    def __init__(self):
        self.name = "internal_knowledge"
        self.description = "Internal research, strategy alignment, and proprietary insights"
    
    async def execute(
        self,
        query: str,
        molecule: Optional[str] = None,
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute internal knowledge search.
        
        Args:
            query: User's query
            molecule: Drug molecule
            indication: Medical indication
            
        Returns:
            AgentOutput with internal insights
        """
        logger.info(f"🔐 [INTERNAL] Searching company knowledge base for {molecule or query}")
        
        try:
            # Search internal documents
            search_query = f"{query} {molecule or ''} {indication or ''}"
            docs_data = internal_knowledge_service.search_documents(search_query, top_k=5)
            
            # Check strategic alignment
            alignment_data = internal_knowledge_service.get_strategic_alignment(
                molecule or "Compound",
                indication or "Indication"
            )
            
            # Structure output
            output_data = {
                "search_query": query,
                "documents_found": docs_data.get("documents_found", 0),
                "documents": docs_data.get("documents", []),
                "strategic_alignment_score": alignment_data.get("alignment_score", 0),
                "ongoing_programs": alignment_data.get("ongoing_programs", 0),
                "related_programs": alignment_data.get("related_programs", []),
                "strategic_fit_description": alignment_data.get("strategic_fit", ""),
                "capability_areas": self._extract_capability_areas(docs_data),
                "recommendations": self._generate_recommendations(alignment_data)
            }
            
            logger.info(f"✓ [INTERNAL] Knowledge search complete: "
                       f"Alignment score {output_data['strategic_alignment_score']:.2f}")
            
            return {
                "agent_name": self.name,
                "status": "completed",
                "data": output_data
            }
            
        except Exception as e:
            logger.error(f"✗ [INTERNAL] Analysis failed: {str(e)}")
            return {
                "agent_name": self.name,
                "status": "error",
                "data": {},
                "error": str(e)
            }
    
    @staticmethod
    def _extract_capability_areas(docs_data: dict) -> list:
        """Extract company capability areas from documents"""
        capability_areas = []
        
        docs = docs_data.get("documents", [])
        doc_types = set(d.get("type", "") for d in docs)
        
        type_to_capability = {
            "Strategy Deck": "Strategic planning and market entry",
            "R&D Brief": "Research and development capability",
            "Market Analysis": "Market intelligence and competitive analysis",
            "Patent Assessment": "IP and intellectual property expertise"
        }
        
        for doc_type in doc_types:
            if doc_type in type_to_capability:
                capability_areas.append(type_to_capability[doc_type])
        
        if not capability_areas:
            capability_areas = ["General pharmaceutical R&D capability"]
        
        return capability_areas
    
    @staticmethod
    def _generate_recommendations(alignment_data: dict) -> list:
        """Generate recommendations based on internal alignment"""
        recommendations = []
        
        alignment = alignment_data.get("alignment_score", 0)
        
        if alignment > 0.8:
            recommendations.append("Strong strategic fit - prioritize development")
            recommendations.append("Leverage existing related programs for synergy")
        elif alignment > 0.6:
            recommendations.append("Moderate alignment - assess integration opportunities")
            recommendations.append("Evaluate capability gaps against requirements")
        else:
            recommendations.append("Limited alignment - consider partnership/licensing")
            recommendations.append("Assess build vs. buy vs. partner options")
        
        programs = alignment_data.get("ongoing_programs", 0)
        if programs > 3:
            recommendations.append("Multiple related programs provide development acceleration")
        
        return recommendations
