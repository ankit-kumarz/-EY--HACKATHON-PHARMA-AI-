"""
SQLAlchemy-based User Store
Replaces in-memory user storage with SQLite persistence
"""

from typing import Optional
from datetime import datetime
from sqlalchemy.orm import Session

from database import User as DBUser, get_db
from models.auth import User
from services.auth_utils import AuthUtils


class UserStore:
    """SQLite-backed user store"""
    
    @staticmethod
    def create_user(
        db: Session,
        email: str,
        name: str,
        password: str,
        company: str,
        role: str
    ) -> User:
        """Create a new user"""
        # Check if user exists
        existing = db.query(DBUser).filter(DBUser.email == email).first()
        if existing:
            raise ValueError("User with this email already exists")
        
        user_id = AuthUtils.generate_user_id()
        hashed_password = AuthUtils.hash_password(password)
        
        db_user = DBUser(
            user_id=user_id,
            email=email,
            name=name,
            password_hash=hashed_password,
            company=company,
            role=role,
            created_at=datetime.utcnow()
        )
        
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        
        return User(
            user_id=db_user.user_id,
            email=db_user.email,
            name=db_user.name,
            company=db_user.company,
            role=db_user.role,
            created_at=db_user.created_at
        )
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[DBUser]:
        """Get user by email (returns DB model with password_hash)"""
        return db.query(DBUser).filter(DBUser.email == email).first()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: str) -> Optional[User]:
        """Get user by ID (returns Pydantic model)"""
        db_user = db.query(DBUser).filter(DBUser.user_id == user_id).first()
        if not db_user:
            return None
        
        return User(
            user_id=db_user.user_id,
            email=db_user.email,
            name=db_user.name,
            company=db_user.company,
            role=db_user.role,
            created_at=db_user.created_at
        )
    
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password"""
        db_user = UserStore.get_user_by_email(db, email)
        if not db_user:
            return None
        
        if not AuthUtils.verify_password(password, db_user.password_hash):
            return None
        
        return User(
            user_id=db_user.user_id,
            email=db_user.email,
            name=db_user.name,
            company=db_user.company,
            role=db_user.role,
            created_at=db_user.created_at
        )
