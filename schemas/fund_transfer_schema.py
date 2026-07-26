from pydantic import BaseModel
from datetime import datetime


class FundTransferRequest(BaseModel):
    sender_account_number: str
    receiver_account_number: str
    amount: float


class FundTransferResponse(BaseModel):
    transfer_id: int
    sender_account_id: int
    receiver_account_id: int
    amount: float
    transfer_date: datetime
    transfer_status: str

    class Config:
        from_attributes = True