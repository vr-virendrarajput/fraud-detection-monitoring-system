from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.fraud import Fraud


router = APIRouter()


@router.get("/")
def get_frauds(
    db: Session = Depends(get_db)
):

    frauds = db.query(Fraud).all()

    return {
        "status": "success",
        "count": len(frauds),
        "data": frauds
    }


@router.get("/{fraud_id}")
def get_fraud(
    fraud_id: str,
    db: Session = Depends(get_db)
):

    fraud = db.query(Fraud).filter(
        Fraud.fraud_id == fraud_id
    ).first()

    return {
        "status": "success",
        "data": fraud
    }


@router.get("/account/{account_id}")
def get_account_frauds(
    account_id: str,
    db: Session = Depends(get_db)
):

    frauds = db.query(Fraud).filter(
        Fraud.account_id == account_id
    ).all()

    return {
        "status": "success",
        "count": len(frauds),
        "data": frauds
    }