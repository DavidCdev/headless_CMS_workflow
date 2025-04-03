from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db import crud, models
from app.api.auth import get_current_user
from app.schemas.user import UserCreate, UserOut
from app.api.auth import get_password_hash

router = APIRouter(prefix="/admin", tags=["admin"])

def admin_only(user=Depends(get_current_user)):
    if user.role.name != "admin":
        raise HTTPException(403, "Admin privileges required")
    return user

@router.post("/users", response_model=UserOut)
def create_user(payload: UserCreate, db: Session = Depends(get_db), admin=Depends(admin_only)):
    existing = crud.get_user_by_username(db, payload.username)
    if existing:
        raise HTTPException(400, "User already exists")
    hashed = get_password_hash(payload.password)
    user = crud.create_user(db, payload.username, hashed, role=models.RoleEnum[payload.role])
    return user

@router.get("/users", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), admin=Depends(admin_only)):
    return db.query(models.User).all()

@router.post("/users/{username}/promote", response_model=UserOut)
def promote(username: str, role: str, db: Session = Depends(get_db), admin=Depends(admin_only)):
    user = crud.get_user_by_username(db, username)
    if not user:
        raise HTTPException(404, "User not found")
    user.role = models.RoleEnum[role]
    db.commit()
    db.refresh(user)
    return user

