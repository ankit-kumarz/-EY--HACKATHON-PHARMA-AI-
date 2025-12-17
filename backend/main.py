"""
AI-Powered Pharmaceutical Research Co-Pilot
Backend Entry Point

This is the main FastAPI application that orchestrates the agentic AI system.
"""

import os
import json
import logging
from datetime import datetime
from typing import Optional
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from services.orchestrator import MasterOrchestrator
from models.schemas import QueryRequest, QueryResponse, AgentOutput
from models.auth import User
from routes.auth import router as auth_router, get_current_user

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="AI Pharmaceutical Research Co-Pilot",
    version="1.0.0",
    description="Production-grade agentic AI platform for pharmaceutical research acceleration"
)

# CORS middleware for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize SQLite database
from database import init_db, seed_demo_users, get_db
from services.chat_store_db import ChatStore
from services.feedback_service_db import FeedbackService

# Include auth routes
app.include_router(auth_router)

# Initialize master orchestrator
orchestrator = MasterOrchestrator()

# Initialize feedback service
feedback_service = FeedbackService()

# In-memory storage for reports (temporary)
reports_storage = {}


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    logger.info("🚀 AI Pharmaceutical Research Co-Pilot starting...")
    
    # Initialize database
    init_db()
    seed_demo_users()
    
    logger.info("✓ SQLite database initialized")
    logger.info("✓ Master Orchestrator initialized")
    logger.info("✓ Mock data services loaded")
    logger.info("✓ Agent framework ready")


@app.get("/")
async def root():
    """Health check and API info"""
    return {
        "name": "AI Pharmaceutical Research Co-Pilot",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "query": "POST /query",
            "chat_history": "GET /chat/history",
            "save_chat": "POST /chat/save",
            "download_report": "GET /report/download/{report_id}",
            "agents_status": "GET /agents/status"
        }
    }


@app.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Main orchestration endpoint (protected - requires authentication).
    
    Accepts a pharmaceutical research query and orchestrates multiple agents
    to provide comprehensive analysis.
    
    Args:
        request: QueryRequest with query text, context, and options
        current_user: Authenticated user (injected via dependency)
        
    Returns:
        QueryResponse with agent outputs and synthesis
    """
    query_id = str(uuid4())
    logger.info(f"🔍 Processing query [{query_id}] for user {current_user.email}: {request.query[:100]}...")
    
    try:
        # Route to orchestrator
        result = await orchestrator.process(
            query=request.query,
            country=request.country,
            molecule=request.molecule,
            indication=request.indication,
            chat_history=request.chat_history
        )
        
        # Build response
        response = QueryResponse(
            query_id=query_id,
            query=request.query,
            timestamp=datetime.utcnow().isoformat(),
            status="completed",
            synthesis=result["synthesis"],
            agent_outputs=result["agent_outputs"],
            report_data=result["report_data"]
        )
        
        # Store for history (persistent storage)
        if current_user:
            ChatStore.save_chat(
                db=db,
                user_id=current_user.user_id,
                query_id=query_id,
                query=request.query,
                response=response.dict(),
                title=None
            )
        
        logger.info(f"✓ Query [{query_id}] processed successfully")
        return response
        
    except Exception as e:
        logger.error(f"✗ Query processing failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/chat/history")
async def get_chat_history(
    limit: int = 20,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieve chat history for authenticated user"""
    chats = ChatStore.get_user_history(db, current_user.user_id, limit)
    return {
        "count": len(chats),
        "chats": chats
    }


