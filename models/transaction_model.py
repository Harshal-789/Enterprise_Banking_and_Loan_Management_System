from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from datetime import datetime

from database import Base


class Transaction(Base):

    __tablename__ = "transactions"

    transaction_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    account_id = Column(
        Integer,
        ForeignKey("accounts.account_id"),
        nullable=False
    )

    transaction_reference = Column(
        String(30),
        unique=True,
        nullable=False
    )

    transaction_type = Column(
        String(20),
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    balance_after_transaction = Column(
        Float,
        nullable=False
    )

    transaction_date = Column(
        DateTime,
        default=datetime.now
    )

    def __repr__(self):

        return (
            f"Transaction("
            f"ID={self.transaction_id}, "
            f"Reference={self.transaction_reference}, "
            f"Type={self.transaction_type}, "
            f"Amount={self.amount})"
        )