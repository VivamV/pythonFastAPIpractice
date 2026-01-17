from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
import schemas

router = APIRouter(prefix="/carts", tags=["Carts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.CartResponse)
def create(cart: schemas.CartCreate, db: Session = Depends(get_db)):
    return crud.create_cart(db, cart)

@router.get("/", response_model=list[schemas.CartResponse])
def read(db: Session = Depends(get_db)):
    return crud.get_carts(db)

@router.put("/{cart_id}")
def update(cart_id: int, cart: schemas.CartCreate, db: Session = Depends(get_db)):
    return crud.update_cart(db, cart_id, cart)

@router.delete("/{cart_id}")
def delete(cart_id: int, db: Session = Depends(get_db)):
    return crud.delete_cart(db, cart_id)
