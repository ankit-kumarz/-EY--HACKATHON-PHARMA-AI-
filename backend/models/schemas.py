"""
Pydantic schemas for API contracts
"""

from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    """Request model for /query endpoint"""
    query: str = Field(..., description="User's research query")
    country: Optional[str] = Field("Global", description="Target country for analysis")
    molecule: Optional[str] = Field(None, description="Drug molecule/compound of interest")
    indication: Optional[str] = Field(None, description="Medical indication/disease")
    chat_history: Optional[List[Dict[str, Any]]] = Field(
        default_factory=list,
        description="Previous messages in conversation"
    )


class AgentOutput(BaseModel):
    """Output from a single agent"""
    agent_name: str
    status: str = "completed"  # completed, error, pending
    data: Dict[str, Any]
    execution_time_ms: Optional[int] = None
    error: Optional[str] = None


class SynthesisResult(BaseModel):
    """Master agent synthesis"""
    summary: str
    key_points: List[str]
    implications: str
    next_steps: Optional[List[str]] = None


class ReportData(BaseModel):
    """Innovation story report structure"""
    title: str
    executive_summary: str
    sections: Dict[str, Any]
    risk_assessment: Dict[str, Any]
    strategic_recommendation: str
    download_url: Optional[str] = None


class QueryResponse(BaseModel):
    """Response model for /query endpoint"""
    query_id: str
    query: str
    timestamp: str
    status: str = "completed"  # completed, processing, error
    synthesis: SynthesisResult
    agent_outputs: Dict[str, AgentOutput]
    report_data: ReportData
    
    class Config:
        json_schema_extra = {
            "example": {
                "query_id": "uuid-here",
                "query": "What's the market opportunity for Drug A in Indication B?",
                "timestamp": "2024-01-15T10:30:00",
                "status": "completed",
                "synthesis": {
                    "summary": "Drug A presents strong repurposing opportunity...",
                    "key_points": ["$200M market opportunity", "2 competitors", "Clear IP"],
                    "implications": "Strategic fit for India expansion"
                },
                "agent_outputs": {
                    "iqvia": {"agent_name": "iqvia_insights", "status": "completed", "data": {}}
                },
                "report_data": {
                    "title": "Repurposing Opportunity Analysis",
                    "executive_summary": "...",
                    "sections": {},
                    "risk_assessment": {},
                    "strategic_recommendation": "Proceed with pre-clinical validation",
                    "download_url": "/report/download/uuid"
                }
            }
        }


class ChatMessage(BaseModel):
    """Single chat message"""
    role: str  # "user" or "assistant"
    content: str
    timestamp: str


class ChatSession(BaseModel):
    """Chat session/conversation"""
    session_id: str
    title: str
    messages: List[ChatMessage]
    created_at: str
    updated_at: str
    country: Optional[str] = None
    molecule: Optional[str] = None
    indication: Optional[str] = None