@app.post("/chat/save")
async def save_chat(
    chat_id: str,
    title: str = "Untitled Research",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save a chat with custom title for authenticated user"""
    chat = ChatStore.get_chat(db, current_user.user_id, chat_id)
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    
    ChatStore.save_chat(
        db=db,
        user_id=current_user.user_id,
        query_id=chat_id,
        query=chat["query"],
        response=chat["response"],
        title=title
    )
    
    return {"status": "saved", "chat_id": chat_id, "title": title}


@app.get("/report/download/{report_id}")
async def download_report(report_id: str):
    """
    Download generated report as markdown or JSON.
    (In production, this would generate actual PDF)
    """
    if report_id not in reports_storage:
        raise HTTPException(status_code=404, detail="Report not found")
    
    report = reports_storage[report_id]
    
    # Return as JSON (could be extended to PDF)
    return FileResponse(
        path=report["path"],
        media_type="application/json",
        filename=f"innovation_story_{report_id}.json"
    )


@app.get("/agents/status")
async def get_agents_status():
    """Debug endpoint: Check agent status and capabilities"""
    return {
        "agents": {
            "master_orchestrator": "active",
            "iqvia_insights": "active",
            "exim_trends": "active",
            "patent_landscape": "active",
            "clinical_trials": "active",
            "internal_knowledge": "active",
            "web_intelligence": "active",
            "report_generator": "active"
        },
        "capabilities": {
            "parallel_execution": True,
            "streaming_support": True,
            "caching": True,
            "vector_search": True
        },
        "mock_data_services": {
            "iqvia_api": "loaded",
            "patent_db": "loaded",
            "clinical_trials_api": "loaded",
            "exim_service": "loaded",
            "web_search": "mocked",
            "internal_knowledge_base": "loaded"
        }
    }


@app.post("/debug/agents/{agent_name}")
async def debug_agent(agent_name: str, query: str):
    """Debug endpoint: Test individual agent in isolation"""
    return {
        "agent": agent_name,
        "query": query,
        "status": "debug_mode",
        "message": "Individual agent testing - see logs for details"
    }

# ============================================
# FEEDBACK & LEARNING LOOP
# ============================================

from services.feedback_service import FeedbackService

feedback_service = FeedbackService()


class FeedbackRequest(BaseModel):
    query_id: str
    feedback_type: str = Field(..., description="One of: refined, downloaded, abandoned, rated, saved")
    details: Optional[dict] = None


@app.post("/feedback")
async def submit_feedback(request: FeedbackRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Record user feedback for continuous improvement.
    
    Supports feedback types:
    - refined: User asked follow-up question
    - downloaded: User downloaded report
    - abandoned: User left without action
    - rated: Explicit rating provided
    - saved: User saved analysis
    """
    result = feedback_service.record_feedback(
        db=db,
        query_id=request.query_id,
        feedback_type=request.feedback_type,
        user_id=current_user.user_id,
        details=request.details
    )
    return result


@app.get("/feedback/stats")
async def get_feedback_stats(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Get feedback statistics for system monitoring.
    """
    return feedback_service.get_feedback_stats(db)


# ============================================
# ANALYTICS DASHBOARD
# ============================================
@app.get("/dashboard/analytics")
async def get_analytics_data(current_user: User = Depends(get_current_user)):
    """
    Get aggregated analytics dashboard data (protected endpoint).
    
    Returns KPIs, charts, pipeline, and geography data for the analytics tab.
    """
    return {
        "user_id": current_user.user_id,
        "timestamp": datetime.utcnow().isoformat(),
        "kpis": {
            "market_opportunity": {
                "tam": 187.2,  # Total Addressable Market in billions
                "cagr": 8.1,
                "unit": "USD Billions",
                "trend": "up"
            },
            "patent_landscape": {
                "active_patents": 18,
                "expiring_soon": 3,
                "fto_risk": "moderate",
                "unit": "count"
            },
            "clinical_pipeline": {
                "total_trials": 142,
                "phase_ii": 45,
                "phase_iii": 38,
                "phase_iv": 59,
                "unit": "trials"
            },
            "supply_risk": {
                "exim_dependency": 67,
                "concentration_index": 0.72,
                "risk_level": "moderate",
                "unit": "percent"
            }
        },
        "market_growth_chart": {
            "labels": ["2019", "2020", "2021", "2022", "2023", "2024", "2025F"],
            "current_indication": [142, 153, 165, 178, 187, 198, 210],
            "repurposed_indication": [45, 52, 61, 72, 85, 98, 112],
            "unit": "USD Billions"
        },
        "patent_landscape_chart": {
            "fto_clear": 12,
            "moderate_risk": 4,
            "high_risk": 2,
            "unit": "patents"
        },
        "clinical_pipeline_chart": {
            "phases": ["Phase I", "Phase II", "Phase III", "Phase IV"],
            "counts": [22, 45, 38, 59],
            "unit": "trials"
        },
        "geography_market": {
            "countries": ["USA", "Europe", "Japan", "China", "India"],
            "market_size": [85.2, 52.3, 28.5, 14.2, 7.0],
            "unit": "USD Billions"
        },
        "exim_dependency": {
            "countries": ["China", "India", "Europe", "USA"],
            "import_percentage": [42, 35, 18, 5],
            "unit": "percent"
        },
        "insights": [
            {
                "agent": "IQVIA Intelligence",
                "insight": "Market growth driven by 3 key competitors entering space in 2024",
                "confidence": 0.92
            },
            {
                "agent": "Patent Landscape",
                "insight": "2 patents expiring in Q3 2025 present FTO opportunity",
                "confidence": 0.98
            },
            {
                "agent": "Clinical Trials",
                "insight": "Phase III trials show 34% improvement vs current standard",
                "confidence": 0.85
            },
            {
                "agent": "EXIM Supply Chain",
                "insight": "High import dependency from China increases geopolitical risk",
                "confidence": 0.88
            }
        ],
        "innovation_story": {
            "title": "Market Entry Strategy for Indication X",
            "sections": ["Executive Summary", "Market Analysis", "Competitive Position", "Regulatory Path", "Supply Chain", "Risk Assessment"],
            "status": "ready_for_download"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
