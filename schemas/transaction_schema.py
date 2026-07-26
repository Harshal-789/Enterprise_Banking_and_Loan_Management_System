from pydantic import BaseModel
from datetime import datetime


class DepositRequest(BaseModel):
    account_number: str
    amount: float


class WithdrawRequest(BaseModel):
    account_number: str
    amount: float


class TransactionResponse(BaseModel):
    transaction_id: int
    account_id: int
    transaction_type: str
    amount: float
    transaction_date: datetime

    class Config:
        from_attributes = True