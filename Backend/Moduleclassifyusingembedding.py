import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load local embedding model (free, runs locally)
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Embed all 5 module documents once at startup
module_names = ["finance", "inventory", "sales", "procurement", "hr_payroll"]
module_texts = [
    load_module_notes()[m] for m in module_names if m in load_module_notes()
]
module_embeddings = model.encode(module_texts)


def classify_module_by_embedding(ticket_text, threshold=0.35):
    ticket_emb = model.encode(ticket_text)
    # Calculate Cosine Similarities
    similarities = np.dot(module_embeddings, ticket_emb) / (
        np.linalg.norm(module_embeddings, axis=1) * np.linalg.norm(ticket_emb)
    )

    best_idx = np.argmax(similarities)
    best_score = similarities[best_idx]

    # If similarity score is too low, fallback to 'other'
    if best_score < threshold:
        return "other"
    return module_names[best_idx]