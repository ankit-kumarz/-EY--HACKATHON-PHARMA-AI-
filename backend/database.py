"""
SQLite Database Configuration
Provides SQLAlchemy models and session management
"""

from sqlalchemy import create_engine, Column, String, DateTime, JSON, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import os

# Database file location
DATABASE_URL = "sqlite:///./pharma_copilot.db"

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # Needed for SQLite
    echo=False  # Set to True for SQL debugging
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


# ========================================
# MODELS
# ========================================

class User(Base):
    """User accounts table"""
    __tablename__ = "users"
    
    user_id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    company = Column(String)
    role = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class ChatHistory(Base):
    """Chat history table"""
    __tablename__ = "chat_history"
    
    query_id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=False)
    query = Column(Text, nullable=False)
    response = Column(JSON, nullable=False)
    title = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    saved_at = Column(DateTime)


class FeedbackLog(Base):
    """Feedback tracking table"""
    __tablename__ = "feedback_log"
    
    feedback_id = Column(String, primary_key=True)
    query_id = Column(String, index=True, nullable=False)
    user_id = Column(String, index=True)
    feedback_type = Column(String, nullable=False)  # refined, downloaded, saved, rated, abandoned
    details = Column(JSON)
    timestamp = Column(DateTime, default=datetime.utcnow)


# ========================================
# DATABASE INITIALIZATION
# ========================================

def init_db():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")


def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ========================================
# SEED DATA (Demo Users)
# ========================================

def seed_demo_users():
    """Create demo user accounts"""
    from services.auth_utils import AuthUtils
    
    db = SessionLocal()
    try:
        # Check if demo user exists
        existing_user = db.query(User).filter(User.email == "researcher@pharma.com").first()
        if existing_user:
            print("✓ Demo user already exists")
            return
        
        # Create demo user
        demo_user = User(
            user_id=AuthUtils.generate_user_id(),
            email="researcher@pharma.com",
            name="Demo Researcher",
            password_hash=AuthUtils.hash_password("demo123456"),
            company="PharmaCorp",
            role="researcher",
            created_at=datetime.utcnow()
        )
        
        db.add(demo_user)
        db.commit()
        print("✓ Demo user created: researcher@pharma.com / demo123456")
        
    except Exception as e:
        print(f"✗ Error seeding demo users: {e}")
        db.rollback()
    finally:
        db.close()


# Initialize database on import
if __name__ == "__main__":
    init_db()
    seed_demo_users()
