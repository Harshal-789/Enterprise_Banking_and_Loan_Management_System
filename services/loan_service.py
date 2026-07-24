from datetime import date
import math

from database import SessionLocal

from models.customer_model import Customer
from models.loan_application_model import LoanApplication
from models.loan_model import Loan
from models.loan_repayment_model import LoanRepayment

from exceptions.custom_exception import (
    CustomerNotFoundException,
    LoanNotFoundException,
    InvalidAmountException
)

from utilities.logger_config import (
    application_logger,
    exception_logger
)


def calculate_emi(principal, annual_interest_rate, tenure):

    monthly_interest_rate = annual_interest_rate / (12 * 100)

    emi = (
        principal
        * monthly_interest_rate
        * math.pow(1 + monthly_interest_rate, tenure)
    ) / (
        math.pow(1 + monthly_interest_rate, tenure) - 1
    )

    return round(emi, 2)


def apply_loan():

    session = None

    try:

        session = SessionLocal()

        customer_id = int(input("Enter Customer ID: "))

        customer = session.query(Customer).filter(
            Customer.customer_id == customer_id
        ).first()

        if customer is None:
            raise CustomerNotFoundException("Customer not found.")

        loan_type = input("Enter Loan Type: ")
        loan_amount = float(input("Enter Loan Amount: "))
        interest_rate = float(input("Enter Interest Rate (%): "))
        loan_tenure = int(input("Enter Loan Tenure (Months): "))

        if loan_amount <= 0:
            raise InvalidAmountException("Invalid Loan Amount.")

        application = LoanApplication(
            customer_id=customer_id,
            loan_type=loan_type,
            loan_amount=loan_amount,
            interest_rate=interest_rate,
            loan_tenure=loan_tenure,
            application_date=date.today(),
            application_status="Pending"
        )

        session.add(application)
        session.commit()

        application_logger.info(
            f"Loan Application Submitted : {application.application_id}"
        )

        print("Loan Application Submitted Successfully.")
        print("Application ID :", application.application_id)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def approve_loan():

    session = None

    try:

        session = SessionLocal()

        application_id = int(input("Enter Application ID: "))

        application = session.query(LoanApplication).filter(
            LoanApplication.application_id == application_id
        ).first()

        if application is None:
            raise LoanNotFoundException("Loan Application not found.")

        if application.application_status == "Approved":
            print("Loan already approved.")
            return

        sanctioned_amount = float(
            input("Enter Sanctioned Amount: ")
        )

        emi = calculate_emi(
            sanctioned_amount,
            application.interest_rate,
            application.loan_tenure
        )

        loan = Loan(
            customer_id=application.customer_id,
            application_id=application.application_id,
            loan_type=application.loan_type,
            sanctioned_amount=sanctioned_amount,
            interest_rate=application.interest_rate,
            loan_tenure=application.loan_tenure,
            emi_amount=emi,
            remaining_amount=sanctioned_amount,
            loan_status="Active",
            approval_date=date.today()
        )

        application.application_status = "Approved"

        session.add(loan)

        session.commit()

        application_logger.info(
            f"Loan Approved : {loan.loan_id}"
        )

        print("Loan Approved Successfully.")
        print("Loan ID :", loan.loan_id)
        print("EMI :", emi)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def reject_loan():

    session = None

    try:

        session = SessionLocal()

        application_id = int(input("Enter Application ID: "))

        application = session.query(LoanApplication).filter(
            LoanApplication.application_id == application_id
        ).first()

        if application is None:
            raise LoanNotFoundException("Loan Application not found.")

        application.application_status = "Rejected"

        session.commit()

        application_logger.info(
            f"Loan Rejected : {application.application_id}"
        )

        print("Loan Rejected Successfully.")

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def record_emi_payment():

    session = None

    try:

        session = SessionLocal()

        loan_id = int(input("Enter Loan ID: "))

        loan = session.query(Loan).filter(
            Loan.loan_id == loan_id
        ).first()

        if loan is None:
            raise LoanNotFoundException("Loan not found.")

        payment = float(input("Enter EMI Amount: "))

        if payment <= 0:
            raise InvalidAmountException("Invalid Payment Amount.")

        if payment > loan.remaining_amount:
            payment = loan.remaining_amount

        loan.remaining_amount -= payment

        repayment = LoanRepayment(
            loan_id=loan.loan_id,
            payment_amount=payment,
            payment_date=date.today(),
            remaining_amount=loan.remaining_amount,
            payment_status="Paid"
        )

        session.add(repayment)

        if loan.remaining_amount == 0:
            loan.loan_status = "Closed"

        session.commit()

        application_logger.info(
            f"EMI Payment Recorded : Loan ID {loan.loan_id}"
        )

        print("EMI Payment Recorded Successfully.")
        print("Remaining Amount :", loan.remaining_amount)

    except Exception as e:

        if session:
            session.rollback()

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_pending_amount():

    session = None

    try:

        session = SessionLocal()

        loan_id = int(input("Enter Loan ID: "))

        loan = session.query(Loan).filter(
            Loan.loan_id == loan_id
        ).first()

        if loan is None:
            raise LoanNotFoundException("Loan not found.")

        print("\nLoan Details")
        print("----------------------------")
        print("Loan ID :", loan.loan_id)
        print("Customer ID :", loan.customer_id)
        print("Loan Type :", loan.loan_type)
        print("Remaining Amount :", loan.remaining_amount)
        print("Loan Status :", loan.loan_status)

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()


def view_all_loans():

    session = None

    try:

        session = SessionLocal()

        loans = session.query(Loan).all()

        if not loans:
            print("No Loans Found.")
            return

        for loan in loans:

            print({
                "Loan ID": loan.loan_id,
                "Customer ID": loan.customer_id,
                "Application ID": loan.application_id,
                "Loan Type": loan.loan_type,
                "Sanctioned Amount": loan.sanctioned_amount,
                "Interest Rate": loan.interest_rate,
                "Loan Tenure": loan.loan_tenure,
                "EMI": loan.emi_amount,
                "Remaining Amount": loan.remaining_amount,
                "Loan Status": loan.loan_status,
                "Approval Date": str(loan.approval_date)
            })

        application_logger.info("Viewed All Loans.")

    except Exception as e:

        exception_logger.exception(str(e))
        print("Error :", e)

    finally:

        if session:
            session.close()