import numpy as np

from chunking import load_chunks
from embeddings import load_embedding_model, generate_embeddings


# Calculer la similarité entre deux vecteurs
def cosine_similarity(vector_a, vector_b):
    dot_product = np.dot(vector_a, vector_b)

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


# Rechercher les chunks pertinents
def retrieve_chunks(
    model,
    question,
    chunks,
    embedding_matrix,
    top_k=3,
    threshold=0.5
):
    # Vectoriser la question
    question_embedding = generate_embeddings(
        model, [question]
    )[0]

    # Calculer les scores de similarité
    scores = [
        cosine_similarity(question_embedding, embedding)
        for embedding in embedding_matrix
    ]

    # Sélectionner les meilleurs indices
    top_indices = np.argsort(scores)[::-1][:top_k]

    # Filtrer et construire les résultats
    results = []

    for index in top_indices:
        if scores[index] >= threshold:
            results.append({
                "chunk_id": int(index + 1),
                "text": chunks[index],
                "score": float(scores[index])
            })

    return results


# Test du moteur de recherche
if __name__ == "__main__":

    chunks = load_chunks("data/company_profile.txt")

    model = load_embedding_model()

    embedding_matrix = generate_embeddings(model, chunks)

    question = "Quel est le délai d'une intervention urgente ?"

    results = retrieve_chunks(
        model,
        question,
        chunks,
        embedding_matrix
    )

    print(f"Question : {question}")
    print(f"Nombre de résultats : {len(results)}")

    for result in results:
        print(f"\nChunk : {result['chunk_id']}")
        print(f"Score : {result['score']:.4f}")
        print(result["text"])