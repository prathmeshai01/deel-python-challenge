from fastapi import FastAPI
from app.services.matcher import match_users
from app.services.embeddings import find_similar_transactions

app = FastAPI(title="Deel Payment Matching API")

@app.get("/match-users/{transaction_id}")
def match_transaction(transaction_id: str):
    users = match_users(transaction_id)
    return {
        "users": users,
        "total_number_of_matches": len(users)
    }

@app.get("/similar-transactions/")
def similar_transactions(query: str):
    transactions, tokens = find_similar_transactions(query)
    return {
        "transactions": transactions,
        "total_number_of_tokens_used": tokens
    }
