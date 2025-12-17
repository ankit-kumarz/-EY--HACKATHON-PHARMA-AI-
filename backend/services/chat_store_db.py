"""
SQLAlchemy-based Chat Store
Replaces JSON file storage with SQLite persistence
"""

from typing import List, Optional, Dict
from datetime import datetime
from sqlalchemy.orm import Session
from uuid import uuid4

from database import ChatHistory as DBChatHistory


class ChatStore:
    """SQLite-backed chat history storage"""
    
    @staticmethod
    def save_chat(
        db: Session,
        user_id: str,
        query_id: str,
        query: str,
        response: Dict,
        title: Optional[str] = None
    ) -> Dict:
        """Save or update a chat for a user"""
        # Check if chat exists
        existing = db.query(DBChatHistory).filter(
            DBChatHistory.query_id == query_id
        ).first()
        
        if existing:
            # Update existing chat
            existing.title = title or existing.title
            existing.saved_at = datetime.utcnow()
        else:
            # Create new chat
            db_chat = DBChatHistory(
                query_id=query_id,
                user_id=user_id,
                query=query,
                response=response,
                title=title or f"Research: {query[:50]}...",
                timestamp=datetime.utcnow(),
                saved_at=datetime.utcnow()
            )
            db.add(db_chat)
        
        db.commit()
        
        if existing:
            db.refresh(existing)
            chat = existing
        else:
            db.refresh(db_chat)
            chat = db_chat
        
        return {
            "chat_id": chat.query_id,
            "query": chat.query,
            "response": chat.response,
            "title": chat.title,
            "timestamp": chat.timestamp.isoformat(),
            "saved_at": chat.saved_at.isoformat() if chat.saved_at else None
        }
    
    @staticmethod
    def get_user_history(db: Session, user_id: str, limit: int = 20) -> List[Dict]:
        """Get chat history for a user"""
        chats = db.query(DBChatHistory).filter(
            DBChatHistory.user_id == user_id
        ).order_by(
            DBChatHistory.timestamp.desc()
        ).limit(limit).all()
        
        return [
            {
                "chat_id": chat.query_id,
                "query": chat.query,
                "response": chat.response,
                "title": chat.title,
                "timestamp": chat.timestamp.isoformat(),
                "saved_at": chat.saved_at.isoformat() if chat.saved_at else None
            }
            for chat in chats
        ]
    
    @staticmethod
    def get_chat(db: Session, user_id: str, query_id: str) -> Optional[Dict]:
        """Get a specific chat"""
        chat = db.query(DBChatHistory).filter(
            DBChatHistory.query_id == query_id,
            DBChatHistory.user_id == user_id
        ).first()
        
        if not chat:
            return None
        
        return {
            "chat_id": chat.query_id,
            "query": chat.query,
            "response": chat.response,
            "title": chat.title,
            "timestamp": chat.timestamp.isoformat(),
            "saved_at": chat.saved_at.isoformat() if chat.saved_at else None
        }
    
    @staticmethod
    def delete_chat(db: Session, user_id: str, query_id: str) -> bool:
        """Delete a chat"""
        chat = db.query(DBChatHistory).filter(
            DBChatHistory.query_id == query_id,
            DBChatHistory.user_id == user_id
        ).first()
        
        if not chat:
            return False
        
        db.delete(chat)
        db.commit()
        return True
