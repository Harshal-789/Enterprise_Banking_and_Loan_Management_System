from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.account_model import Account
from models.fund_transfer_model import FundTransfer
from schemas.fund_transfer_schema import (
    FundTransferRequest,
    FundTransferResponse
)

router = APIRouter(
    prefix="/fund-transfer",
    tags=["Fund Transfer"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def transfer_funds(request: FundTransferRequest):

    db: Session = next(get_db())

    sender = db.query(Account).filter(
        Account.account_number == request.sender_account_number
    ).first()

    receiver = db.query(Account).filter(
        Account.account_number == request.receiver_account_number
    ).first()

    if not sender:
        raise HTTPException(status_code=404, detail="Sender Account Not Found")

    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver Account Not Found")

    if sender.balance < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient Balance")

    sender.balance -= request.amount
    receiver.balance += request.amount

    transfer = FundTransfer(
        sender_account_id=sender.account_id,
        receiver_account_id=receiver.account_id,
        amount=request.amount,
        transfer_status="Success"
    )

    db.add(transfer)

    db.commit()

    return {"message": "Fund Transfer Successful"}


@router.get("/", response_model=list[FundTransferResponse])
def view_transfer_history():

    db: Session = next(get_db())

    return db.query(FundTransfer).all()