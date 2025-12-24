from app.utils.data_loader import load_users, load_transactions

def match_users(transaction_id: str):
    users = load_users()
    transactions = load_transactions()

    transaction_id = transaction_id.strip()

    txn = transactions[transactions["id"] == transaction_id]
    if txn.empty:
        return []

    description = txn.iloc[0]["description"]

    matches = []
    for _, user in users.iterrows():
        full_name = f"{user['first_name']} {user['last_name']}".strip()
        if user["first_name"] in description or user["last_name"] in description:
            matches.append({
                "id": user["id"],
                "match_metric": 0.8
            })

    return matches
