from pydantic import BaseModel
from datetime import date


class LoanApplicationCreate(BaseModel):
    customer_id: int
    loan_type: str
    requested_amount: float
    interest_rate: float
    tenure_months: int


class LoanApproval(BaseModel):
    sanctioned_amount: float


class EMIPayment(BaseModel):
    loan_id: int
    amount_paid: float


class LoanResponse(BaseModel):
    loan_id: int
    customer_id: int
    loan_type: str
    sanctioned_amount: float
    interest_rate: float
    tenure_months: int
    loan_status: str
    sanction_date: date

    class Config:
        from_attributes = True