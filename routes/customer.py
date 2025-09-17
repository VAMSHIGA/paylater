from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.db import get_db
from models.model import Customer
from service.customer import add_customer, get_customer
from pydantic import BaseModel


class CustomerBase(BaseModel):
    name: str
    phone: int
    limit: int

class CustomerCreate(CustomerBase):
    pass

class CustomerOut(CustomerBase):
    id: int

    class Config:
        orm_mode = True

# --- ROUTER ---
router = APIRouter(
    prefix='/customer',
    tags=['customer'],
)


@router.post('/', response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    db_customer = add_customer(db, customer.name, customer.phone, customer.limit)
    return db_customer

@router.get('/',response_model=list[CustomerOut])
def get_all_customer(db: Session = Depends(get_db)):
    return get_customer(db)


    