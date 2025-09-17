from models.model import Customer
from sqlalchemy.orm import Session

def add_customer(session: Session, name:str , phone:int, limit: int):
    customer = Customer(name = name, phone = phone, limit = limit)
    session.add(customer)
    session.commit()
    return customer

def get_customer(session:Session):
    return session.query(Customer).all()