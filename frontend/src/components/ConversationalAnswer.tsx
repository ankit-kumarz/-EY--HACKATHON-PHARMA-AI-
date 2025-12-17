import React, { useState } from 'react';
import { BookmarkPlus, Download, ChevronDown, ChevronUp } from 'lucide-react';
import ViabilityScore from './ViabilityScore';
import type { SynthesisResult } from '../types';

interface ConversationalAnswerProps {
  synthesis: SynthesisResult;
  query: string;
  viabilityScore?: any;
  onSave: () => void;
  onDownload: () => void;
}

export default function ConversationalAnswer({
  synthesis,
  query,
  viabilityScore,
  onSave,
  onDownload
}: ConversationalAnswerProps) {
  const [showSources, setShowSources] = useState(true);

  return (
    <div className="conversational-answer">
      {/* User Query Bubble */}
      <div className="user-query-bubble">
        <div className="query-avatar">You</div>
        <div className="query-content">
          <p>{query}</p>
        </div>
      </div>

      {/* AI Response */}
      <div className="ai-response-bubble">
        <div className="ai-avatar">
          <span className="ai-icon">⚡</span>
        </div>
        <div className="ai-content">
          {/* Main Answer */}
          <div className="answer-text">
            <p className="answer-summary">{synthesis.summary}</p>
          </div>

          {/* Viability Score (Prominent Display) */}
          {viabilityScore && (
            <ViabilityScore viabilityData={viabilityScore} />
          )}

          {/* Key Insights */}
          <div className="key-insights">
            <h3 className="insights-title">Key Insights</h3>
            <ul className="insights-list">
              {synthesis.key_points.map((point, idx) => (
                <li key={idx} className="insight-item">
                  <span className="insight-bullet">•</span>
                  <span>{point}</span>
                </li>
              ))}
            </ul>
          </div>

          {/* Strategic Recommendation */}
          <div className="recommendation-box">
            <h3 className="recommendation-title">💡 Strategic Recommendation</h3>
            <p className="recommendation-text">{synthesis.implications}</p>
          </div>

          {/* Next Steps (if available) */}
          {synthesis.next_steps && synthesis.next_steps.length > 0 && (
            <div className="next-steps-box">
              <h3 className="next-steps-title">🎯 Recommended Next Steps</h3>
              <ol className="next-steps-numbered">
                {synthesis.next_steps.map((step, idx) => (
                  <li key={idx}>{step}</li>
                ))}
              </ol>
            </div>
          )}

          {/* Action Buttons */}
          <div className="answer-actions">
            <button onClick={onSave} className="action-btn secondary" title="Save Analysis">
              <BookmarkPlus size={16} />
              <span>Save</span>
            </button>
            <button onClick={onDownload} className="action-btn secondary" title="Download Report">
              <Download size={16} />
              <span>Export PDF</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
