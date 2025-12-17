# Backend Documentation

## Project Structure

```
backend/
├── main.py                          # FastAPI entry point
├── models/
│   └── schemas.py                   # Pydantic models
├── services/
│   ├── mock_apis.py                 # All mock data services
│   └── orchestrator.py              # Master orchestrator (LangGraph logic)
├── agents/
│   ├── iqvia_agent.py               # Market intelligence agent
│   ├── patent_agent.py              # Patent landscape agent
│   ├── clinical_trials_agent.py      # Clinical trials agent
│   ├── exim_agent.py                # Supply chain agent
│   ├── web_intelligence_agent.py    # Research & guidelines agent
│   ├── internal_knowledge_agent.py  # Internal docs agent
│   └── report_generator_agent.py    # Report generation
├── data/
│   └── reports/                     # Generated reports storage
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## Setup & Installation

### Prerequisites
- Python 3.9+
- pip

### Installation Steps

1. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Run the server**
   ```bash
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

   Server will be available at:
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs (Swagger UI)
   - ReDoc: http://localhost:8000/redoc

## API Endpoints

### 1. Main Query Endpoint
```
POST /query

Request:
{
  "query": "What's the market opportunity for Drug A in Indication B?",
  "country": "India",
  "molecule": "Drug A",
  "indication": "Indication B",
  "chat_history": []
}

Response:
{
  "query_id": "uuid",
  "query": "...",
  "timestamp": "2024-01-15T10:30:00",
  "status": "completed",
  "synthesis": {
    "summary": "...",
    "key_points": [...],
    "implications": "...",
    "next_steps": [...]
  },
  "agent_outputs": {
    "iqvia": {...},
    "patents": {...},
    "clinical_trials": {...},
    "exim": {...},
    "web_intelligence": {...},
    "internal_knowledge": {...}
  },
  "report_data": {
    "title": "...",
    "executive_summary": "...",
    "sections": {...},
    "risk_assessment": {...},
    "strategic_recommendation": "...",
    "download_url": "/report/download/uuid"
  }
}
```

### 2. Chat History
```
GET /chat/history?limit=20

Response:
{
  "count": 5,
  "chats": [
    {
      "query_id": "uuid",
      "query": "...",
      "timestamp": "2024-01-15T10:30:00"
    }
  ]
}
```

### 3. Save Chat
```
POST /chat/save?chat_id=uuid&title="My Research"

Response:
{
  "status": "saved",
  "chat_id": "uuid",
  "title": "My Research"
}
```

### 4. Download Report
```
GET /report/download/{report_id}

Returns JSON report file
```

### 5. Agent Status (Debug)
```
GET /agents/status

Response:
{
  "agents": {...},
  "capabilities": {...},
  "mock_data_services": {...}
}
```

## Architecture Details

### Orchestration Flow

The Master Orchestrator uses a simple state machine:

```
INPUT (User Query)
    ↓
ANALYZE_INTENT (Extract what the user is asking)
    ↓
SELECT_AGENTS (Choose which agents to dispatch)
    ↓
DISPATCH_PARALLEL (Execute agents concurrently)
    ↓
    ├─ IQVIA Agent → Market data
    ├─ Patent Agent → IP status
    ├─ Clinical Agent → Trial data
    ├─ EXIM Agent → Supply chain
    ├─ Web Agent → Research & guidelines
    └─ Internal Agent → Company alignment
    ↓
AGGREGATE_RESULTS (Consolidate all outputs)
    ↓
GENERATE_SYNTHESIS (Create natural language summary)
    ↓
GENERATE_REPORT (Structure innovation story)
    ↓
OUTPUT (Return to frontend)
```

### Agent Responsibilities

| Agent | Purpose | Key Tools |
|-------|---------|-----------|
| **IQVIA** | Market intelligence | Market size, CAGR, competitors, therapy dynamics |
| **Patent** | IP analysis | Patent search, FTO check, expiry timeline |
| **Clinical Trials** | Pipeline analysis | Trial search, phase distribution, sponsor analysis |
| **EXIM** | Supply chain | API import trends, export volumes, risk assessment |
| **Web Intelligence** | Research & evidence | Guidelines, publications, news, RWE |
| **Internal Knowledge** | Company alignment | Document search, strategy fit, capability gaps |
| **Report Generator** | Output generation | Structured innovation story, recommendations |

