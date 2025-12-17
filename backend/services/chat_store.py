"""
Chat History Storage Service
Uses JSON file for persistence (replace with DB in production)
"""

import json
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

class ChatStore:
    """Persistent chat history storage"""
    
    def __init__(self, storage_file: str = "chat_history.json"):
        self.storage_file = Path(storage_file)
        self.chats = self._load_chats()
    
    def _load_chats(self) -> Dict:
        """Load chat history from file"""
        if self.storage_file.exists():
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading chats: {e}")
                return {}
        return {}
    
    def _save_chats(self):
        """Save chats to file"""
        try:
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump(self.chats, f, indent=2, default=str)
        except Exception as e:
            print(f"Error saving chats: {e}")
    
    def save_chat(self, user_id: str, query_id: str, query: str, response: Dict, title: str = None) -> Dict:
        """Save a chat for a user"""
        if user_id not in self.chats:
            self.chats[user_id] = {}
        
        self.chats[user_id][query_id] = {
            "query": query,
            "response": response,
            "title": title or f"Research: {query[:50]}...",
            "timestamp": datetime.utcnow().isoformat(),
            "saved_at": datetime.utcnow().isoformat()
        }
        
        self._save_chats()
        return self.chats[user_id][query_id]
    
    def get_user_history(self, user_id: str, limit: int = 20) -> List[Dict]:
        """Get chat history for a user"""
        user_chats = self.chats.get(user_id, {})
        items = list(user_chats.items())[-limit:]
        
        return [
            {
                "chat_id": chat_id,
                **chat_data
            }
            for chat_id, chat_data in items
        ]
    
    def get_chat(self, user_id: str, query_id: str) -> Optional[Dict]:
        """Get a specific chat"""
        return self.chats.get(user_id, {}).get(query_id)
    
    def delete_chat(self, user_id: str, query_id: str) -> bool:
        """Delete a chat"""
        if user_id in self.chats and query_id in self.chats[user_id]:
            del self.chats[user_id][query_id]
            self._save_chats()
            return True
        return False
