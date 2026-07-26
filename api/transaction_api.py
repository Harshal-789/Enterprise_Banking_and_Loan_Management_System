from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.account_model import Account
from models.transaction_model import Transaction
from schemas.transaction_schema import (
    DepositRequest,
    WithdrawRequest,
    TransactionResponse
)

router = APIRouter(
    prefix="/transactions",
    tags=["Transaction Management"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/deposit")
def deposit_money(request: DepositRequest):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == request.account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    account.balance += request.amount

    transaction = Transaction(
        account_id=account.account_id,
        transaction_type="Deposit",
        amount=request.amount
    )

    db.add(transaction)
    db.commit()

    return {"message": "Amount Deposited Successfully"}


@router.post("/withdraw")
def withdraw_money(request: WithdrawRequest):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == request.account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    if account.balance < request.amount:
        raise HTTPException(status_code=400, detail="Insufficient Balance")

    account.balance -= request.amount

    transaction = Transaction(
        account_id=account.account_id,
        transaction_type="Withdrawal",
        amount=request.amount
    )

    db.add(transaction)
    db.commit()

    return {"message": "Amount Withdrawn Successfully"}


@router.get("/{account_number}", response_model=list[TransactionResponse])
def transaction_history(account_number: str):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    return db.query(Transaction).filter(
        Transaction.account_id == account.account_id
    ).all()