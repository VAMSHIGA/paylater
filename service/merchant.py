from models.model import Merchant
from sqlalchemy.orm import Session


def add_merchant(session:Session, name:str, phone: int, commision: int):
    merchant = Merchant(name = name,phone = phone, commision = commision)
    session.add(merchant)
    session.commit()
    return merchant

def get_merchant(session:Session):
    return session.query(Merchant).all()