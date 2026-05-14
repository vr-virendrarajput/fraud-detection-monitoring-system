import uuid


def evaluate_transaction(transaction):

    frauds = []

    # Rule 1 — High Value Transaction
    if transaction.transaction_amount > 10000:

        frauds.append({
            "fraud_id": f"FRD-{uuid.uuid4().hex[:8]}",
            "fraud_type": "HIGH_VALUE_TRANSACTION",
            "fraud_reason":
                "Transaction amount exceeded 10,000 USD"
        })

    # Rule 2 — Multiple Login Attempts
    if transaction.login_attempts > 3:

        frauds.append({
            "fraud_id": f"FRD-{uuid.uuid4().hex[:8]}",
            "fraud_type": "MULTIPLE_FAILED_ATTEMPTS",
            "fraud_reason":
                "Multiple failed login attempts"
        })

    return frauds