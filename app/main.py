import uvicorn

from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers import (
    transactions,
    frauds,
    accounts,
    analytics
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fraud Detection System"
)

app.include_router(
    transactions.router,
    prefix="/transactions",
    tags=["Transactions"]
)

app.include_router(
    frauds.router,
    prefix="/frauds",
    tags=["Frauds"]
)

app.include_router(
    accounts.router,
    prefix="/accounts",
    tags=["Accounts"]
)

app.include_router(
    analytics.router,
    prefix="/analytics",
    tags=["Analytics"]
)


@app.get("/")
def home():

    return {
        "message":
        "Fraud Detection System Running"
    }


if __name__ == "__main__":

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )