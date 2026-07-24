from datetime import date
import random

from database import SessionLocal
from models.account_model import Account
from models.customer_model import Customer
from models.branch_model import Branch

from exceptions.custom_exception import (
    CustomerNotFoundException,
    AccountNotFoundException
)

from utilities.logger_config import (
    application_logger,
    exception_logger
)


def generate_account_number():

    return "ACC" + str(random.randint(1000000000, 9999999999))


def open_account():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))
        branch_id = int(input("Enter Branch ID: "))
        account_type = input("Enter Account Type (Savings/Current): ")

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        branch = session.query(Branch).filter(
            Branch.branch_id == branch_id
        ).first()

        if branch is None:
            raise Exception("Branch not found.")

        balance = float(input("Enter Initial Deposit Amount: "))

        account = Account(
            account_number=generate_account_number(),
            customer_id=customer_id,
            branch_id=branch_id,
            account_type=account_type,
            balance=balance,
            account_status="Active",
            opening_date=date.today()
        )

        session.add(account)
        session.commit()

        application_logger.info(
            f"Account Created Successfully. Account ID: {account.account_id}"
        )

        print("Account Created Successfully.")
        print("Account Number:", account.account_number)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


def link_account_to_customer():

    print("Account is automatically linked to the customer during account creation.")


def view_account_balance():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        print("\nAccount Details")
        print("-" * 40)
        print(f"Account Number : {account.account_number}")
        print(f"Account Type   : {account.account_type}")
        print(f"Balance        : ₹{account.balance}")
        print(f"Status         : {account.account_status}")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


def freeze_account():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        account.account_status = "Frozen"

        session.commit()

        application_logger.info(
            f"Account Frozen: {account.account_number}"
        )

        print("Account Frozen Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


def activate_account():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        account.account_status = "Active"

        session.commit()

        application_logger.info(
            f"Account Activated: {account.account_number}"
        )

        print("Account Activated Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()


def view_all_accounts():

    session = None

    try:

        session = SessionLocal()

        accounts = session.query(Account).all()

        if not accounts:
            print("No Accounts Found.")
            return

        for account in accounts:

            print({
                "Account ID": account.account_id,
                "Account Number": account.account_number,
                "Customer ID": account.customer_id,
                "Branch ID": account.branch_id,
                "Account Type": account.account_type,
                "Balance": account.balance,
                "Status": account.account_status,
                "Opening Date": str(account.opening_date)
            })

        application_logger.info("Viewed All Accounts.")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error:", e)

    finally:

        if session:
            session.close()