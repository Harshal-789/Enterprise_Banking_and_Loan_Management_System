from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from models.account_model import Account
from schemas.account_schema import AccountCreate, AccountResponse

router = APIRouter(
    prefix="/accounts",
    tags=["Account Management"]
)

@router.get("/")
def get_accounts():
    return {
        "message": "Account API Working"
    }


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=AccountResponse)
def create_account(account: AccountCreate):

    db: Session = next(get_db())

    new_account = Account(
        customer_id=account.customer_id,
        branch_id=account.branch_id,
        account_type=account.account_type,
        balance=account.initial_deposit
    )

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


@router.get("/", response_model=list[AccountResponse])
def get_all_accounts():

    db: Session = next(get_db())

    return db.query(Account).all()


@router.get("/{account_number}", response_model=AccountResponse)
def get_account(account_number: str):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    return account


@router.put("/{account_number}/freeze")
def freeze_account(account_number: str):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    account.account_status = "Frozen"

    db.commit()

    return {"message": "Account Frozen Successfully"}


@router.put("/{account_number}/activate")
def activate_account(account_number: str):

    db: Session = next(get_db())

    account = db.query(Account).filter(
        Account.account_number == account_number
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    account.account_status = "Active"

    db.commit()

    return {"message": "Account Activated Successfully"}