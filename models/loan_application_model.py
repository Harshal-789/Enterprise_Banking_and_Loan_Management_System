from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from datetime import date

from database import Base


class LoanApplication(Base):

    __tablename__ = "loan_applications"

    application_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )

    loan_type = Column(
        String(50),
        nullable=False
    )

    loan_amount = Column(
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

    application_date = Column(
        Date,
        default=date.today
    )

    application_status = Column(
        String(20),
        default="Pending"
    )

    def __repr__(self):

        return (
            f"LoanApplication("
            f"ID={self.application_id}, "
            f"Customer={self.customer_id}, "
            f"Amount={self.loan_amount}, "
            f"Status={self.application_status})"
        )