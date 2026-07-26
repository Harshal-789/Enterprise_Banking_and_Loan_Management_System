from fastapi import FastAPI

from api.customer_api import router as customer_router
from api.branch_api import router as branch_router
from api.account_api import router as account_router
from api.transaction_api import router as transaction_router
from api.fund_transfer_api import router as fund_transfer_router
from api.loan_api import router as loan_router
from api.report_api import router as report_router


app = FastAPI(
    title="Enterprise Banking and Loan Management System API",
    description="""
Enterprise Banking and Loan Management System developed using
FastAPI, SQLAlchemy ORM, and MySQL.

This API provides endpoints for:

- Customer Management
- Branch Management
- Account Management
- Transaction Management
- Fund Transfer Management
- Loan Management
- Reports
""",
    version="1.0.0",
    contact={
        "name": "Enterprise Banking Team",
        "email": "support@enterprisebank.com"
    },
    license_info={
        "name": "Educational Project"
    }
)


@app.get(
    "/",
    tags=["Home"],
    summary="API Status",
    description="Checks whether the Enterprise Banking API is running."
)
def home():
    return {
        "status": "Success",
        "message": "Enterprise Banking and Loan Management System API is Running Successfully",
        "version": "1.0.0"
    }


@app.get(
    "/health",
    tags=["Health Check"],
    summary="Health Check",
    description="Returns the health status of the API."
)
def health():
    return {
        "status": "Healthy"
    }


app.include_router(customer_router)
app.include_router(branch_router)
app.include_router(account_router)
app.include_router(transaction_router)
app.include_router(fund_transfer_router)
app.include_router(loan_router)
app.include_router(report_router)