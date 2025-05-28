from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db import crud
from app.schemas.content import TranslationIn, TranslationOut
from app.api.auth import get_current_user

router = APIRouter(prefix="/translations", tags=["translations"])

@router.post("/", response_model=TranslationOut)
def create_translation(payload: TranslationIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    c = crud.get_content(db, payload.content_id)
    if not c:
        raise HTTPException(404, "Content not found")
    return crud.add_translation(db, payload.content_id, payload.language, payload.translated_body)

@router.post("/{translation_id}/approve", response_model=TranslationOut)
def approve(translation_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Only editors/admins can approve
    if user.role.name not in ("editor", "admin"):
        raise HTTPException(403, "Not allowed to approve translations")
    t = crud.approve_translation(db, translation_id)
    if not t:
        raise HTTPException(404, "Translation not found")
    return t

