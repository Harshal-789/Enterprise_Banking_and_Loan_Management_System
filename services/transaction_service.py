from datetime import datetime
import random

from database import SessionLocal
from models.account_model import Account
from models.transaction_model import Transaction

from exceptions.custom_exception import (
    AccountNotFoundException,
    InsufficientBalanceException,
    InvalidAmountException
)

from utilities.logger_config import (
    application_logger,
    exception_logger
)


def generate_transaction_reference():

    return "TXN" + datetime.now().strftime("%Y%m%d%H%M%S") + str(random.randint(100, 999))


def validate_sufficient_balance(account, amount):

    if account.balance < amount:
        raise InsufficientBalanceException("Insufficient Balance.")


def deposit_money():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")
        amount = float(input("Enter Deposit Amount: "))

        if amount <= 0:
            raise InvalidAmountException("Amount should be greater than zero.")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        account.balance += amount

        transaction = Transaction(
            account_id=account.account_id,
            transaction_reference=generate_transaction_reference(),
            transaction_type="Deposit",
            amount=amount,
            balance_after_transaction=account.balance
        )

        session.add(transaction)

        session.commit()

        application_logger.info(
            f"Deposit Successful : {transaction.transaction_reference}"
        )

        print("Amount Deposited Successfully.")
        print("Available Balance :", account.balance)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def withdraw_money():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")
        amount = float(input("Enter Withdrawal Amount: "))

        if amount <= 0:
            raise InvalidAmountException("Amount should be greater than zero.")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        validate_sufficient_balance(account, amount)

        account.balance -= amount

        transaction = Transaction(
            account_id=account.account_id,
            transaction_reference=generate_transaction_reference(),
            transaction_type="Withdraw",
            amount=amount,
            balance_after_transaction=account.balance
        )

        session.add(transaction)

        session.commit()

        application_logger.info(
            f"Withdrawal Successful : {transaction.transaction_reference}"
        )

        print("Amount Withdrawn Successfully.")
        print("Available Balance :", account.balance)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_transaction_history():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        transactions = session.query(Transaction).filter(
            Transaction.account_id == account.account_id
        ).all()

        if not transactions:
            print("No Transactions Found.")
            return

        for transaction in transactions:

            print({
                "Transaction ID": transaction.transaction_id,
                "Reference": transaction.transaction_reference,
                "Transaction Type": transaction.transaction_type,
                "Amount": transaction.amount,
                "Balance After Transaction": transaction.balance_after_transaction,
                "Transaction Date": str(transaction.transaction_date)
            })

        application_logger.info(
            f"Viewed Transaction History : {account.account_number}"
        )

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_last_n_transactions():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")
        limit = int(input("Enter Number of Transactions: "))

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        transactions = session.query(Transaction).filter(
            Transaction.account_id == account.account_id
        ).order_by(
            Transaction.transaction_date.desc()
        ).limit(limit).all()

        if not transactions:
            print("No Transactions Found.")
            return

        for transaction in transactions:

            print({
                "Transaction ID": transaction.transaction_id,
                "Reference": transaction.transaction_reference,
                "Transaction Type": transaction.transaction_type,
                "Amount": transaction.amount,
                "Balance After Transaction": transaction.balance_after_transaction,
                "Transaction Date": str(transaction.transaction_date)
            })

        application_logger.info(
            f"Viewed Last {limit} Transactions : {account.account_number}"
        )

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()