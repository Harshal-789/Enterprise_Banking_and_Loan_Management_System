from pydantic import BaseModel


class AccountBalanceReport(BaseModel):
    account_number: str
    customer_name: str
    balance: float


class BranchDepositReport(BaseModel):
    branch_name: str
    total_deposit: float


class ActiveLoanReport(BaseModel):
    customer_name: str
    loan_type: str
    sanctioned_amount: float


class CustomerSummaryReport(BaseModel):
    customer_name: str
    total_accounts: int
    total_balance: float
    active_loans: int