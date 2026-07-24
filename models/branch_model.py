from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Branch(Base):

    __tablename__ = "branches"

    branch_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    branch_name = Column(
        String(100),
        nullable=False
    )

    branch_code = Column(
        String(10),
        unique=True,
        nullable=False
    )

    city = Column(
        String(50),
        nullable=False
    )

    state = Column(
        String(50),
        nullable=False
    )

    manager_name = Column(
        String(100),
        nullable=False
    )

    branch_status = Column(
        String(20),
        default="Active"
    )

    def __repr__(self):

        return (
            f"Branch("
            f"ID={self.branch_id}, "
            f"Name={self.branch_name}, "
            f"City={self.city})"
        )