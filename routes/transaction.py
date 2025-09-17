from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.db import get_db
from service.transaction import add_transaction,pay_back, get_transactions
from pydantic import BaseModel,Field
from typing import List
from datetime import datetime


class TransactionBase(BaseModel):
    customer_id: int
    merchant_id: int
    amount: int


class TransactionCreate(TransactionBase):
    pass



class TransactionOut(BaseModel):
    id: int
    customer_id: int
    merchant_id: int
    amount: int = Field(..., alias="transaction_amount")
    timestamp: datetime
    is_repaid: bool

    class Config:
        orm_mode = True



router = APIRouter(
    prefix='/transaction',
    tags=['transaction'],
)


@router.post('/pay', response_model=TransactionOut)
def create_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = add_transaction(db, transaction.customer_id, transaction.merchant_id, transaction.amount)
    return db_transaction

@router.post('/repay', response_model=TransactionOut)
def create_repay(transaction: TransactionCreate, db: Session = Depends(get_db)):
    db_transaction = pay_back(db, transaction.customer_id, transaction.merchant_id, transaction.amount)
    return db_transaction



@router.get('/', response_model=List[TransactionOut])
def read_transactions(db: Session = Depends(get_db)):
    return get_transactions(db)
