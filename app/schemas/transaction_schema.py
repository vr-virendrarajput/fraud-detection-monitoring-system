from pydantic import BaseModel
from datetime import datetime

class TransactionResponse(BaseModel):

    transaction_id: str
    account_id: str
    transaction_amount: float
    transaction_date: datetime
    transaction_type: str
    location: str
    device_id: str
    ip_address: str
    merchant_id: str
    channel: str
    customer_age: int
    customer_occupation: str
    transaction_duration: float
    login_attempts: int
    account_balance: float

    class Config:
        orm_mode = True