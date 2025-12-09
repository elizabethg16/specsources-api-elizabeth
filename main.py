from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
import models, schemas, crud
from database import SessionLocal, engine, Base
models.Base.metadata.create_all(bind=engine) 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],                 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
   db = SessionLocal()
   try:
       yield db
   finally:
       db.close()

@app.post("/sources/", response_model=schemas.SpectatorSource, status_code=status.HTTP_201_CREATED)
def create_source(source: schemas.SpectatorSourceCreate, db: Session = Depends(get_db)):
    return crud.create_source(db, source)

@app.get("/sources/", response_model=List[schemas.SpectatorSource])

def get_all_sources(db: Session = Depends(get_db), limit: int = 100):
    sources = crud.get_all_sources(db, limit=limit) 
    return sources

@app.get("/sources/{source_id}/", response_model=schemas.SpectatorSource)
def get_source_by_id(source_id: int, db: Session = Depends(get_db)):
    db_source = crud.get_source_by_id(db, source_id=source_id)
    if db_source is None:
        raise HTTPException(status_code=404, detail="Source not found")
    return db_source

@app.put("/sources/{source_id}/", response_model=schemas.SpectatorSource)
def update_source(source_id: int, source: schemas.SpectatorSourceUpdate, db: Session = Depends(get_db)):
    db_source = crud.update_source(db, source_id=source_id, source=source)
    if db_source is None:
        raise HTTPException(status_code=404, detail="Source not found")
    return db_source

@app.delete("/sources/{source_id}/", status_code=status.HTTP_204_NO_CONTENT)
def delete_source(source_id: int, db: Session = Depends(get_db)):
    success = crud.delete_source(db, source_id)
    if not success:
        raise HTTPException(status_code=404, detail="Source not found")
    return {} 

@app.get("/health/db/users")
def health_db_users(db: Session = Depends(get_db)):
   count = db.execute(text("SELECT COUNT(*) FROM SpectatorSources")).scalar_one()
   return {"count": int(count)}