from database import Base
from database import engine

from models.customer_model import Customer
from models.account_model import Account
from models.transaction_model import Transaction
from models.fund_transfer_model import FundTransfer
from models.loan_application_model import LoanApplication
from models.loan_model import Loan
from models.loan_repayment_model import LoanRepayment
from models.branch_model import Branch


def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")


if __name__ == "__main__":
    initialize_database()