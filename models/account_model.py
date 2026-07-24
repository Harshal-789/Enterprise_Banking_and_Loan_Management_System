from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from database import Base


class Account(Base):

    __tablename__ = "accounts"

    account_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    account_number = Column(
        String(20),
        unique=True,
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )

    branch_id = Column(
        Integer,
        ForeignKey("branches.branch_id"),
        nullable=False
    )

    account_type = Column(
        String(20),
        nullable=False
    )

    balance = Column(
        Float,
        default=0.0
    )

    account_status = Column(
        String(20),
        default="Active"
    )

    opening_date = Column(
        Date,
        nullable=False
    )

    def __repr__(self):

        return (
            f"Account("
            f"ID={self.account_id}, "
            f"Account Number={self.account_number}, "
            f"Balance={self.balance})"
        )