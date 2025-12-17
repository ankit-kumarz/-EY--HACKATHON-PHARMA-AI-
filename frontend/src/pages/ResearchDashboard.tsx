import React, { useState, useRef, useEffect } from 'react';
import { Search, Send, Download, BookmarkPlus, Zap, Menu, X, MessageCircle, LogOut } from 'lucide-react';
import QueryInput from '../components/QueryInput';
import ConversationalAnswer from '../components/ConversationalAnswer';
import SourcesList from '../components/SourcesList';
import FollowUpQuestions from '../components/FollowUpQuestions';
import AdvancedView from '../components/AdvancedView';
import Sidebar from '../components/Sidebar';
import { queryAPI } from '../services/api';
import { useAuth } from '../contexts/AuthContext';
import { useNavigate } from 'react-router-dom';
import type { QueryResponse, QueryRequest } from '../types';
import '../App.css';

export default function ResearchDashboard() {
  // 🔴 DEBUG: Force show results view by default (remove after testing)
  const MOCK_RESPONSE = {
    query_id: "test-123",
    query: "Test Query - Debug Mode Active",
    timestamp: new Date().toISOString(),
    status: "completed",
    synthesis: {
      summary: "🔴 DEBUG MODE: This is a mock response to test the results UI. You are now seeing the results view instead of the search screen. The component expects a structured synthesis object with summary, key_points, implications, and next_steps.",
      key_points: [
        "Debug Insight 1: Results view is now visible",
        "Debug Insight 2: Edit components to see changes immediately",
        "Debug Insight 3: Remove MOCK_RESPONSE to restore normal behavior",
        "Debug Insight 4: Click the red/green button in header to toggle views"
      ],
      implications: "This debug mode allows you to see the results view without making an API call. You can now edit any component in the results area (ConversationalAnswer, SourcesList, FollowUpQuestions, AdvancedView) and see changes immediately.",
      next_steps: [
        "Edit ConversationalAnswer.tsx to customize the answer display",
        "Edit ViabilityScore.tsx to modify the scoring widget",
        "Click the debug toggle button to switch between search and results views",
        "Remove MOCK_RESPONSE and set useState to null when done testing"
      ]
    },
    insights: [
      "Debug Insight 1: Results view is now visible",
      "Debug Insight 2: Edit this component to see changes",
      "Debug Insight 3: Remove MOCK_RESPONSE to restore normal behavior"
    ],
    citations: [
      "https://debug.test/source1",
      "https://debug.test/source2"
    ],
    follow_up_queries: [
      "What happens when I click this?",
      "Can I see the advanced view?",
      "How do I restore normal mode?",
      "Where is the viability score?"
    ],
    agent_outputs: {
      market: { status: "completed", data: { market_size: "$10B", cagr: "15%" } },
      patent: { status: "completed", data: { active_patents: 25, fto: "clear" } }
    },
    report_data: {
      sections: ["Executive Summary", "Market Analysis"],
      download_url: "/api/report/test-123"
    }
  };

  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<QueryResponse | null>(MOCK_RESPONSE as any); // 🔴 Using mock data
  const [chatHistory, setChatHistory] = useState<any[]>([]);
  const [country, setCountry] = useState('Global');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [savedChats, setSavedChats] = useState<any[]>([]);
  const resultsRef = useRef<HTMLDivElement>(null);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    // Load chat history on mount
    loadChatHistory();
  }, []);

  const loadChatHistory = async () => {
    try {
      const history = await queryAPI.getChatHistory();
      setChatHistory(history);
    } catch (error) {
      console.error('Failed to load chat history:', error);
    }
  };

  const handleQuery = async (query: string, molecule?: string, indication?: string) => {
    if (!query.trim()) return;

    setLoading(true);
    try {
      const request: QueryRequest = {
        query,
        country,
        molecule,
        indication,
        chat_history: chatHistory
      };

      const result = await queryAPI.query(request);
      setResponse(result);
      setChatHistory([...chatHistory, { role: 'user', content: query }]);

      // Scroll to results
      setTimeout(() => {
        resultsRef.current?.scrollIntoView({ behavior: 'smooth' });
      }, 100);
    } catch (error) {
      console.error('Query failed:', error);
      alert('Failed to process query. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleSaveChat = async (title: string) => {
    if (!response?.query_id) return;

    try {
      await queryAPI.saveChat(response.query_id, title);
      setSavedChats([...savedChats, { id: response.query_id, title }]);
      alert('Chat saved successfully!');
    } catch (error) {
      console.error('Failed to save chat:', error);
    }
  };

  const handleDownloadReport = async () => {
    if (!response?.report_data?.download_url) return;

    try {
      const url = `http://localhost:8000${response.report_data.download_url}`;
      const link = document.createElement('a');
      link.href = url;
      link.download = `innovation_story_${response.query_id}.json`;
      link.click();
    } catch (error) {
      console.error('Failed to download report:', error);
    }
  };

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div className="app-layout">
      {/* Header */}
      <header className="app-header">
        <div className="header-container">
          <div className="header-left">
            <button
              className="sidebar-toggle"
              onClick={() => setSidebarOpen(!sidebarOpen)}
            >
              {sidebarOpen ? <X size={20} /> : <Menu size={20} />}
            </button>
            <div className="logo-section">
              <Zap size={28} className="logo-icon" />
              <div>
                <h1 className="app-title">PharmaCopilot</h1>
                <p className="app-subtitle">AI Research Accelerator</p>
              </div>
            </div>
          </div>

          <div className="header-right">
            {/* 🔴 DEBUG TOGGLE BUTTON */}
            <button
              onClick={() => setResponse(response ? null : MOCK_RESPONSE as any)}
              className="country-selector"
              style={{ background: '#ef4444', color: 'white', fontWeight: 'bold' }}
              title="Toggle between search view and results view"
            >
              {response ? '🔴 Show Search' : '🟢 Show Results'}
            </button>

            <select
              value={country}
              onChange={(e) => setCountry(e.target.value)}
              className="country-selector"
            >
              <option>Global</option>
              <option>USA</option>
              <option>India</option>
              <option>Europe</option>
              <option>China</option>
              <option>Japan</option>
            </select>

            <button className="icon-button" title="Notifications">
              <MessageCircle size={20} />
            </button>

            <div className="user-menu-container">
              <div className="user-info">
                <div className="avatar">
                  <img src="https://via.placeholder.com/32" alt="User" />
                </div>
                <div className="user-details">
                  <p className="user-name">{user?.name || 'User'}</p>
                  <p className="user-role">{user?.role}</p>
                </div>
              </div>
              <button 
                className="logout-button"
                onClick={handleLogout}
                title="Logout"
              >
                <LogOut size={18} />
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="app-body">
        {/* Sidebar */}
        {sidebarOpen && <Sidebar savedChats={savedChats} onSelectChat={(chat) => {}} />}

        {/* Main Content */}
        <main className="main-content">
          {!response ? (
            // Initial State - SEARCH SCREEN (This is what you were seeing!)
            <div className="search-area">
              <div className="search-container">
                {/* 🔴 DEBUG MARKER: You are on the SEARCH VIEW */}
                <div style={{ background: '#dc2626', color: 'white', padding: '12px', borderRadius: '8px', marginBottom: '16px', fontWeight: 'bold' }}>
                  🔴 DEBUG: SEARCH VIEW ACTIVE - This is the landing screen you keep seeing. Click the red button in header to toggle to results view!
                </div>
                
                <h2 className="search-title">
                  Accelerate Your Pharmaceutical Research
                </h2>
                <p className="search-subtitle">
                  Analyze market opportunities, IP landscape, clinical pipelines & more in seconds
                </p>

                <QueryInput
                  onSubmit={handleQuery}
                  loading={loading}
                  country={country}
                />

                {/* Tab Section */}
                <div className="tabs">
                  <button className="tab active">
                    <Search size={16} /> Research
                  </button>
                  <button className="tab">
                    <MessageCircle size={16} /> News
                  </button>
                  <button className="tab">
                    <Zap size={16} /> Market
                  </button>
                </div>

                {/* Demo Queries */}
                <div className="demo-section">
                  <p className="demo-label">Try these analyses:</p>
                  <div className="demo-pills">
                    <button
                      className="demo-pill"
                      onClick={() => handleQuery(
                        'Analyze the market opportunity for Ritalin in adult ADHD in the USA market'
                      )}
                    >
                      Adult ADHD Market Opportunity
                    </button>
                    <button
                      className="demo-pill"
                      onClick={() => handleQuery(
                        'What\'s the clinical pipeline status for checkpoint inhibitors in oncology?'
                      )}
                    >
                      Immunotherapy Pipeline Status
                    </button>
                    <button
                      className="demo-pill"
                      onClick={() => handleQuery(
                        'Evaluate supply chain risks for generic diabetes APIs in India'
                      )}
                    >
                      Supply Chain Risk Assessment
                    </button>
                  </div>
                </div>
              </div>
            </div>
          ) : (
            // Results State - Conversational Layout (THIS IS THE VIEW YOU WANTED TO SEE!)
            <div className="conversation-area" ref={resultsRef}>
              {/* 🟢 DEBUG MARKER: You are on the RESULTS VIEW */}
              <div style={{ background: '#16a34a', color: 'white', padding: '12px', borderRadius: '8px', marginBottom: '16px', fontWeight: 'bold' }}>
                🟢 DEBUG: RESULTS VIEW ACTIVE - Now you're seeing the dashboard with analysis results. Edit components below to see changes!
              </div>

              {/* Conversational Answer (Perplexity-style) */}
              {response.synthesis && (
                <ConversationalAnswer
                  synthesis={response.synthesis}
                  query={response.query}
                  viabilityScore={response.viability_score}
                  onSave={() => {
                    const title = prompt('Give your analysis a title:');
                    if (title) handleSaveChat(title);
                  }}
                  onDownload={handleDownloadReport}
                />
              )}

              {/* Sources Section (Critical for credibility) */}
              <SourcesList agentOutputs={response.agent_outputs} />

              {/* Follow-up Questions (Perplexity-style) */}
              <FollowUpQuestions
                originalQuery={response.query}
                onSelectQuestion={(question) => handleQuery(question)}
              />

              {/* Advanced View (Collapsed by default) */}
              <AdvancedView
                response={response}
                onDownload={handleDownloadReport}
              />

              {/* New Query Button */}
              <div className="new-query-section">
                <button
                  className="new-query-button"
                  onClick={() => setResponse(null)}
                >
                  <Search size={18} />
                  <span>Start New Analysis</span>
                </button>
              </div>
            </div>
          )}
        </main>
      </div>

      {/* Loading Indicator */}
      {loading && (
        <div className="loading-overlay">
          <div className="loading-spinner">
            <div className="spinner"></div>
            <p>Analyzing pharmaceutical landscape...</p>
          </div>
        </div>
      )}
    </div>
  );
}
