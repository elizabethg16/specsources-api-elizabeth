from sqlalchemy.orm import Session
import models, schemas
from fastapi import HTTPException, status 

def get_source_by_email(db: Session, email: str):
    return db.query(models.SpectatorSource).filter(models.SpectatorSource.email == email).first()

def get_all_sources(db: Session, limit: int = 100):
    return db.query(models.SpectatorSource).limit(limit).all()

def get_source_by_id(db: Session, source_id: int):
    return db.query(models.SpectatorSource).filter(models.SpectatorSource.id == source_id).first()

def create_source(db: Session, source: schemas.SpectatorSourceCreate):
    if get_source_by_email(db, email=source.email):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    db_source = models.SpectatorSource(name=source.name, email=source.email)
    db.add(db_source)
    db.commit()
    db.refresh(db_source)
    return db_source

def update_source(db: Session, source_id: int, source: schemas.SpectatorSourceUpdate):
    db_source = get_source_by_id(db, source_id=source_id)
    
    if db_source:
        db_source.name = source.name
        db_source.email = source.email
        
        db.commit()
        db.refresh(db_source)
        return db_source
        
    return None 

def delete_source(db: Session, source_id: int):
    db_source = get_source_by_id(db, source_id=source_id)
    if db_source:
        db.delete(db_source)
        db.commit()
        return True 
    return False 