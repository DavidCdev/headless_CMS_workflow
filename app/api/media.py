from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
import os
from app.db.database import get_db
from app.db import crud
from app.api.auth import get_current_user
from app.schemas.media import MediaOut

router = APIRouter(prefix="/media", tags=["media"])
MEDIA_DIR = os.path.join(os.path.dirname(__file__), "..", "media")
os.makedirs(MEDIA_DIR, exist_ok=True)

@router.post("/upload", response_model=MediaOut)
def upload(file: UploadFile = File(...), db: Session = Depends(get_db), user=Depends(get_current_user)):
    # Save file to media dir (simulation)
    contents = file.file.read()
    filename = file.filename
    path = os.path.join(os.path.dirname(__file__), "..", "media", filename)
    with open(path, "wb") as f:
        f.write(contents)
    url = f"/media/files/{filename}"
    m = crud.add_media(db, filename, url, uploaded_by=user.id)
    return m

@router.get("/", response_model=list[MediaOut])
def list_media(db: Session = Depends(get_db)):
    return crud.list_media(db)
