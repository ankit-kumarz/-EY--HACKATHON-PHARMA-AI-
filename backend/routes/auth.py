from fastapi import APIRouter, HTTPException, Depends, status, Header
from typing import Optional
from sqlalchemy.orm import Session

from models.auth import UserCreate, UserLogin, TokenResponse, User
from services.user_store_db import UserStore
from services.auth_utils import AuthUtils
from database import get_db

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/signup", response_model=TokenResponse)
async def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """Create a new user account"""
    try:
        # Check if user already exists
        existing = UserStore.get_user_by_email(db, user_data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Create user
        user = UserStore.create_user(
            db=db,
            email=user_data.email,
            name=user_data.name,
            password=user_data.password,
            company=user_data.company or "",
            role=user_data.role
        )
        
        # Generate token
        token, expires_in = AuthUtils.create_access_token(user.user_id, user.email)
        
        return TokenResponse(
            access_token=token,
            user=user,
            expires_in=expires_in
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Login with email and password"""
    # Authenticate user
    user = UserStore.authenticate_user(db, credentials.email, credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Generate token
    token, expires_in = AuthUtils.create_access_token(user.user_id, user.email)
    
    return TokenResponse(
        access_token=token,
        user=user,
        expires_in=expires_in
    )

@router.post("/verify")
async def verify_token(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)):
    """Verify JWT token"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid Authorization header"
        )
    
    token = authorization[7:]  # Remove "Bearer " prefix
    payload = AuthUtils.decode_token(token)
    
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    user = UserStore.get_user_by_id(db, payload["user_id"])
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return {"status": "valid", "user": user}

def get_current_user(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)) -> User:
    """Dependency for protected routes"""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid Authorization header"
        )
    
    token = authorization[7:]  # Remove "Bearer " prefix
    payload = AuthUtils.decode_token(token)
    
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )
    
    user = UserStore.get_user_by_id(db, payload["user_id"])
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )
    
    return user