### Mock Data Services

All services return realistic pharmaceutical data without external API calls:

- **IQVIAService**: Market sizes ($5B-$200B), CAGRs (2-12%), competitor lists
- **PatentService**: Active patents (3-25), FTO status, expiry timelines
- **ClinicalTrialsService**: Active trials (50-300), phase distributions, sponsor data
- **EXIMService**: Import sources (China/India/Europe), supply concentration, risk scores
- **WebIntelligenceService**: Guidelines, publications, news articles, trending topics
- **InternalKnowledgeService**: Internal documents, alignment scores, related programs

## Testing

### Quick Test with cURL

```bash
# Test health check
curl http://localhost:8000/

# Test query endpoint
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the market opportunity for oncology drugs in India?",
    "country": "India",
    "indication": "oncology"
  }'

# Check agent status
curl http://localhost:8000/agents/status

# Get chat history
curl http://localhost:8000/chat/history
```

### Python Client Example

```python
import requests
import json

BASE_URL = "http://localhost:8000"

# Make query
response = requests.post(
    f"{BASE_URL}/query",
    json={
        "query": "Analyze market opportunity for Drug X in diabetes",
        "country": "USA",
        "molecule": "Drug X",
        "indication": "diabetes"
    }
)

result = response.json()

# Access results
print(f"Query ID: {result['query_id']}")
print(f"Market Size: ${result['agent_outputs']['iqvia']['data']['market_size']}B")
print(f"Summary: {result['synthesis']['summary']}")
```

## Performance & Optimization

### Parallel Execution
- All agents execute concurrently using `asyncio`
- Typical response time: 2-5 seconds

### Caching Opportunities (Future)
- Mock data could be cached with TTL
- Report generation could use in-memory cache

### Scalability Considerations
- Replace mock services with real APIs by updating service classes
- Add database for chat history persistence
- Use task queue (Celery) for long-running analyses

## Extension Points

### Adding a New Agent

1. Create `backend/agents/my_agent.py`:
```python
class MyAgent:
    def __init__(self):
        self.name = "my_agent"
    
    async def execute(self, query: str, **kwargs) -> Dict[str, Any]:
        # Implementation
        return {
            "agent_name": self.name,
            "status": "completed",
            "data": {...}
        }
```

2. Add to orchestrator `__init__`:
```python
self.my_agent = MyAgent()
self.agents["my_agent"] = self.my_agent
```

3. Update intent analysis and selection logic

### Integrating Real APIs

Replace mock services in `services/mock_apis.py` with real API clients:

```python
class IQVIAService:
    def get_market_size(self, indication, country):
        # Call real IQVIA API
        response = requests.get(
            "https://iqvia-api.example.com/market-size",
            params={"indication": indication, "country": country}
        )
        return response.json()
```

## Error Handling

- All agents catch exceptions and return error status
- Master orchestrator aggregates errors gracefully
- Frontend displays agent-specific error messages

## Logging

- Structured logging at each step
- Log levels: INFO, ERROR, DEBUG
- Check logs for troubleshooting agent execution

## Production Checklist

- [ ] Replace mock services with real APIs
- [ ] Add authentication (API keys, OAuth)
- [ ] Implement rate limiting
- [ ] Add caching layer (Redis)
- [ ] Deploy to cloud (AWS/Azure/GCP)
- [ ] Set up monitoring and alerting
- [ ] Add comprehensive error handling
- [ ] Performance optimization and load testing
- [ ] Security review and penetration testing
- [ ] Documentation for operations team

## Support & Troubleshooting

**Issue: Agents not returning data**
- Check `http://localhost:8000/agents/status`
- Review logs for agent execution errors
- Verify mock data is accessible

**Issue: Slow response times**
- Check network latency
- Profile agent execution times
- Consider adding caching

**Issue: Memory usage**
- Monitor report storage growth
- Implement report cleanup policy
- Consider streaming large responses

## Contact

For questions about the backend implementation, contact the AI Research Co-Pilot team.
