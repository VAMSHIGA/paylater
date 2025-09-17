from models.model import Transaction, Customer,Merchant
from sqlalchemy.orm import Session
from fastapi import HTTPException

def add_transaction(session: Session, customer_id: int, merchant_id: int, amount: int):
    
    customer = session.query(Customer).filter(Customer.id == customer_id).first()
    merchant = session.query(Merchant).filter(Merchant.id == merchant_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    if amount > customer.limit:
        raise HTTPException(status_code=400, detail="Insufficient credit limit")

    txn = Transaction(
        customer_id=customer_id,
        merchant_id=merchant_id,
        transaction_amount=amount,
        is_repaid=False
    )

    # Deduct the amount from customer's credit limit
    customer.limit -= amount
    company_fee=(merchant.commision/100)*amount
    merchant.total_earning+=amount-company_fee

    session.add(txn)
    session.commit()
    session.refresh(txn)
    return txn



def pay_back(session: Session, customer_id: int, merchant_id: int, amount: int):
    
    customer = session.query(Customer).filter(Customer.id == customer_id).first()
    merchant = session.query(Merchant).filter(Merchant.id == merchant_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    if amount > customer.limit:
        raise HTTPException(status_code=400, detail="Insufficient credit limit")

    txn = Transaction(
        customer_id=customer_id,
        merchant_id=merchant_id,
        transaction_amount=amount,
        is_repaid=True
    )

    # Deduct the amount from customer's credit limit
    customer.limit += amount


    session.add(txn)
    session.commit()
    session.refresh(txn)
    return txn



def get_transactions(session: Session):
    return session.query(Transaction).all()
