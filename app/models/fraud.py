from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database import Base


class Fraud(Base):

    __tablename__ = "frauds"

    id = Column(Integer, primary_key=True, index=True)

    fraud_id = Column(String, unique=True)

    transaction_id = Column(String)

    account_id = Column(String)

    fraud_type = Column(String)

    fraud_reason = Column(String)

    fraud_timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )