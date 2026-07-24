from datetime import datetime
import random

from database import SessionLocal

from models.account_model import Account
from models.transaction_model import Transaction
from models.fund_transfer_model import FundTransfer

from exceptions.custom_exception import (
    AccountNotFoundException,
    InsufficientBalanceException,
    InvalidAmountException
)

from utilities.logger_config import (
    application_logger,
    exception_logger
)


def generate_transfer_reference():

    return "TRF" + datetime.now().strftime("%Y%m%d%H%M%S") + str(random.randint(100, 999))


def validate_accounts(sender_account, receiver_account):

    if sender_account is None:
        raise AccountNotFoundException("Sender account not found.")

    if receiver_account is None:
        raise AccountNotFoundException("Receiver account not found.")


def rollback_transfer(session):

    session.rollback()


def transfer_funds():

    session = None

    try:

        session = SessionLocal()

        sender_account_number = input("Enter Sender Account Number: ")
        receiver_account_number = input("Enter Receiver Account Number: ")
        amount = float(input("Enter Transfer Amount: "))

        if amount <= 0:
            raise InvalidAmountException("Amount should be greater than zero.")

        sender_account = session.query(Account).filter(
            Account.account_number == sender_account_number
        ).first()

        receiver_account = session.query(Account).filter(
            Account.account_number == receiver_account_number
        ).first()

        validate_accounts(sender_account, receiver_account)

        if sender_account.account_number == receiver_account.account_number:
            raise Exception("Sender and Receiver accounts cannot be the same.")

        if sender_account.balance < amount:
            raise InsufficientBalanceException("Insufficient Balance.")

        sender_account.balance -= amount
        receiver_account.balance += amount

        transfer_reference = generate_transfer_reference()

        sender_transaction = Transaction(
            account_id=sender_account.account_id,
            transaction_reference=transfer_reference + "D",
            transaction_type="Transfer Debit",
            amount=amount,
            balance_after_transaction=sender_account.balance
        )

        receiver_transaction = Transaction(
            account_id=receiver_account.account_id,
            transaction_reference=transfer_reference + "C",
            transaction_type="Transfer Credit",
            amount=amount,
            balance_after_transaction=receiver_account.balance
        )

        transfer = FundTransfer(
            sender_account_id=sender_account.account_id,
            receiver_account_id=receiver_account.account_id,
            transfer_reference=transfer_reference,
            amount=amount,
            transfer_status="SUCCESS"
        )

        session.add(sender_transaction)
        session.add(receiver_transaction)
        session.add(transfer)

        session.commit()

        application_logger.info(
            f"Fund Transfer Successful : {transfer.transfer_reference}"
        )

        print("Fund Transfer Successful.")

    except Exception as e:

        if session:
            rollback_transfer(session)

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_transfer_history():

    session = None

    try:

        session = SessionLocal()

        account_number = input("Enter Account Number: ")

        account = session.query(Account).filter(
            Account.account_number == account_number
        ).first()

        if account is None:
            raise AccountNotFoundException("Account not found.")

        transfers = session.query(FundTransfer).filter(
            (FundTransfer.sender_account_id == account.account_id) |
            (FundTransfer.receiver_account_id == account.account_id)
        ).all()

        if not transfers:
            print("No Transfer History Found.")
            return

        for transfer in transfers:

            print({
                "Transfer ID": transfer.transfer_id,
                "Sender Account ID": transfer.sender_account_id,
                "Receiver Account ID": transfer.receiver_account_id,
                "Reference": transfer.transfer_reference,
                "Amount": transfer.amount,
                "Transfer Date": str(transfer.transfer_date),
                "Status": transfer.transfer_status
            })

        application_logger.info(
            f"Viewed Transfer History : {account.account_number}"
        )

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()