import uuid

def evaluate_transaction(transaction):

    frauds = []

    if transaction.transaction_amount > 10000:

        frauds.append({
            "fraud_id": f"FRD-{uuid.uuid4().hex[:8]}",
            "fraud_type": "HIGH_VALUE_TRANSACTION",
            "fraud_reason":
                "Transaction amount exceeded 10,000 USD"
        })

    if transaction.login_attempts > 3:

        frauds.append({
            "fraud_id": f"FRD-{uuid.uuid4().hex[:8]}",
            "fraud_type": "MULTIPLE_FAILED_ATTEMPTS",
            "fraud_reason":
                "Multiple failed login attempts"
        })

    return frauds