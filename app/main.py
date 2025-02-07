from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine
from app.db import models
from app.api import auth, content, translations, media, admin

app = FastAPI(title="Payload CMS Sim")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(content.router)
app.include_router(translations.router)
app.include_router(media.router)
app.include_router(admin.router)

@app.on_event("startup")
def startup_event():
    # create tables
    models.Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "ok", "service": "Payload CMS Sim"}

