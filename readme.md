# Enterprise Banking and Loan Management System

## Project Overview

The Enterprise Banking and Loan Management System is a Python-based console application developed using SQLAlchemy ORM and MySQL. The system simulates core banking operations such as customer management, account management, transactions, fund transfers, loan processing, and report generation.

The project follows an enterprise-level layered architecture consisting of Models, Services, Validations, Exception Handling, Logging, and Database Connectivity.

---

## Technologies Used

- Python 3.x
- MySQL
- SQLAlchemy ORM
- PyMySQL
- Logging Module
- Object-Oriented Programming (OOP)

---

## Project Architecture

```
Enterprise_Banking_and_Loan_Management_System/
│
├── database.py
├── database_initializer.py
├── main.py
│
├── models/
│   ├── customer_model.py
│   ├── branch_model.py
│   ├── account_model.py
│   ├── transaction_model.py
│   ├── fund_transfer_model.py
│   ├── loan_application_model.py
│   ├── loan_model.py
│   └── loan_repayment_model.py
│
├── services/
│   ├── customer_service.py
│   ├── account_service.py
│   ├── transaction_service.py
│   ├── fund_transfer_service.py
│   ├── loan_service.py
│   └── report_service.py
│
├── validations/
│   └── validation.py
│
├── exceptions/
│   └── custom_exception.py
│
├── utilities/
│   └── logger_config.py
│
├── logs/
│   ├── application.log
│   └── error.log
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Features

## Customer Management

- Register Customer
- Update Customer
- Search Customer
- View Customer Profile
- View All Customers
- Activate Customer
- Deactivate Customer

---

## Account Management

- Open Bank Account
- Link Account to Customer
- View Account Balance
- Freeze Account
- Activate Account
- View All Accounts

---

## Transaction Management

- Deposit Money
- Withdraw Money
- View Transaction History
- View Last N Transactions

---

## Fund Transfer

- Transfer Funds
- View Transfer History

---

## Loan Management

- Apply for Loan
- Approve Loan
- Reject Loan
- EMI Calculation
- EMI Payment
- View Pending Loan Amount
- View All Loans

---

## Reports

- Daily Transaction Report
- Account Balance Report
- Active Loan Report
- Defaulter Report
- Branch Wise Deposit Report
- Customer Summary Report

---

# Database Tables

The project uses the following database tables:

- customers
- branches
- accounts
- transactions
- fund_transfers
- loan_applications
- loans
- loan_repayments

---

# SQLAlchemy Concepts Used

- Declarative Base
- ORM Models
- CRUD Operations
- Session Management
- Foreign Keys
- Transactions
- Commit
- Rollback
- Exception Handling

---

# Logging

The application maintains two log files.

- application.log
- error.log

---

# Validations

The system validates:

- Email
- Phone Number
- Aadhaar Number
- PAN Number

---

# Exception Handling

Custom Exceptions include:

- CustomerNotFoundException
- AccountNotFoundException
- LoanNotFoundException
- InvalidAmountException
- InsufficientBalanceException

---

# How to Run

## Step 1

Clone the repository

```bash
git clone <repository_url>
```

---

## Step 2

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Step 3

Create the MySQL Database

```sql
CREATE DATABASE enterprise_bank_db;
```

---

## Step 4

Update the database credentials in

```
database.py
```

---

## Step 5

Create the database tables

```bash
python database_initializer.py
```

---

## Step 6

Run the application

```bash
python main.py
```

---

# Future Enhancements

- Branch Management Module
- User Authentication
- Password Encryption
- Role Based Access
- Interest Calculation Automation
- Account Statement Generation
- Email Notifications
- SMS Notifications
- REST API Integration
- Web Application using Flask/Django

---

# Contributors

- Harshal Chelikani
- Ishita
- Dimple
- Samarth
- Siddarth
- Nidhi

---

# License

This project is developed for educational purposes.