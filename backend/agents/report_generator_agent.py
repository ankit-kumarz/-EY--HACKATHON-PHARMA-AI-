"""
Report Generator Agent

Produces structured Innovation Story reports for stakeholder consumption.
"""

import logging
import json
from typing import Any, Dict, Optional
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class ReportGeneratorAgent:
    """
    Report generation agent for producing Innovation Story outputs.
    
    Responsibilities:
    - Structure comprehensive analysis reports
    - Executive summary creation
    - Risk assessment
    - Strategic recommendations
    - PDF/markdown output (mock)
    """
    
    def __init__(self):
        self.name = "report_generator"
        self.description = "Innovation story and strategic analysis report generation"
        self.reports_dir = Path("data/reports")
        self.reports_dir.mkdir(parents=True, exist_ok=True)
    
    async def generate(
        self,
        query: str,
        agent_results: Dict[str, Any],
        synthesis: Dict[str, Any],
        country: Optional[str] = None,
        molecule: Optional[str] = None,
        indication: Optional[str] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Generate comprehensive Innovation Story report.
        
        Args:
            query: Original user query
            agent_results: Results from all worker agents
            synthesis: Master agent synthesis
            country: Target country
            molecule: Drug molecule
            indication: Medical indication
            
        Returns:
            Report data with structure and download URL
        """
        logger.info("📄 [REPORT] Generating Innovation Story report...")
        
        try:
            # Extract agent data
            iqvia_data = agent_results.get("iqvia", {}).get("data", {})
            patent_data = agent_results.get("patents", {}).get("data", {})
            clinical_data = agent_results.get("clinical_trials", {}).get("data", {})
            exim_data = agent_results.get("exim", {}).get("data", {})
            web_data = agent_results.get("web_intelligence", {}).get("data", {})
            internal_data = agent_results.get("internal_knowledge", {}).get("data", {})
            
            # Build report structure
            report = {
                "title": self._generate_title(molecule, indication),
                "executive_summary": self._generate_executive_summary(
                    synthesis, iqvia_data, patent_data, clinical_data
                ),
                "report_metadata": {
                    "generated_at": datetime.utcnow().isoformat(),
                    "query": query,
                    "target_country": country or "Global",
                    "molecule": molecule or "N/A",
                    "indication": indication or "Multiple",
                    "analyst": "AI Research Co-Pilot",
                    "version": "1.0"
                },
                "sections": {
                    "market_opportunity": self._build_market_section(iqvia_data),
                    "competitive_landscape": self._build_competitive_section(iqvia_data),
                    "patent_landscape": self._build_patent_section(patent_data),
                    "clinical_pathway": self._build_clinical_section(clinical_data),
                    "supply_chain": self._build_supply_chain_section(exim_data),
                    "research_evidence": self._build_research_section(web_data),
                    "strategic_alignment": self._build_alignment_section(internal_data),
                    "key_insights": synthesis.get("key_points", []),
                    "implications": synthesis.get("implications", "")
                },
                "risk_assessment": self._build_risk_assessment(
                    patent_data, clinical_data, exim_data
                ),
                "strategic_recommendation": self._generate_recommendation(
                    iqvia_data, patent_data, clinical_data, internal_data
                ),
                "next_steps": self._generate_next_steps(
                    synthesis.get("next_steps", []),
                    clinical_data,
                    patent_data
                )
            }
            
            # Save report
            report_id = self._save_report(report)
            
            # Build return object
            response = {
                "title": report["title"],
                "executive_summary": report["executive_summary"],
                "sections": report["sections"],
                "risk_assessment": report["risk_assessment"],
                "strategic_recommendation": report["strategic_recommendation"],
                "next_steps": report["next_steps"],
                "report_metadata": report["report_metadata"],
                "download_url": f"/report/download/{report_id}",
                "download_format": "json"  # Can be extended to PDF
            }
            
            logger.info(f"✓ [REPORT] Report generated successfully: {report_id}")
            
            return response
            
        except Exception as e:
            logger.error(f"✗ [REPORT] Report generation failed: {str(e)}")
            return {
                "title": "Error Generating Report",
                "executive_summary": f"Report generation encountered an error: {str(e)}",
                "sections": {},
                "risk_assessment": {},
                "strategic_recommendation": "Contact support",
                "next_steps": []
            }
    
    @staticmethod
    def _generate_title(molecule: Optional[str], indication: Optional[str]) -> str:
        """Generate report title"""
        if molecule and indication:
            return f"Innovation Opportunity: {molecule} Repurposing for {indication}"
        elif molecule:
            return f"Market & Development Analysis: {molecule}"
        elif indication:
            return f"Therapeutic Opportunity Assessment: {indication}"
        else:
            return "Pharmaceutical Innovation Strategy Report"
    
    @staticmethod
    def _generate_executive_summary(
        synthesis: dict,
        iqvia_data: dict,
        patent_data: dict,
        clinical_data: dict
    ) -> str:
        """Generate executive summary"""
        parts = [synthesis.get("summary", "")]
        
        # Add key metrics
        market_size = iqvia_data.get("market_size")
        if market_size:
            parts.append(
                f"The target market is valued at ${market_size}B with "
                f"{iqvia_data.get('cagr', 'robust')} CAGR."
            )
        
        if patent_data.get("fto_clear"):
            parts.append("Freedom-to-operate analysis confirms clear IP landscape.")
        
        if clinical_data.get("total_trials"):
            parts.append(
                f"Clinical validation is supported by {clinical_data.get('total_trials')} "
                f"active trials in the indication."
            )
        
        parts.append(
            "This analysis presents a compelling opportunity for strategic evaluation "
            "and potential investment in development or licensing."
        )
        
        return " ".join(parts)
    
    @staticmethod
    def _build_market_section(iqvia_data: dict) -> Dict[str, Any]:
        """Build market opportunity section"""
        return {
            "market_size_usd_billion": iqvia_data.get("market_size", "N/A"),
            "cagr_percent": iqvia_data.get("cagr", "N/A"),
            "forecast_period": iqvia_data.get("forecast_period", "2024-2030"),
            "therapy_landscape": iqvia_data.get("therapy_landscape", {}),
            "innovation_areas": iqvia_data.get("innovation_areas", []),
            "strategic_rationale": (
                "Market growth trajectory and unmet medical need provide strong "
                "business case for investment"
            )
        }
    
    @staticmethod
    def _build_competitive_section(iqvia_data: dict) -> Dict[str, Any]:
        """Build competitive landscape section"""
        return {
            "competitors": iqvia_data.get("competitors", []),
            "market_concentration": iqvia_data.get("market_concentration", {}),
            "therapy_dynamics": iqvia_data.get("therapy_dynamics", ""),
            "competitive_positioning": (
                "Market remains fragmented with opportunity for differentiation through "
                "novel mechanisms or improved efficacy/safety profiles"
            )
        }
    
    @staticmethod
    def _build_patent_section(patent_data: dict) -> Dict[str, Any]:
        """Build patent landscape section"""
        return {
            "compound": patent_data.get("compound", "N/A"),
            "active_patents": patent_data.get("active_patents", 0),
            "total_patents_found": patent_data.get("total_patents_found", 0),
            "fto_clear": patent_data.get("fto_clear", False),
            "fto_risk_score": patent_data.get("fto_risk_score", "UNKNOWN"),
            "expiry_timeline": patent_data.get("expiry_timeline", "N/A"),
            "key_patents": patent_data.get("patents", [])[:3],
            "recommendations": patent_data.get("recommendations", [])
        }
    
    @staticmethod
    def _build_clinical_section(clinical_data: dict) -> Dict[str, Any]:
        """Build clinical pathway section"""
        return {
            "total_active_trials": clinical_data.get("total_trials", 0),
            "recruiting_trials": clinical_data.get("recruiting_trials", 0),
            "phase_distribution": clinical_data.get("phase_distribution", {}),
            "pipeline_stage": clinical_data.get("pipeline_stage", "Early stage"),
            "avg_development_time": clinical_data.get("avg_development_time", "5-7 years"),
            "success_rates": clinical_data.get("success_rates", {}),
            "top_sponsors": clinical_data.get("top_sponsors", [])[:3],
            "clinical_rationale": (
                "Existing clinical trial landscape validates market interest and provides "
                "pathway template for development strategy"
            )
        }
    
    @staticmethod
    def _build_supply_chain_section(exim_data: dict) -> Dict[str, Any]:
        """Build supply chain section"""
        return {
            "ingredient": exim_data.get("ingredient", "N/A"),
            "import_sources": exim_data.get("import_sources", {}),
            "supply_concentration": exim_data.get("supply_concentration", "N/A"),
            "risk_level": exim_data.get("risk_level", "MEDIUM"),
            "concentration_risk": exim_data.get("concentration_risk", "MEDIUM"),
            "geopolitical_risk": exim_data.get("geopolitical_risk", "MEDIUM"),
            "alternative_sources_count": exim_data.get("alternative_sources", 0),
            "mitigation_strategies": exim_data.get("recommendations", [])
        }
    
    @staticmethod
    def _build_research_section(web_data: dict) -> Dict[str, Any]:
        """Build research evidence section"""
        return {
            "guidelines": web_data.get("guidelines", [])[:2],
            "publications_count": web_data.get("publications_total", 0),
            "key_publications": web_data.get("publications", [])[:3],
            "trending_topics": web_data.get("trending_topics", []),
            "regulatory_updates": web_data.get("regulatory_updates", 0),
            "competitor_activities": web_data.get("competitor_activities", 0),
            "rwe_signals": web_data.get("rwe_signals", [])
        }
    
    @staticmethod
    def _build_alignment_section(internal_data: dict) -> Dict[str, Any]:
        """Build strategic alignment section"""
        return {
            "alignment_score": round(internal_data.get("strategic_alignment_score", 0), 2),
            "ongoing_programs": internal_data.get("ongoing_programs", 0),
            "related_programs": internal_data.get("related_programs", [])[:3],
            "strategic_fit": internal_data.get("strategic_fit_description", ""),
            "capability_areas": internal_data.get("capability_areas", []),
            "recommendations": internal_data.get("recommendations", [])
        }
    
    @staticmethod
    def _build_risk_assessment(
        patent_data: dict,
        clinical_data: dict,
        exim_data: dict
    ) -> Dict[str, Any]:
        """Build risk assessment section"""
        risks = {
            "ip_risks": [],
            "clinical_risks": [],
            "supply_risks": [],
            "overall_risk_rating": "MEDIUM"
        }
        
        # IP risks
        if not patent_data.get("fto_clear"):
            risks["ip_risks"].append("FTO clearance required before development")
        
        if patent_data.get("fto_risk_score") == "HIGH":
            risks["ip_risks"].append("Patent landscape complexity may require design-around")
        
        # Clinical risks
        if clinical_data.get("total_trials", 0) < 10:
            risks["clinical_risks"].append("Limited existing clinical data may extend timeline")
        
        phase_dist = clinical_data.get("phase_distribution", {})
        if phase_dist.get("phase_3", 0) == 0:
            risks["clinical_risks"].append("No Phase 3 data available - regulatory path must be planned")
        
        # Supply risks
        if exim_data.get("risk_level") == "HIGH":
            risks["supply_risks"].append("Supply chain concentration requires mitigation strategy")
        
        # Set overall rating
        total_risks = len(risks["ip_risks"]) + len(risks["clinical_risks"]) + len(risks["supply_risks"])
        if total_risks > 4:
            risks["overall_risk_rating"] = "HIGH"
        elif total_risks > 2:
            risks["overall_risk_rating"] = "MEDIUM"
        else:
            risks["overall_risk_rating"] = "LOW"
        
        return risks
    
    @staticmethod
    def _generate_recommendation(
        iqvia_data: dict,
        patent_data: dict,
        clinical_data: dict,
        internal_data: dict
    ) -> str:
        """Generate strategic recommendation"""
        scores = {
            "market": 0.0,
            "patent": 0.0,
            "clinical": 0.0,
            "internal": 0.0
        }
        
        # Market score
        market_size = iqvia_data.get("market_size", 0)
        if market_size > 50:
            scores["market"] = 0.8
        elif market_size > 20:
            scores["market"] = 0.6
        else:
            scores["market"] = 0.4
        
        # Patent score
        if patent_data.get("fto_clear"):
            scores["patent"] = 0.8
        else:
            scores["patent"] = 0.4
        
        # Clinical score
        trials = clinical_data.get("total_trials", 0)
        if trials > 100:
            scores["clinical"] = 0.8
        elif trials > 20:
            scores["clinical"] = 0.6
        else:
            scores["clinical"] = 0.4
        
        # Internal alignment
        alignment = internal_data.get("strategic_alignment_score", 0)
        scores["internal"] = alignment
        
        # Weighted recommendation
        overall_score = (
            scores["market"] * 0.3 +
            scores["patent"] * 0.25 +
            scores["clinical"] * 0.25 +
            scores["internal"] * 0.2
        )
        
        if overall_score > 0.7:
            return (
                "RECOMMENDATION: PROCEED WITH DEVELOPMENT\n\n"
                "Strong multifactorial support for investment. All key metrics indicate "
                "favorable opportunity with manageable risks. Recommend immediate initiation "
                "of detailed development plan and resource allocation."
            )
        elif overall_score > 0.5:
            return (
                "RECOMMENDATION: PROCEED WITH CAUTION / CONDITIONAL PURSUIT\n\n"
                "Moderate opportunity with specific risk factors requiring mitigation. "
                "Recommend addressing identified gaps and conducting detailed feasibility "
                "study before full resource commitment."
            )
        else:
            return (
                "RECOMMENDATION: CONSIDER PARTNERSHIP OR FURTHER ANALYSIS\n\n"
                "Opportunity has merit but significant barriers exist. Consider strategic "
                "partnerships, licensing, or further research to validate assumptions "
                "before internal development commitment."
            )
    
    @staticmethod
    def _generate_next_steps(
        synthesis_steps: list,
        clinical_data: dict,
        patent_data: dict
    ) -> list:
        """Generate actionable next steps"""
        steps = []
        
        # From synthesis
        steps.extend(synthesis_steps)
        
        # Patent-specific steps
        if not patent_data.get("fto_clear"):
            steps.insert(0, "Conduct freedom-to-operate analysis to identify design-around options")
        
        # Clinical-specific steps
        if clinical_data.get("total_trials", 0) < 10:
            steps.append("Plan IND-enabling studies to support regulatory filing")
        
        # Generic next steps
        if "financial modeling" not in str(steps).lower():
            steps.append("Develop detailed financial model and ROI projections")
        
        if "governance" not in str(steps).lower():
            steps.append("Establish project governance and cross-functional steering committee")
        
        return steps
    
    def _save_report(self, report: Dict[str, Any]) -> str:
        """Save report to storage and return report ID"""
        import uuid
        
        report_id = str(uuid.uuid4())[:8]
        report_path = self.reports_dir / f"report_{report_id}.json"
        
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        logger.info(f"💾 Report saved to {report_path}")
        
        return report_id
