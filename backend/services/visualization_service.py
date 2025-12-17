"""
Data Visualization Service

Generates chart data for frontend visualization.
Returns Chart.js compatible data structures.
"""

import logging
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class VisualizationService:
    """
    Creates visualization data structures for:
    - Market size & CAGR trends
    - Clinical trial phase distribution
    - Patent expiry timeline
    - Viability score breakdown
    - Supply chain dependency
    """
    
    @staticmethod
    def generate_market_chart(market_data: Optional[Dict]) -> Dict[str, Any]:
        """
        Generate market size and growth chart data.
        
        Returns Chart.js compatible line/bar chart config.
        """
        if not market_data:
            return {"type": "bar", "data": {}, "message": "No market data available"}
        
        market_size = market_data.get("market_size", "5")
        if isinstance(market_size, str):
            market_size = float(market_size.replace("B", "").replace("$", ""))
        
        # Project 5-year growth
        cagr_str = market_data.get("growth_rate", "8%")
        cagr = 8.0  # default
        if isinstance(cagr_str, str) and "%" in cagr_str:
            cagr = float(cagr_str.replace("%", "").split()[0])
        
        years = ["2024", "2025", "2026", "2027", "2028"]
        projections = [market_size]
        for i in range(1, 5):
            projections.append(projections[-1] * (1 + cagr / 100))
        
        return {
            "type": "line",
            "title": "Market Size Projection",
            "data": {
                "labels": years,
                "datasets": [{
                    "label": "Market Size ($B)",
                    "data": [round(p, 2) for p in projections],
                    "borderColor": "rgb(59, 130, 246)",
                    "backgroundColor": "rgba(59, 130, 246, 0.1)",
                    "tension": 0.3
                }]
            },
            "options": {
                "responsive": True,
                "plugins": {
                    "legend": {"display": True},
                    "title": {"display": True, "text": f"Projected CAGR: {cagr}%"}
                },
                "scales": {
                    "y": {"beginAtZero": True, "title": {"display": True, "text": "Billion USD"}}
                }
            }
        }
    
    @staticmethod
    def generate_clinical_trials_chart(clinical_data: Optional[Dict]) -> Dict[str, Any]:
        """
        Generate clinical trial phase distribution chart.
        
        Returns Chart.js compatible pie/doughnut chart config.
        """
        if not clinical_data or not clinical_data.get("phase_distribution"):
            return {"type": "doughnut", "data": {}, "message": "No clinical trial data available"}
        
        phase_dist = clinical_data["phase_distribution"]
        
        return {
            "type": "doughnut",
            "title": "Clinical Trial Phase Distribution",
            "data": {
                "labels": list(phase_dist.keys()),
                "datasets": [{
                    "label": "Number of Trials",
                    "data": list(phase_dist.values()),
                    "backgroundColor": [
                        "rgba(59, 130, 246, 0.8)",   # Phase 1
                        "rgba(16, 185, 129, 0.8)",   # Phase 2
                        "rgba(245, 158, 11, 0.8)",   # Phase 3
                        "rgba(139, 92, 246, 0.8)"    # Phase 4
                    ],
                    "borderWidth": 2
                }]
            },
            "options": {
                "responsive": True,
                "plugins": {
                    "legend": {"position": "right"},
                    "title": {"display": True, "text": f"Total: {clinical_data.get('active_trials', 0)} Active Trials"}
                }
            }
        }
    
    @staticmethod
    def generate_patent_timeline_chart(patent_data: Optional[Dict]) -> Dict[str, Any]:
        """
        Generate patent expiry timeline chart.
        
        Returns Chart.js compatible bar chart config.
        """
        if not patent_data:
            return {"type": "bar", "data": {}, "message": "No patent data available"}
        
        # Mock patent expiry data
        years = ["2024", "2025", "2026", "2027", "2028", "2029+"]
        expiring_patents = [2, 1, 3, 0, 1, 5]  # Mock data
        
        return {
            "type": "bar",
            "title": "Patent Expiry Timeline",
            "data": {
                "labels": years,
                "datasets": [{
                    "label": "Patents Expiring",
                    "data": expiring_patents,
                    "backgroundColor": "rgba(139, 92, 246, 0.7)",
                    "borderColor": "rgb(139, 92, 246)",
                    "borderWidth": 1
                }]
            },
            "options": {
                "responsive": True,
                "plugins": {
                    "legend": {"display": False},
                    "title": {"display": True, "text": f"Total Active: {patent_data.get('active_patents', 0)} Patents"}
                },
                "scales": {
                    "y": {"beginAtZero": True, "ticks": {"stepSize": 1}, "title": {"display": True, "text": "Count"}}
                }
            }
        }
    
    @staticmethod
    def generate_viability_score_chart(viability_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate viability score breakdown radar/bar chart.
        
        Returns Chart.js compatible radar chart config.
        """
        if not viability_data or not viability_data.get("breakdown"):
            return {"type": "radar", "data": {}, "message": "No viability score data available"}
        
        breakdown = viability_data["breakdown"]
        weights = viability_data.get("weights", {})
        
        labels = [k.replace("_", " ").title() for k in breakdown.keys()]
        scores = list(breakdown.values())
        
        return {
            "type": "radar",
            "title": "Molecule Viability Score Breakdown",
            "data": {
                "labels": labels,
                "datasets": [{
                    "label": "Score (0-100)",
                    "data": scores,
                    "fill": True,
                    "backgroundColor": "rgba(59, 130, 246, 0.2)",
                    "borderColor": "rgb(59, 130, 246)",
                    "pointBackgroundColor": "rgb(59, 130, 246)",
                    "pointBorderColor": "#fff",
                    "pointHoverBackgroundColor": "#fff",
                    "pointHoverBorderColor": "rgb(59, 130, 246)"
                }]
            },
            "options": {
                "responsive": True,
                "plugins": {
                    "legend": {"display": False},
                    "title": {
                        "display": True,
                        "text": f"Overall MVS: {viability_data.get('total_score', 0)}/100 - {viability_data.get('recommendation', '')}"
                    }
                },
                "scales": {
                    "r": {
                        "beginAtZero": True,
                        "max": 100,
                        "ticks": {"stepSize": 20}
                    }
                }
            }
        }
    
    @staticmethod
    def generate_supply_chain_chart(supply_data: Optional[Dict]) -> Dict[str, Any]:
        """
        Generate supply chain dependency/risk chart.
        
        Returns Chart.js compatible horizontal bar chart config.
        """
        if not supply_data:
            return {"type": "bar", "data": {}, "message": "No supply chain data available"}
        
        # Mock regional dependency data
        regions = ["India", "China", "Europe", "USA", "Others"]
        dependency = [45, 30, 15, 5, 5]  # Mock percentages
        
        return {
            "type": "horizontalBar",
            "title": "API Source Dependency",
            "data": {
                "labels": regions,
                "datasets": [{
                    "label": "Dependency (%)",
                    "data": dependency,
                    "backgroundColor": [
                        "rgba(245, 158, 11, 0.7)",
                        "rgba(239, 68, 68, 0.7)",
                        "rgba(16, 185, 129, 0.7)",
                        "rgba(59, 130, 246, 0.7)",
                        "rgba(156, 163, 175, 0.7)"
                    ],
                    "borderWidth": 1
                }]
            },
            "options": {
                "indexAxis": "y",
                "responsive": True,
                "plugins": {
                    "legend": {"display": False},
                    "title": {"display": True, "text": f"Risk Level: {supply_data.get('risk_level', 'Unknown')}"}
                },
                "scales": {
                    "x": {"beginAtZero": True, "max": 100, "title": {"display": True, "text": "Percentage"}}
                }
            }
        }
    
    @staticmethod
    def generate_all_charts(agent_results: Dict[str, Any], viability_score: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate all available charts from agent results.
        
        Returns dict of chart configurations ready for frontend rendering.
        """
        charts = {}
        
        # Market chart
        if "iqvia" in agent_results:
            iqvia_data = agent_results["iqvia"].get("data", {})
            charts["market"] = VisualizationService.generate_market_chart(iqvia_data)
        
        # Clinical trials chart
        if "clinical_trials" in agent_results:
            clinical_data = agent_results["clinical_trials"].get("data", {})
            charts["clinical_trials"] = VisualizationService.generate_clinical_trials_chart(clinical_data)
        
        # Patent timeline chart
        if "patents" in agent_results:
            patent_data = agent_results["patents"].get("data", {})
            charts["patents"] = VisualizationService.generate_patent_timeline_chart(patent_data)
        
        # Viability score chart
        if viability_score:
            charts["viability"] = VisualizationService.generate_viability_score_chart(viability_score)
        
        # Supply chain chart
        if "exim" in agent_results:
            supply_data = agent_results["exim"].get("data", {})
            charts["supply_chain"] = VisualizationService.generate_supply_chain_chart(supply_data)
        
        logger.info(f"✓ Generated {len(charts)} visualization charts")
        
        return charts
