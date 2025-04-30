from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db import crud
from app.schemas.content import ContentIn, ContentOut
from app.api.auth import get_current_user

router = APIRouter(prefix="/content", tags=["content"])

@router.post("/ingest", response_model=ContentOut)
def ingest_content(payload: ContentIn, db: Session = Depends(get_db), user=Depends(get_current_user)):
    c = crud.create_content(db, payload.title, payload.body, author_id=user.id, locale=payload.locale)
    return c

@router.post("/{content_id}/publish", response_model=ContentOut)
def publish(content_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    c = crud.get_content(db, content_id)
    if not c:
        raise HTTPException(404, "Content not found")
    if c.author_id != user.id and user.role.name != "admin":
        raise HTTPException(403, "Not allowed to publish this content")
    return crud.publish_content(db, content_id)

@router.get("/", response_model=list[ContentOut])
def list_all(db: Session = Depends(get_db)):
    return crud.list_contents(db)

