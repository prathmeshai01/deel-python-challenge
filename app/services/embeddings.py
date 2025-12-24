from sentence_transformers import SentenceTransformer, util
from app.utils.data_loader import load_transactions

model = SentenceTransformer("all-MiniLM-L6-v2")

def find_similar_transactions(query: str):
    transactions = load_transactions()

    descriptions = transactions["description"].astype(str).tolist()
    embeddings = model.encode(descriptions, convert_to_tensor=True)
    query_embedding = model.encode(query, convert_to_tensor=True)

    scores = util.cos_sim(query_embedding, embeddings)[0]

    results = []
    for idx, score in enumerate(scores):
        if score > 0.6:
            results.append({
                "id": transactions.iloc[idx]["id"],
                "description": transactions.iloc[idx]["description"],
                "similarity": round(float(score), 3)
            })

    results.sort(key=lambda x: x["similarity"], reverse=True)
    return results, len(query.split())
