"""
Mock data services for pharmaceutical research

These services simulate real APIs (IQVIA, Patents, Clinical Trials, etc.)
with realistic pharmaceutical data.
"""

import json
import random
from typing import List, Dict, Any
from datetime import datetime, timedelta


class IQVIAService:
    """Mock IQVIA market intelligence API"""
    
    MARKETS = {
        "diabetes": {
            "global": {"size": 95.5, "cagr": 5.2},
            "india": {"size": 8.3, "cagr": 7.1},
            "usa": {"size": 42.1, "cagr": 4.3},
        },
        "oncology": {
            "global": {"size": 187.2, "cagr": 8.1},
            "india": {"size": 4.2, "cagr": 10.3},
            "usa": {"size": 92.3, "cagr": 6.8},
        },
        "cardiovascular": {
            "global": {"size": 142.3, "cagr": 3.2},
            "india": {"size": 5.1, "cagr": 5.2},
            "usa": {"size": 68.9, "cagr": 2.1},
        },
        "respiratory": {
            "global": {"size": 65.4, "cagr": 4.1},
            "india": {"size": 2.3, "cagr": 6.5},
            "usa": {"size": 31.2, "cagr": 3.8},
        },
        "infectious_disease": {
            "global": {"size": 89.2, "cagr": 6.3},
            "india": {"size": 3.4, "cagr": 8.2},
            "usa": {"size": 41.5, "cagr": 5.1},
        }
    }
    
    COMPETITORS = {
        "diabetes": ["Roche", "Novo Nordisk", "Sanofi", "Eli Lilly", "Merck"],
        "oncology": ["Roche", "Merck", "Bristol Myers Squibb", "AstraZeneca", "Novartis"],
        "cardiovascular": ["Pfizer", "Novartis", "AstraZeneca", "Johnson & Johnson"],
        "respiratory": ["GSK", "AstraZeneca", "Roche", "Boehringer Ingelheim"],
        "infectious_disease": ["Gilead", "ViiV Healthcare", "Roche", "Abbott"],
    }
    
    @staticmethod
    def get_market_size(indication: str, country: str = "global") -> Dict[str, Any]:
        """Get market size and CAGR"""
        indication = indication.lower().replace(" ", "_")
        
        if indication not in IQVIAService.MARKETS:
            # Generate plausible default
            return {
                "market_size_usd_billion": random.uniform(5, 150),
                "cagr_percent": random.uniform(2, 12),
                "year_current": datetime.now().year,
                "currency": "USD"
            }
        
        market = IQVIAService.MARKETS[indication].get(
            country.lower(), 
            IQVIAService.MARKETS[indication]["global"]
        )
        
        return {
            "market_size_usd_billion": market["size"],
            "cagr_percent": market["cagr"],
            "year_current": datetime.now().year,
            "currency": "USD",
            "forecast_period": "2024-2030"
        }
    
    @staticmethod
    def get_competitors(indication: str, country: str = "global") -> Dict[str, Any]:
        """Get competitive landscape"""
        indication = indication.lower().replace(" ", "_")
        
        competitors = IQVIAService.COMPETITORS.get(
            indication,
            ["Company A", "Company B", "Company C", "Company D"]
        )
        
        return {
            "indication": indication,
            "country": country,
            "top_competitors": competitors[:5],
            "market_concentration": {
                "top_3_market_share": f"{random.uniform(35, 65):.1f}%",
                "hhi_index": random.randint(1200, 2500)
            },
            "therapy_dynamics": random.choice([
                "Small molecules dominating but biologics growing",
                "Shift towards combination therapies",
                "Emerging biosimilar competition",
                "First-in-class opportunities limited"
            ])
        }
    
    @staticmethod
    def get_therapy_landscape(indication: str) -> Dict[str, Any]:
        """Get therapy type distribution"""
        return {
            "indication": indication,
            "therapy_types": {
                "small_molecules": {"market_share": "45%", "count": 28},
                "biologics": {"market_share": "38%", "count": 12},
                "biosimilars": {"market_share": "12%", "count": 8},
                "combination_therapies": {"market_share": "5%", "count": 3}
            },
            "innovation_areas": [
                "Gene therapy approaches",
                "Personalized medicine/companion diagnostics",
                "Combination regimens",
                "Next-generation biologics"
            ]
        }


