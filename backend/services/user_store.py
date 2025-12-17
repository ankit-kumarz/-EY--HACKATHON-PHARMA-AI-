from typing import Dict, Optional
from datetime import datetime
from models.auth import User
from services.auth_utils import AuthUtils

# In-memory user storage (replace with database in production)
_users_db: Dict[str, dict] = {}
_user_email_index: Dict[str, str] = {}  # email -> user_id mapping

class UserStore:
    """In-memory user store for demo purposes"""
    
    @staticmethod
    def create_user(email: str, name: str, password: str, company: str, role: str) -> User:
        """Create a new user"""
        if email in _user_email_index:
            raise ValueError("User with this email already exists")
        
        user_id = AuthUtils.generate_user_id()
        hashed_password = AuthUtils.hash_password(password)
        
        user_data = {
            "user_id": user_id,
            "email": email,
            "name": name,
            "password_hash": hashed_password,
            "company": company,
            "role": role,
            "created_at": datetime.utcnow()
        }
        
        _users_db[user_id] = user_data
        _user_email_index[email] = user_id
        
        return User(
            user_id=user_id,
            email=email,
            name=name,
            company=company,
            role=role,
            created_at=user_data["created_at"]
        )
    
    @staticmethod
    def get_user_by_email(email: str) -> Optional[dict]:
        """Get user by email"""
        user_id = _user_email_index.get(email)
        if user_id:
            return _users_db.get(user_id)
        return None
    
    @staticmethod
    def get_user_by_id(user_id: str) -> Optional[User]:
        """Get user by ID"""
        user_data = _users_db.get(user_id)
        if not user_data:
            return None
        
        return User(
            user_id=user_data["user_id"],
            email=user_data["email"],
            name=user_data["name"],
            company=user_data["company"],
            role=user_data["role"],
            created_at=user_data["created_at"]
        )
    
    @staticmethod
    def authenticate_user(email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password"""
        user_data = UserStore.get_user_by_email(email)
        if not user_data:
            return None
        
        if not AuthUtils.verify_password(password, user_data["password_hash"]):
            return None
        
        return User(
            user_id=user_data["user_id"],
            email=user_data["email"],
            name=user_data["name"],
            company=user_data["company"],
            role=user_data["role"],
            created_at=user_data["created_at"]
        )
