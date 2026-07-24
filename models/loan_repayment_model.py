from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import String
from sqlalchemy import ForeignKey

from datetime import date

from database import Base


class LoanRepayment(Base):

    __tablename__ = "loan_repayments"

    repayment_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    loan_id = Column(
        Integer,
        ForeignKey("loans.loan_id"),
        nullable=False
    )

    payment_amount = Column(
        Float,
        nullable=False
    )

    payment_date = Column(
        Date,
        default=date.today
    )

    remaining_amount = Column(
        Float,
        nullable=False
    )

    payment_status = Column(
        String(20),
        default="Paid"
    )

    def __repr__(self):

        return (
            f"LoanRepayment("
            f"ID={self.repayment_id}, "
            f"Loan ID={self.loan_id}, "
            f"Amount={self.payment_amount})"
        )