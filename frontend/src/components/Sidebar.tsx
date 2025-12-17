import React from 'react';
import { MessageSquare, Star, X } from 'lucide-react';

interface SidebarProps {
  savedChats: any[];
  onSelectChat: (chat: any) => void;
}

export default function Sidebar({ savedChats, onSelectChat }: SidebarProps) {
  return (
    <aside className="sidebar">
      <div className="sidebar-section">
        <h3 className="sidebar-title">Saved Chats</h3>
        <div className="chats-list">
          {savedChats.length === 0 ? (
            <p className="empty-state">No saved chats yet</p>
          ) : (
            savedChats.map((chat) => (
              <button
                key={chat.id}
                className="chat-item"
                onClick={() => onSelectChat(chat)}
              >
                <MessageSquare size={16} />
                <span className="chat-title">{chat.title}</span>
                <X size={14} className="chat-delete" />
              </button>
            ))
          )}
        </div>
      </div>

      <div className="sidebar-section">
        <h3 className="sidebar-title">Wishlist</h3>
        <div className="wishlist-items">
          <button className="wishlist-item">
            <Star size={16} />
            <span>Market Analysis Templates</span>
          </button>
          <button className="wishlist-item">
            <Star size={16} />
            <span>Competitive Benchmarking</span>
          </button>
        </div>
      </div>

      <div className="sidebar-footer">
        <p className="footer-text">PharmaCopilot v1.0</p>
        <p className="footer-subtext">Powered by Agentic AI</p>
      </div>
    </aside>
  );
}
