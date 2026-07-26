from fastapi import APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func

from database import SessionLocal

from models.customer_model import Customer
from models.account_model import Account
from models.loan_model import Loan
from models.branch_model import Branch
from models.loan_repayment_model import LoanRepayment

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/account-balances")
def account_balance_report():

    db: Session = next(get_db())

    accounts = db.query(Account).all()

    report = []

    for account in accounts:

        customer = db.query(Customer).filter(
            Customer.customer_id == account.customer_id
        ).first()

        report.append({
            "account_number": account.account_number,
            "customer_name": f"{customer.first_name} {customer.last_name}",
            "balance": account.balance
        })

    return report


@router.get("/customer-summary")
def customer_summary_report():

    db: Session = next(get_db())

    customers = db.query(Customer).all()

    summary = []

    for customer in customers:

        total_accounts = db.query(Account).filter(
            Account.customer_id == customer.customer_id
        ).count()

        total_balance = db.query(
            func.sum(Account.balance)
        ).filter(
            Account.customer_id == customer.customer_id
        ).scalar() or 0

        active_loans = db.query(Loan).filter(
            Loan.customer_id == customer.customer_id
        ).count()

        summary.append({
            "customer_id": customer.customer_id,
            "customer_name": f"{customer.first_name} {customer.last_name}",
            "total_accounts": total_accounts,
            "total_balance": total_balance,
            "active_loans": active_loans
        })

    return summary


@router.get("/branch-deposits")
def branch_wise_deposit_report():

    db: Session = next(get_db())

    branches = db.query(Branch).all()

    report = []

    for branch in branches:

        total_deposit = db.query(
            func.sum(Account.balance)
        ).filter(
            Account.branch_id == branch.branch_id
        ).scalar() or 0

        report.append({
            "branch_name": branch.branch_name,
            "branch_code": branch.branch_code,
            "city": branch.city,
            "total_deposit": total_deposit
        })

    return report


@router.get("/active-loans")
def active_loan_report():

    db: Session = next(get_db())

    loans = db.query(Loan).all()

    report = []

    for loan in loans:

        customer = db.query(Customer).filter(
            Customer.customer_id == loan.customer_id
        ).first()

        report.append({
            "loan_id": loan.loan_id,
            "customer_name": f"{customer.first_name} {customer.last_name}",
            "loan_type": loan.loan_type,
            "sanctioned_amount": loan.sanctioned_amount,
            "interest_rate": loan.interest_rate,
            "loan_status": loan.loan_status
        })

    return report


@router.get("/defaulters")
def defaulter_report():

    db: Session = next(get_db())

    repayments = db.query(LoanRepayment).all()

    report = []

    for repayment in repayments:

        if repayment.pending_amount > 0:

            loan = db.query(Loan).filter(
                Loan.loan_id == repayment.loan_id
            ).first()

            customer = db.query(Customer).filter(
                Customer.customer_id == loan.customer_id
            ).first()

            report.append({
                "customer_name": f"{customer.first_name} {customer.last_name}",
                "loan_id": loan.loan_id,
                "pending_amount": repayment.pending_amount
            })

    return report


@router.get("/daily-transactions")
def daily_transaction_report():

    db: Session = next(get_db())

    from models.transaction_model import Transaction

    transactions = db.query(Transaction).all()

    report = []

    for transaction in transactions:

        account = db.query(Account).filter(
            Account.account_id == transaction.account_id
        ).first()

        report.append({
            "transaction_id": transaction.transaction_id,
            "account_number": account.account_number,
            "transaction_type": transaction.transaction_type,
            "amount": transaction.amount,
            "transaction_date": transaction.transaction_date
        })

    return report