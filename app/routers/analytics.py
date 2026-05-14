from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db

from app.models.transaction import Transaction
from app.models.fraud import Fraud


router = APIRouter()


@router.get("/channels")
def fraud_by_channel(
    db: Session = Depends(get_db)
):

    results = db.query(

        Transaction.channel,

        func.count(Fraud.id)

    ).join(

        Fraud,

        Transaction.transaction_id ==
        Fraud.transaction_id

    ).group_by(
        Transaction.channel
    ).all()

    response = []

    for row in results:

        response.append({
            "channel": row[0],
            "fraudCount": row[1]
        })

    return response


@router.get("/risky-accounts")
def risky_accounts(
    db: Session = Depends(get_db)
):

    results = db.query(Fraud).all()

    account_map = {}

    for fraud in results:

        if fraud.account_id not in account_map:

            account_map[fraud.account_id] = []

        account_map[fraud.account_id].append(
            fraud.transaction_id
        )

    response = []

    for account, transactions in account_map.items():

        response.append({

            "accountId": account,

            "transactionIds":
                list(set(transactions))
        })

    return response