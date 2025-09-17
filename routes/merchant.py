from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.db import get_db
from models.model import Merchant
from service.merchant import add_merchant, get_merchant
from pydantic import BaseModel


class MerchantBase(BaseModel):
    name: str
    phone: int
    commision: int

class MerchantCreate(MerchantBase):
    pass

class MerchantOut(MerchantBase):
    id: int

    class Config:
        orm_mode = True

# --- ROUTER ---
router = APIRouter(
    prefix='/merchant',
    tags=['merchant'],
)


@router.post('/', response_model=MerchantOut, status_code=status.HTTP_201_CREATED)
def create_merchant(merchant: MerchantCreate, db: Session = Depends(get_db)):
    db_merchant = add_merchant(db, merchant.name, merchant.phone, merchant.commision)
    return db_merchant

@router.get('/',response_model=list[MerchantOut])
def get_all_merchant(db: Session = Depends(get_db)):
    return get_merchant(db)


    