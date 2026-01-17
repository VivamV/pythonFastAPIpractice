# acting liker service layer here

from sqlalchemy.orm import Session
from models import Cart
from schemas import CartCreate

def create_cart(db: Session, cart: CartCreate):
    db_cart = Cart(**cart.dict())
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

def get_carts(db: Session):
    return db.query(Cart).all()

def update_cart(db: Session, cart_id: int, cart: CartCreate):
    db_cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not db_cart:
        return None
    db_cart.product_name = cart.product_name
    db_cart.price = cart.price
    db.commit()
    return db_cart

def delete_cart(db: Session, cart_id: int):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        return None
    db.delete(cart)
    db.commit()
    return cart
