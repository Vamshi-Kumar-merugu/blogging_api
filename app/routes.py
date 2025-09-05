from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, models, schemas, database


router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/articales/", response_model=list[schemas.ArticalResponse])
def read_articales(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    articales = crud.get_articales(db, skip=skip, limit=limit)
    return articales

@router.get("/articales/{articale_id}", response_model=schemas.ArticalResponse)
def read_articale(articale_id: int, db: Session = Depends(database.get_db)):
    db_articale = crud.get_articale(db, articale_id=articale_id)
    if db_articale is None:
        raise HTTPException(status_code=404, detail="Articale not found")
    return db_articale  

@router.post("/articales/", response_model=schemas.ArticalResponse)
def create_articale(articale: schemas.ArticalCreate, db: Session = Depends(database.get_db)):
    return crud.create_articale(db=db, articale=articale)

@router.put("/articales/{articale_id}", response_model=schemas.ArticalResponse)
def update_articale(articale_id: int, articale: schemas.ArticalUpdate,
                     db: Session = Depends(database.get_db)):
     db_articale = crud.update_articale(db, articale_id=articale_id, articale=articale)
     if db_articale is None:
          raise HTTPException(status_code=404, detail="Articale not found")
     return db_articale

@router.delete("/articales/{articale_id}", response_model=schemas.ArticalResponse)
def delete_articale(articale_id: int, db: Session = Depends(database.get_db)):
    db_articale = crud.delete_articale(db, articale_id=articale_id)
    if db_articale is None:
        raise HTTPException(status_code=404, detail="Articale not found")
    return db_articale