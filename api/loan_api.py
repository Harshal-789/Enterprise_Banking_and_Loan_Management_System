from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal

from models.loan_application_model import LoanApplication
from models.loan_model import Loan

from schemas.loan_schema import (
    LoanApplicationCreate,
    LoanApproval,
    LoanResponse
)

router = APIRouter(
    prefix="/loans",
    tags=["Loan Management"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/apply")
def apply_loan(request: LoanApplicationCreate):

    db: Session = next(get_db())

    application = LoanApplication(
        customer_id=request.customer_id,
        loan_type=request.loan_type,
        requested_amount=request.requested_amount,
        interest_rate=request.interest_rate,
        tenure_months=request.tenure_months
    )

    db.add(application)
    db.commit()

    return {"message": "Loan Application Submitted Successfully"}


@router.post("/approve/{application_id}")
def approve_loan(application_id: int, request: LoanApproval):

    db: Session = next(get_db())

    application = db.query(LoanApplication).filter(
        LoanApplication.application_id == application_id
    ).first()

    if not application:
        raise HTTPException(status_code=404, detail="Application Not Found")

    application.application_status = "Approved"

    loan = Loan(
        customer_id=application.customer_id,
        loan_type=application.loan_type,
        sanctioned_amount=request.sanctioned_amount,
        interest_rate=application.interest_rate,
        tenure_months=application.tenure_months
    )

    db.add(loan)

    db.commit()

    return {"message": "Loan Approved Successfully"}


@router.get("/", response_model=list[LoanResponse])
def get_all_loans():

    db: Session = next(get_db())

    return db.query(Loan).all()