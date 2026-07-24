from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from datetime import date

from database import Base


class Loan(Base):

    __tablename__ = "loans"

    loan_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )

    application_id = Column(
        Integer,
        ForeignKey("loan_applications.application_id"),
        nullable=False
    )

    loan_type = Column(
        String(50),
        nullable=False
    )

    sanctioned_amount = Column(
        Float,
        nullable=False
    )

    interest_rate = Column(
        Float,
        nullable=False
    )

    loan_tenure = Column(
        Integer,
        nullable=False
    )

    emi_amount = Column(
        Float,
        nullable=False
    )

    remaining_amount = Column(
        Float,
        nullable=False
    )

    loan_status = Column(
        String(20),
        default="Active"
    )

    approval_date = Column(
        Date,
        default=date.today
    )

    def __repr__(self):

        return (
            f"Loan("
            f"ID={self.loan_id}, "
            f"Customer={self.customer_id}, "
            f"Amount={self.sanctioned_amount}, "
            f"Status={self.loan_status})"
        )