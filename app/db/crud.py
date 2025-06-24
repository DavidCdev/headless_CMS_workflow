from sqlalchemy.orm import Session
from app.db import models
from typing import Optional

# Users

def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()

def create_user(db: Session, username: str, hashed_password: str, role: models.RoleEnum = models.RoleEnum.contributor):
    user = models.User(username=username, hashed_password=hashed_password, role=role)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# Content

def create_content(db: Session, title: str, body: str, author_id: int, locale: str = "en"):
    c = models.Content(title=title, body=body, author_id=author_id, locale=locale)
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

def get_content(db: Session, content_id: int):
    return db.query(models.Content).filter(models.Content.id == content_id).first()

def list_contents(db: Session, skip: int = 0, limit: int = 50):
    return db.query(models.Content).offset(skip).limit(limit).all()

def publish_content(db: Session, content_id: int):
    c = get_content(db, content_id)
    if c:
        c.status = models.ContentStatusEnum.published
        db.commit()
        db.refresh(c)
    return c

# Translations

def add_translation(db: Session, content_id: int, language: str, translated_body: str):
    t = models.Translation(content_id=content_id, language=language, translated_body=translated_body)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

def approve_translation(db: Session, translation_id: int):
    t = db.query(models.Translation).filter(models.Translation.id == translation_id).first()
    if t:
        t.status = models.TranslationStatusEnum.approved
        db.commit()
        db.refresh(t)
    return t

# Media

def add_media(db: Session, filename: str, url: str, uploaded_by: int):
    m = models.Media(filename=filename, url=url, uploaded_by=uploaded_by)
    db.add(m)
    db.commit()
    db.refresh(m)
    return m


def list_media(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Media).offset(skip).limit(limit).all()