class PatentService:
    """Mock USPTO patent database"""
    
    @staticmethod
    def search_patents(compound: str, indication: str) -> Dict[str, Any]:
        """Search for relevant patents"""
        return {
            "query": f"{compound} + {indication}",
            "total_patents_found": random.randint(5, 50),
            "active_patents": random.randint(3, 25),
            "patents": [
                {
                    "patent_id": f"US{7000000 + i}",
                    "title": f"Method of treating {indication} with {compound}",
                    "assignee": random.choice(["Company A", "Company B", "University X"]),
                    "filing_date": (datetime.now() - timedelta(days=365*n)).strftime("%Y-%m-%d"),
                    "expiry_date": (datetime.now() + timedelta(days=365*10)).strftime("%Y-%m-%d"),
                    "status": "active"
                }
                for i, n in enumerate(range(1, random.randint(4, 10)))
            ]
        }
    
    @staticmethod
    def get_fto_status(compound: str) -> Dict[str, Any]:
        """Freedom-to-operate analysis"""
        return {
            "compound": compound,
            "fto_clear": random.choice([True, True, True, False]),  # 75% clear
            "blocking_patents": [],
            "risk_score": random.choice(["LOW", "MEDIUM", "HIGH"]),
            "recommendations": [
                "Monitor patent landscape quarterly",
                "Consider design-around strategies",
                "Evaluate licensing opportunities"
            ]
        }


