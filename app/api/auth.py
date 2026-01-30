from fastapi import APIRouter, Depends, HTTPException, status, Header
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from app.core.config import settings
from app.db import crud
from app.db.database import get_db
from app.schemas.user import UserCreate, UserOut
from app.schemas.token import Token

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(prefix="/auth", tags=["auth"])


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def get_password_hash(password):
    return pwd_context.hash(password)

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    token_data = {"sub": user.username, "role": user.role.value}
    access_token = jwt.encode(token_data, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return {"access_token": access_token, "token_type": "bearer"}

# Flexible auth dependency: accept X-API-Key header OR Bearer JWT

def get_current_user(x_api_key: str | None = Header(None), authorization: str | None = Header(None), db: Session = Depends(get_db)):
    # API key check
    if x_api_key and x_api_key in settings.API_KEYS:
        # simple admin user proxy for API key
        user = crud.get_user_by_username(db, "admin")
        if not user:
            # create a default admin if missing
            hashed = get_password_hash("admin")
            user = crud.create_user(db, "admin", hashed, role=None)
        return user

    # Bearer token check
    if authorization:
        try:
            scheme, token = authorization.split()
            if scheme.lower() != "bearer":
                raise ValueError()
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid authorization header")
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            username: str = payload.get("sub")
            if username is None:
                raise HTTPException(status_code=401, detail="Invalid token payload")
        except JWTError:
            raise HTTPException(status_code=401, detail="Could not validate token")
        user = crud.get_user_by_username(db, username)
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        return user

    raise HTTPException(status_code=401, detail="Not authenticated")

