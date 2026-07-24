from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date

from database import Base


class Customer(Base):

    __tablename__ = "customers"

    customer_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    first_name = Column(
        String(50),
        nullable=False
    )

    last_name = Column(
        String(50),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    phone = Column(
        String(10),
        unique=True,
        nullable=False
    )

    address = Column(
        String(200),
        nullable=False
    )

    aadhaar_number = Column(
        String(12),
        unique=True,
        nullable=False
    )

    pan_number = Column(
        String(10),
        unique=True,
        nullable=False
    )

    date_of_birth = Column(
        Date,
        nullable=False
    )

    kyc_status = Column(
        String(20),
        default="Pending"
    )

    customer_status = Column(
        String(20),
        default="Active"
    )

    def __repr__(self):

        return (
            f"Customer("
            f"ID={self.customer_id}, "
            f"Name={self.first_name} {self.last_name}, "
            f"Email={self.email})"
        )