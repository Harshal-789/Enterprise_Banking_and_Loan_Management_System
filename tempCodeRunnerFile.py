from fastapi import FastAPI

from api.customer_api import router as customer_router
from api.branch_api import router as branch_router

app = FastAPI(
    title="Enterprise Banking and Loan Management System API",
    version="1.0.0"
)

app.include_router(customer_router)
app.include_router(branch_router)