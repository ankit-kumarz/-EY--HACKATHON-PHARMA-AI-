import React from 'react';
import { Sparkles } from 'lucide-react';

interface FollowUpQuestionsProps {
  originalQuery: string;
  onSelectQuestion: (question: string) => void;
}

export default function FollowUpQuestions({ originalQuery, onSelectQuestion }: FollowUpQuestionsProps) {
  const followUps = [
    {
      icon: '📊',
      text: 'Show supporting data',
      query: `Show detailed data and statistics for: ${originalQuery}`
    },
    {
      icon: '⚠️',
      text: 'Explain patent risks',
      query: `What are the patent risks and IP considerations for: ${originalQuery}`
    },
    {
      icon: '🔄',
      text: 'Compare with alternatives',
      query: `Compare and benchmark against similar opportunities: ${originalQuery}`
    },
    {
      icon: '🎯',
      text: 'What are next steps?',
      query: `What are the recommended action items and next steps for: ${originalQuery}`
    }
  ];

  return (
    <div className="followup-questions">
      <div className="followup-header">
        <Sparkles size={16} className="followup-sparkle" />
        <h3 className="followup-title">Ask a follow-up</h3>
      </div>
      <div className="followup-grid">
        {followUps.map((followUp, idx) => (
          <button
            key={idx}
            className="followup-btn"
            onClick={() => onSelectQuestion(followUp.query)}
          >
            <span className="followup-emoji">{followUp.icon}</span>
            <span className="followup-text">{followUp.text}</span>
          </button>
        ))}
      </div>
    </div>
  );
}
