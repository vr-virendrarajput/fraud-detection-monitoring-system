from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.transaction import Transaction
from app.models.fraud import Fraud

from app.services.fraud_engine import evaluate_transaction

from app.utils.logger import logger

import pandas as pd


router = APIRouter()


@router.post("/upload")
async def upload_transactions(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    df = pd.read_csv(file.file)

    inserted = 0

    fraud_count = 0

    for _, row in df.iterrows():

        transaction = Transaction(

            transaction_id=row["TransactionID"],

            account_id=row["AccountID"],

            transaction_amount=row["TransactionAmount"],

            transaction_date=row["TransactionDate"],

            transaction_type=row["TransactionType"],

            location=row["Location"],

            device_id=row["DeviceID"],

            ip_address=row["IP Address"],

            merchant_id=row["MerchantID"],

            channel=row["Channel"],

            customer_age=row["CustomerAge"],

            customer_occupation=row["CustomerOccupation"],

            transaction_duration=row["TransactionDuration"],

            login_attempts=row["LoginAttempts"],

            account_balance=row["AccountBalance"]
        )

        db.add(transaction)

        db.commit()

        db.refresh(transaction)

        inserted += 1

        frauds = evaluate_transaction(transaction)

        for fraud_item in frauds:

            fraud = Fraud(

                fraud_id=fraud_item["fraud_id"],

                transaction_id=transaction.transaction_id,

                account_id=transaction.account_id,

                fraud_type=fraud_item["fraud_type"],

                fraud_reason=fraud_item["fraud_reason"]
            )

            db.add(fraud)

            fraud_count += 1

        db.commit()

    logger.info("CSV uploaded successfully")

    return {
        "status": "success",
        "transactionsInserted": inserted,
        "fraudsDetected": fraud_count
    }


@router.get("/")
def get_transactions(

    channel: str = None,

    location: str = None,

    minAmount: float = None,

    skip: int = 0,

    limit: int = 10,

    db: Session = Depends(get_db)
):

    query = db.query(Transaction)

    if channel:

        query = query.filter(
            Transaction.channel == channel
        )

    if location:

        query = query.filter(
            Transaction.location == location
        )

    if minAmount:

        query = query.filter(
            Transaction.transaction_amount >= minAmount
        )

    transactions = query.offset(skip).limit(limit).all()

    return transactions