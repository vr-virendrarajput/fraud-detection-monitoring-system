from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.transaction import Transaction


router = APIRouter()


@router.get("/{account_id}/summary")
def account_summary(
    account_id: str,
    db: Session = Depends(get_db)
):

    transactions = db.query(Transaction).filter(
        Transaction.account_id == account_id
    ).all()

    return {

        "accountId": account_id,

        "transactions": list(set([
            t.transaction_id for t in transactions
        ])),

        "ipAddresses": list(set([
            t.ip_address for t in transactions
        ])),

        "deviceIds": list(set([
            t.device_id for t in transactions
        ]))
    }