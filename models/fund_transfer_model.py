from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from datetime import datetime

from database import Base


class FundTransfer(Base):

    __tablename__ = "fund_transfers"

    transfer_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    sender_account_id = Column(
        Integer,
        ForeignKey("accounts.account_id"),
        nullable=False
    )

    receiver_account_id = Column(
        Integer,
        ForeignKey("accounts.account_id"),
        nullable=False
    )

    transfer_reference = Column(
        String(30),
        unique=True,
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    transfer_date = Column(
        DateTime,
        default=datetime.now
    )

    transfer_status = Column(
        String(20),
        default="SUCCESS"
    )

    def __repr__(self):

        return (
            f"FundTransfer("
            f"ID={self.transfer_id}, "
            f"Reference={self.transfer_reference}, "
            f"Amount={self.amount})"
        )