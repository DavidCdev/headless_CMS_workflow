from sqlalchemy import Column, Integer, String, Text, ForeignKey, Enum
from sqlalchemy.orm import relationship
from app.db.database import Base
import enum

class RoleEnum(str, enum.Enum):
    admin = "admin"
    editor = "editor"
    contributor = "contributor"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(Enum(RoleEnum), default=RoleEnum.contributor)

    contents = relationship("Content", back_populates="author")
    media = relationship("Media", back_populates="uploader")

class ContentStatusEnum(str, enum.Enum):
    draft = "draft"
    published = "published"

class Content(Base):
    __tablename__ = "contents"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    body = Column(Text)
    status = Column(Enum(ContentStatusEnum), default=ContentStatusEnum.draft)
    locale = Column(String, default="en")
    author_id = Column(Integer, ForeignKey("users.id"))

    author = relationship("User", back_populates="contents")
    translations = relationship("Translation", back_populates="content", cascade="all, delete")

class TranslationStatusEnum(str, enum.Enum):
    pending = "pending"
    approved = "approved"

class Translation(Base):
    __tablename__ = "translations"
    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer, ForeignKey("contents.id"))
    language = Column(String, index=True)
    translated_body = Column(Text)
    status = Column(Enum(TranslationStatusEnum), default=TranslationStatusEnum.pending)

    content = relationship("Content", back_populates="translations")

class Media(Base):
    __tablename__ = "media"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String)
    url = Column(String)
    uploaded_by = Column(Integer, ForeignKey("users.id"))

    uploader = relationship("User", back_populates="media")

