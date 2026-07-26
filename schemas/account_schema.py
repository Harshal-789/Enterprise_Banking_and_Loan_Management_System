from pydantic import BaseModel
from datetime import date


class AccountCreate(BaseModel):
    customer_id: int
    branch_id: int
    account_type: str
    initial_deposit: float


class AccountResponse(BaseModel):
    account_id: int
    account_number: str
    customer_id: int
    branch_id: int
    account_type: str
    balance: float
    account_status: str
    opening_date: date

    class Config:
        from_attributes = True