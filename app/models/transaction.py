from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime

from app.database import Base


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    transaction_id = Column(String, unique=True)

    account_id = Column(String)

    transaction_amount = Column(Float)

    transaction_date = Column(DateTime)

    transaction_type = Column(String)

    location = Column(String)

    device_id = Column(String)

    ip_address = Column(String)

    merchant_id = Column(String)

    channel = Column(String)

    customer_age = Column(Integer)

    customer_occupation = Column(String)

    transaction_duration = Column(Float)

    login_attempts = Column(Integer)

    account_balance = Column(Float)