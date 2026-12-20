import json
import numpy as np
from sentence_transformers import SentenceTransformer

# Load local embedding model (Free, 0ms lag)
embedder = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_relevant_context(
    ticket_text, predicted_module, past_tickets, top_k=3
):
    # 1. Metadata Filtering: Filter past_tickets by predicted_module
    filtered_tickets = [
        t for t in past_tickets if t.get("module") == predicted_module
    ]

    # Fallback: If no tickets match module or module is 'other', search all past tickets
    if not filtered_tickets:
        filtered_tickets = past_tickets

    # 2. Vector Embedding & Cosine Similarity
    ticket_passages = [
        f"Ticket ID: {t['ticket_id']} | Problem: {t['subject']} {t['description']} | Solution: {t['solution']}"
        for t in filtered_tickets
    ]

    query_vec = embedder.encode(ticket_text)
    passage_vecs = embedder.encode(ticket_passages)

    similarities = np.dot(passage_vecs, query_vec) / (
        np.linalg.norm(passage_vecs, axis=1) * np.linalg.norm(query_vec)
    )

    # 3. Get Top K most relevant past tickets
    top_indices = np.argsort(similarities)[-top_k:][::-1]

    retrieved_sources = []
    for idx in top_indices:
        retrieved_sources.append(
            {
                "source_id": f"past_tickets.json:{filtered_tickets[idx]['ticket_id']}",
                "score": float(similarities[idx]),
                "data": filtered_tickets[idx],
            }
        )

    return retrieved_sources