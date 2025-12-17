"""
Master Orchestrator - Super Agent Agentic AI System

Coordinates all worker agents and produces unified analysis with:
- Intent Understanding
- Task Planning
- Agent Delegation
- Viability Scoring
- Visualization
- Synthesis & Reporting
"""

import asyncio
import logging
from typing import Any, Dict, List, Optional
from datetime import datetime

from agents.iqvia_agent import IQVIAAgent
from agents.patent_agent import PatentAgent
from agents.clinical_trials_agent import ClinicalTrialsAgent
from agents.exim_agent import EXIMAgent
from agents.web_intelligence_agent import WebIntelligenceAgent
from agents.internal_knowledge_agent import InternalKnowledgeAgent
from agents.mvs_agent import MoleculeViabilityAgent
from agents.report_generator_agent import ReportGeneratorAgent
from services.visualization_service import VisualizationService

logger = logging.getLogger(__name__)


class MasterOrchestrator:
    """
    Master orchestrator that coordinates all worker agents.
    
    Flow:
    1. Analyze query intent
    2. Select agents to dispatch
    3. Execute agents in parallel
    4. Aggregate results
    5. Generate synthesis
    6. Produce report
    """
    
    def __init__(self):
        """Initialize all agents"""
        self.iqvia_agent = IQVIAAgent()
        self.patent_agent = PatentAgent()
        self.clinical_trials_agent = ClinicalTrialsAgent()
        self.exim_agent = EXIMAgent()
        self.web_intelligence_agent = WebIntelligenceAgent()
        self.internal_knowledge_agent = InternalKnowledgeAgent()
        self.mvs_agent = MoleculeViabilityAgent()
        self.report_generator_agent = ReportGeneratorAgent()
        
        # Agent registry
        self.agents = {
            "iqvia": self.iqvia_agent,
            "patents": self.patent_agent,
            "clinical_trials": self.clinical_trials_agent,
            "exim": self.exim_agent,
            "web_intelligence": self.web_intelligence_agent,
            "internal_knowledge": self.internal_knowledge_agent,
            "mvs": self.mvs_agent,
        }
        
        # Scoring adjustment weights (for feedback loop)
        self.scoring_adjustments = {
            "market": 1.0,
            "patent": 1.0,
            "clinical": 1.0,
            "supply_chain": 1.0
        }
        
        logger.info("✓ Master Orchestrator initialized with 7 worker agents + MVS scoring")
    
    async def process(
        self,
        query: str,
        country: str = "Global",
        molecule: Optional[str] = None,
        indication: Optional[str] = None,
        chat_history: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Main orchestration pipeline.
        
        Args:
            query: User's research query
            country: Target country
            molecule: Drug molecule of interest
            indication: Medical indication
            chat_history: Previous messages
            
        Returns:
            Complete analysis with synthesis and report data
        """
        logger.info(f"🎯 Starting Agentic AI orchestration for query: {query[:80]}...")
        
        # Step 1: Intent Understanding
        intent = self._analyze_intent(query)
        logger.info(f"📊 Intent Classification: {intent}")
        
        # Step 2: Task Planning
        task_plan = self._create_task_plan(intent, query)
        logger.info(f"📋 Task Plan: {len(task_plan)} steps → {' → '.join([t['name'] for t in task_plan])}")
        
        # Step 3: Agent Selection & Delegation
        agents_to_dispatch = self._select_agents(intent, query)
        logger.info(f"🤖 Delegating to {len(agents_to_dispatch)} agents: {list(agents_to_dispatch.keys())}")
        
        # Step 4: Parallel Execution
        agent_results = await self._execute_agents_parallel(
            agents_to_dispatch,
            query=query,
            country=country,
            molecule=molecule,
            indication=indication
        )
        
        # Step 5: Data Aggregation
        aggregated = self._aggregate_results(agent_results)
        logger.info("✓ Agent outputs aggregated")
        
        # Step 6: Viability Scoring (MVS Agent)
        mvs_result = await self.mvs_agent.execute(aggregated_data=aggregated)
        agent_results["molecule_viability"] = mvs_result
        viability_score = mvs_result.get("data", {})
        logger.info(f"✓ MVS Score: {viability_score.get('total_score', 0)}/100")
        
        # Step 7: Synthesis & Insights
        synthesis = self._generate_synthesis(aggregated, query, viability_score)
        logger.info("✓ Synthesis generated")
        
        # Step 8: Data Visualization
        charts = VisualizationService.generate_all_charts(agent_results, viability_score)
        logger.info(f"✓ Generated {len(charts)} charts")
        
        # Step 9: Report Generation
        report_data = await self.report_generator_agent.generate(
            query=query,
            agent_results=agent_results,
            synthesis=synthesis,
            viability_score=viability_score,
            charts=charts,
            country=country,
            molecule=molecule,
            indication=indication
        )
        
        logger.info("✓ Agentic orchestration complete")
        
        return {
            "synthesis": synthesis,
            "agent_outputs": agent_results,
            "report_data": report_data,
            "task_plan": task_plan,
            "viability_score": viability_score,
            "charts": charts
        }
    
    def _analyze_intent(self, query: str) -> Dict[str, bool]:
        """
        STEP 1: Intent Understanding
        
        Classify user query into research intents.
        Determines which analytical dimensions to explore.
        
        Returns dict with boolean flags for each agent type.
        """
        query_lower = query.lower()
        
        intent = {
            "market": any(w in query_lower for w in ["market", "size", "cagr", "competitor", "landscape", "opportunity"]),
            "patent": any(w in query_lower for w in ["patent", "ip", "fto", "freedom", "expiry", "intellectual property"]),
            "clinical": any(w in query_lower for w in ["trial", "phase", "clinical", "pipeline", "efficacy", "safety"]),
            "supply_chain": any(w in query_lower for w in ["supply", "exim", "import", "export", "risk", "api", "chain"]),
            "research": any(w in query_lower for w in ["research", "publication", "paper", "guideline", "evidence", "literature"]),
            "internal": any(w in query_lower for w in ["internal", "our", "we", "company", "strategy"]),
            "repurposing": any(w in query_lower for w in ["repurpos", "reposition", "new indication", "alternative use"]),
            "viability": any(w in query_lower for w in ["viability", "feasible", "score", "assess", "evaluate"])
        }
        
        # Always include market analysis and research unless explicitly not needed
        if not any(intent.values()):
            intent["market"] = True
            intent["research"] = True
            intent["viability"] = True
        
        return intent
    
    def _create_task_plan(self, intent: Dict[str, bool], query: str) -> List[Dict[str, str]]:
        """
        STEP 2: Task Planning
        
        Convert intent into an ordered execution plan.
        Each task represents a research step to be performed.
        """
        task_plan = []
        
        # Market Analysis - Usually first
        if intent.get("market", True):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Market Analysis",
                "description": "Assess market size, growth, competition",
                "agent": "iqvia"
            })
        
        # Clinical Research
        if intent.get("clinical"):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Clinical Trials Review",
                "description": "Analyze active trials, phases, outcomes",
                "agent": "clinical_trials"
            })
        
        # Patent Landscape
        if intent.get("patent"):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Patent Analysis",
                "description": "Check FTO, expiry timelines, IP risks",
                "agent": "patents"
            })
        
        # Supply Chain
        if intent.get("supply_chain"):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Supply Chain Assessment",
                "description": "Evaluate API sources, import dependencies",
                "agent": "exim"
            })
        
        # Literature Review
        if intent.get("research", True):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Literature Research",
                "description": "Review publications, guidelines, trends",
                "agent": "web_intelligence"
            })
        
        # Internal Knowledge
        if intent.get("internal"):
            task_plan.append({
                "step": len(task_plan) + 1,
                "name": "Internal Alignment Check",
                "description": "Review company strategy, programs",
                "agent": "internal_knowledge"
            })
        
        # Viability Scoring - Always last
        task_plan.append({
            "step": len(task_plan) + 1,
            "name": "Viability Scoring",
            "description": "Compute MVS score from all data",
            "agent": "mvs"
        })
        
        # Synthesis & Reporting
        task_plan.append({
            "step": len(task_plan) + 1,
            "name": "Synthesis & Reporting",
            "description": "Generate insights and recommendations",
            "agent": "orchestrator"
        })
        
        return task_plan
    
    def _select_agents(self, intent: Dict[str, bool], query: str) -> Dict[str, Any]:
        """
        Select which agents to dispatch based on intent.
        
        Always include: Market analysis, Web intelligence
        Conditionally include: Patents, Clinical trials, Supply chain, Internal docs
        """
        selected = {}
        
        # Market analysis - usually needed
        if intent.get("market", True):
            selected["iqvia"] = self.iqvia_agent
        
        # Patent analysis
        if intent.get("patent"):
            selected["patents"] = self.patent_agent
        
        # Clinical trials
        if intent.get("clinical"):
            selected["clinical_trials"] = self.clinical_trials_agent
        
        # Supply chain / EXIM
        if intent.get("supply_chain"):
            selected["exim"] = self.exim_agent
        
        # Web research / guidelines / publications
        if intent.get("research", True):
            selected["web_intelligence"] = self.web_intelligence_agent
        
        # Internal knowledge
        if intent.get("internal"):
            selected["internal_knowledge"] = self.internal_knowledge_agent
        
        # Default to market + research if nothing selected
        if not selected:
            selected["iqvia"] = self.iqvia_agent
            selected["web_intelligence"] = self.web_intelligence_agent
        
        return selected
    
    async def _execute_agents_parallel(
        self,
        agents_to_dispatch: Dict[str, Any],
        **kwargs
    ) -> Dict[str, Any]:
        """
        Execute all selected agents in parallel.
        
        Uses asyncio to run agents concurrently.
        """
        tasks = {}
        
        for agent_name, agent in agents_to_dispatch.items():
            # Create coroutine for each agent
            task = agent.execute(**kwargs)
            tasks[agent_name] = asyncio.create_task(task)
        
        # Wait for all agents to complete
        results = {}
        for agent_name, task in tasks.items():
            try:
                result = await task
                results[agent_name] = result
                logger.info(f"✓ {agent_name} agent completed")
            except Exception as e:
                logger.error(f"✗ {agent_name} agent failed: {str(e)}")
                results[agent_name] = {
                    "agent_name": agent_name,
                    "status": "error",
                    "data": {},
                    "error": str(e)
                }
        
        return results
    
    def _aggregate_results(self, agent_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Aggregate and structure results from all agents.
        """
        aggregated = {
            "market_opportunity": None,
            "competitive_position": None,
            "patent_landscape": None,
            "clinical_pathway": None,
            "supply_chain_risk": None,
            "research_evidence": None,
            "internal_alignment": None,
        }
        
        # Extract key insights from each agent
        if "iqvia" in agent_results:
            iqvia_data = agent_results["iqvia"].get("data", {})
            aggregated["market_opportunity"] = {
                "market_size": iqvia_data.get("market_size"),
                "growth_rate": iqvia_data.get("cagr"),
                "competitors": iqvia_data.get("competitors")
            }
        
        if "patents" in agent_results:
            patents_data = agent_results["patents"].get("data", {})
            aggregated["patent_landscape"] = {
                "active_patents": patents_data.get("active_patents"),
                "fto_status": patents_data.get("fto_clear"),
                "expiry_timeline": patents_data.get("expiry_timeline")
            }
        
        if "clinical_trials" in agent_results:
            trials_data = agent_results["clinical_trials"].get("data", {})
            aggregated["clinical_pathway"] = {
                "active_trials": trials_data.get("total_trials"),
                "phase_distribution": trials_data.get("phase_distribution"),
                "timeline": trials_data.get("timeline")
            }
        
        if "exim" in agent_results:
            exim_data = agent_results["exim"].get("data", {})
            aggregated["supply_chain_risk"] = {
                "api_sources": exim_data.get("import_sources"),
                "concentration": exim_data.get("supply_concentration"),
                "risk_level": exim_data.get("risk_level")
            }
        
        if "web_intelligence" in agent_results:
            web_data = agent_results["web_intelligence"].get("data", {})
            aggregated["research_evidence"] = {
                "guidelines": web_data.get("guidelines"),
                "publications": web_data.get("publications"),
                "latest_trends": web_data.get("latest_trends")
            }
        
        if "internal_knowledge" in agent_results:
            internal_data = agent_results["internal_knowledge"].get("data", {})
            aggregated["internal_alignment"] = {
                "alignment_score": internal_data.get("alignment_score"),
                "related_programs": internal_data.get("related_programs")
            }
        
        return aggregated
    
    def _generate_synthesis(self, aggregated: Dict[str, Any], query: str, viability_score: Dict[str, Any]) -> Dict[str, Any]:
        """
        STEP 7: Synthesis & Strategic Insights
        
        Generate natural language synthesis from aggregated data + MVS score.
        Creates a clear, confident narrative for decision-makers.
        """
        summary_parts = []
        key_points = []
        
        # Lead with viability score
        mvs_total = viability_score.get("total_score", 0)
        recommendation = viability_score.get("recommendation", "Further Analysis Required")
        
        summary_parts.append(
            f"Based on comprehensive agentic AI analysis, this opportunity scores {mvs_total}/100 "
            f"on the Molecule Viability Index and is classified as '{recommendation}'. "
        )
        
        # Highlight strengths
        strengths = viability_score.get("strengths", [])
        if strengths:
            strength_names = [s.replace("_", " ").title() for s in strengths]
            key_points.append(f"✓ Strong performance in: {', '.join(strength_names)}")
        
        # Build summary from aggregated data
        if aggregated.get("market_opportunity"):
            mo = aggregated["market_opportunity"]
            if mo.get("market_size"):
                summary_parts.append(
                    f"The market opportunity is substantial at ${mo['market_size']}B with "
                    f"{mo.get('growth_rate', 'robust')} growth potential. "
                )
            if mo.get("competitors"):
                key_points.append(f"Competitive landscape includes {len(mo['competitors'])} major players")
        
        if aggregated.get("patent_landscape"):
            pl = aggregated["patent_landscape"]
            if pl.get("fto_status"):
                key_points.append("✓ Freedom-to-operate confirmed with no blocking patents")
            if pl.get("active_patents"):
                key_points.append(f"IP protection secured by {pl['active_patents']} active patents")
        
        if aggregated.get("clinical_pathway"):
            cp = aggregated["clinical_pathway"]
            if cp.get("active_trials"):
                key_points.append(f"✓ Clinical validation: {cp['active_trials']} active trials in progress")
        
        if aggregated.get("supply_chain_risk"):
            scr = aggregated["supply_chain_risk"]
            risk_level = scr.get("risk_level", "").lower()
            if risk_level == "low":
                key_points.append("✓ Supply chain risk assessed as LOW")
            elif risk_level == "high":
                key_points.append("⚠ Supply chain risk flagged as HIGH - mitigation required")
        
        if aggregated.get("research_evidence"):
            re = aggregated["research_evidence"]
            if re.get("publications"):
                key_points.append(f"Scientific evidence: {re['publications']} peer-reviewed publications")
        
        # Flag weaknesses
        weaknesses = viability_score.get("weaknesses", [])
        if weaknesses:
            weakness_names = [w.replace("_", " ").title() for w in weaknesses]
            key_points.append(f"⚠ Areas requiring attention: {', '.join(weakness_names)}")
        
        # Add defaults if needed
        if not key_points:
            key_points = [
                "Comprehensive multi-agent analysis completed",
                "Data synthesized from 7+ specialized intelligence agents",
                "Quantitative viability scoring applied"
            ]
        
        # Strategic implications based on score
        if mvs_total >= 75:
            implications = (
                "This opportunity represents a HIGH PRIORITY target for investment. "
                "The combination of strong market fundamentals, clear IP positioning, and clinical validation "
                "creates a compelling case for immediate action. Recommend fast-tracking into development pipeline."
            )
        elif mvs_total >= 60:
            implications = (
                "This opportunity shows STRONG POTENTIAL with manageable risks. "
                "Key success factors are in place, though some dimensions require further optimization. "
                "Recommend detailed due diligence and contingency planning for identified weaknesses."
            )
        elif mvs_total >= 45:
            implications = (
                "This opportunity presents MODERATE POTENTIAL requiring careful evaluation. "
                "While some attractive elements exist, significant risks or gaps have been identified. "
                "Recommend targeted risk mitigation before major resource commitment."
            )
        else:
            implications = (
                "Based on current analysis, this opportunity carries ELEVATED RISK. "
                "Multiple critical factors show concerning metrics that could impact success probability. "
                "Recommend exploring alternative opportunities or substantial de-risking efforts."
            )
        
        # Next steps tailored to score
        if mvs_total >= 65:
            next_steps = [
                "Initiate formal business case development",
                "Engage regulatory affairs for pathway assessment",
                "Conduct detailed competitive intelligence",
                "Develop go-to-market strategy and financial projections",
                "Secure executive sponsorship for program launch"
            ]
        else:
            next_steps = [
                "Address identified weaknesses through targeted research",
                "Conduct deeper due diligence on risk areas",
                "Evaluate alternative approaches or indications",
                "Benchmark against other portfolio opportunities",
                "Re-assess viability after risk mitigation"
            ]
        
        return {
            "summary": " ".join(summary_parts),
            "key_points": key_points,
            "implications": implications,
            "next_steps": next_steps,
            "confidence_level": viability_score.get("confidence_level", "Medium")
        }