class ClinicalTrialsService:
    """Mock ClinicalTrials.gov API"""
    
    @staticmethod
    def search_trials(indication: str, status: str = "recruiting") -> Dict[str, Any]:
        """Search active clinical trials"""
        phase_dist = {
            "phase_1": random.randint(10, 50),
            "phase_2": random.randint(40, 150),
            "phase_3": random.randint(50, 200),
            "phase_4": random.randint(20, 100)
        }
        
        return {
            "indication": indication,
            "status_filter": status,
            "total_trials": sum(phase_dist.values()),
            "phase_distribution": phase_dist,
            "recruiting_trials": random.randint(int(sum(phase_dist.values()) * 0.4), 
                                                 int(sum(phase_dist.values()) * 0.6)),
            "trials": [
                {
                    "nct_id": f"NCT{random.randint(10000000, 99999999)}",
                    "title": f"Trial of {random.choice(['Drug A', 'Drug B', 'Combination'])} in {indication}",
                    "phase": random.choice(["Phase 1", "Phase 2", "Phase 3"]),
                    "sponsor": random.choice(["Pharma Corp A", "University Hospital", "Biotech X"]),
                    "status": "Recruiting",
                    "enrollment": random.randint(50, 500),
                    "start_date": (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d"),
                }
                for _ in range(min(10, sum(phase_dist.values())))
            ]
        }
    
    @staticmethod
    def get_pipeline_analysis(indication: str) -> Dict[str, Any]:
        """Get clinical pipeline summary"""
        return {
            "indication": indication,
            "total_in_pipeline": random.randint(50, 300),
            "avg_development_time": "5-7 years",
            "success_rates": {
                "phase_1_to_2": "30%",
                "phase_2_to_3": "25%",
                "phase_3_to_approval": "68%"
            },
            "top_sponsors": [
                {"name": "Company A", "trials": random.randint(5, 20)},
                {"name": "Company B", "trials": random.randint(5, 20)},
                {"name": "Company C", "trials": random.randint(3, 15)},
            ]
        }


class EXIMService:
    """Mock EXIM import-export data service"""
    
    @staticmethod
    def get_api_import_trends(country: str, ingredient: str) -> Dict[str, Any]:
        """Get API import data by source country"""
        return {
            "country": country,
            "ingredient": ingredient,
            "import_sources": {
                "China": random.uniform(20, 50),
                "India": random.uniform(20, 50),
                "Europe": random.uniform(5, 25),
                "USA": random.uniform(5, 20),
                "Others": random.uniform(5, 20)
            },
            "trend": random.choice(["increasing", "stable", "decreasing"]),
            "supply_concentration_index": random.uniform(1500, 2800),
            "note": "High concentration in China and India poses supply risk"
        }
    
    @staticmethod
    def get_formulation_export_data(product: str, region: str) -> Dict[str, Any]:
        """Get formulation export volumes"""
        return {
            "product": product,
            "region": region,
            "export_volume_mt": random.randint(100, 5000),
            "value_usd_million": random.uniform(5, 100),
            "year": datetime.now().year,
            "growth_rate": f"{random.uniform(-5, 15):.1f}%"
        }
    
    @staticmethod
    def analyze_supply_chain_risk(ingredient: str) -> Dict[str, Any]:
        """Supply chain risk assessment"""
        return {
            "ingredient": ingredient,
            "risk_level": random.choice(["LOW", "MEDIUM", "HIGH"]),
            "concentration_risk": "HIGH" if random.random() > 0.5 else "MEDIUM",
            "geopolitical_risk": random.choice(["LOW", "MEDIUM", "HIGH"]),
            "alternative_sources": random.randint(1, 5),
            "recommendations": [
                "Diversify supplier base",
                "Maintain safety stock (3-6 months)",
                "Monitor geopolitical developments"
            ]
        }


class WebIntelligenceService:
    """Mock web search and guideline service"""
    
    @staticmethod
    def search_guidelines(disease: str) -> Dict[str, Any]:
        """Search regulatory guidelines"""
        return {
            "disease": disease,
            "guidelines_found": random.randint(5, 15),
            "guidelines": [
                {"source": "FDA", "title": f"Guidance on {disease} treatment", "year": 2024},
                {"source": "EMA", "title": f"Clinical guideline for {disease}", "year": 2023},
                {"source": "WHO", "title": f"Treatment guidelines for {disease}", "year": 2022},
            ],
            "latest_update": (datetime.now() - timedelta(days=random.randint(30, 365))).strftime("%Y-%m-%d")
        }
    
    @staticmethod
    def search_publications(query: str, top_k: int = 10) -> Dict[str, Any]:
        """Search scientific literature"""
        return {
            "query": query,
            "total_publications_found": random.randint(100, 5000),
            "publications_returned": min(top_k, random.randint(5, top_k)),
            "publications": [
                {
                    "title": f"Study on {query.split()[0]} - {chr(65 + i)}",
                    "authors": f"Author A, Author B, Author C",
                    "journal": random.choice(["Nature Medicine", "Lancet", "JAMA", "Science Translational Medicine"]),
                    "year": 2024 - random.randint(0, 5),
                    "citations": random.randint(0, 500),
                    "impact_factor": round(random.uniform(3, 40), 1)
                }
                for i in range(min(top_k, 5))
            ],
            "trending": ["Combination therapy approach", "Biomarker-driven selection"]
        }
    
    @staticmethod
    def search_news(disease: str, period_days: int = 90) -> Dict[str, Any]:
        """Search news and industry updates"""
        return {
            "disease": disease,
            "period_days": period_days,
            "news_articles": [
                {
                    "title": f"New breakthrough in {disease} treatment announced",
                    "source": random.choice(["Reuters", "BioPharma Dive", "Endpoints News"]),
                    "date": (datetime.now() - timedelta(days=random.randint(1, period_days))).strftime("%Y-%m-%d"),
                    "relevance": random.uniform(0.7, 1.0)
                }
                for _ in range(random.randint(3, 8))
            ],
            "regulatory_updates": random.randint(1, 5),
            "competitor_activities": random.randint(2, 6)
        }


class InternalKnowledgeService:
    """Mock internal document knowledge base with vector search"""
    
    @staticmethod
    def search_documents(query: str, top_k: int = 5) -> Dict[str, Any]:
        """Search internal documents"""
        return {
            "query": query,
            "documents_found": random.randint(3, 15),
            "documents": [
                {
                    "doc_id": f"internal_{i}",
                    "title": f"Internal Research Report: {query.split()[0]}",
                    "type": random.choice(["Strategy Deck", "R&D Brief", "Market Analysis", "Patent Assessment"]),
                    "relevance_score": round(random.uniform(0.7, 0.99), 2),
                    "last_updated": (datetime.now() - timedelta(days=random.randint(30, 365))).strftime("%Y-%m-%d"),
                    "summary": f"Key insights on {query} from internal databases..."
                }
                for i in range(min(top_k, random.randint(2, 5)))
            ]
        }
    
    @staticmethod
    def get_strategic_alignment(molecule: str, indication: str) -> Dict[str, Any]:
        """Check alignment with company strategy"""
        return {
            "molecule": molecule,
            "indication": indication,
            "alignment_score": random.uniform(0.6, 0.95),
            "ongoing_programs": random.randint(1, 8),
            "related_programs": [
                f"Program: {molecule} in related indication",
                "Formulation development initiative",
                "Biomarker research program"
            ],
            "strategic_fit": random.choice([
                "Strong fit with oncology strategy",
                "Aligned with rare disease focus",
                "Supports geographic expansion"
            ])
        }


# Initialize all services
iqvia_service = IQVIAService()
patent_service = PatentService()
clinical_trials_service = ClinicalTrialsService()
exim_service = EXIMService()
web_intelligence_service = WebIntelligenceService()
internal_knowledge_service = InternalKnowledgeService()
