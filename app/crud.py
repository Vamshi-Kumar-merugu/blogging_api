from sqlalchemy.orm import Session
from . import models, schemas

def get_articales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Articale).offset(skip).limit(limit).all()

def get_articale(db: Session, articale_id: int):
    return db.query(models.Articale).filter(models.Articale.id == articale_id).first()

def create_articale(db: Session, articale: schemas.ArticalCreate):
    db_articale = models.Articale(**articale.dict())
    db.add(db_articale)
    db.commit()
    db.refresh(db_articale)
    return db_articale

def update_articale(db: Session, articale_id: int, articale: schemas.ArticalUpdate):
    db_articale = get_articale(db, articale_id)
    if not db_articale:
        return None
    for key, value in articale.dict(exclude_unset=True).items():
        setattr(db_articale, key, value)
    db.commit()
    db.refresh(db_articale) 
    return db_articale

def delete_articale(db: Session, articale_id: int):
    db_articale = get_articale(db, articale_id)
    if db_articale:
        db.delete(db_articale)
        db.commit()
    return db_articale  