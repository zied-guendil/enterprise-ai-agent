from embeddings import load_embedding_model, generate_embeddings
from vector_store import get_collection


def search_documents(
    model,
    question,
    top_k=3,
    threshold=0.5
):

    # 1. Récupérer la collection ChromaDB
    collection = get_collection()

    # 2. Vectoriser uniquement la question
    question_embedding = generate_embeddings(
        model, [question]
    )

    # 3. Effectuer la recherche vectorielle
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=top_k,
        include=["documents", "distances", "metadatas"]
    )

    # 4. Filtrer les résultats
    selected_results = []

    for index in range(len(results["ids"][0])):

        distance = results["distances"][0][index]

        similarity = 1 - distance

        print(
            f"[DEBUG] {results['ids'][0][index]} "
            f"| Similarité : {similarity:.4f} "
            f"| Seuil : {threshold}"
        )

        if similarity >= threshold:

            selected_results.append({
                "id": results["ids"][0][index],
                "text": results["documents"][0][index],
                "score": similarity,
                "metadata": results["metadatas"][0][index]
            })

    return selected_results


if __name__ == "__main__":

    model = load_embedding_model()

    question = "Quel est le délai d'une intervention urgente ?"

    results = search_documents(model, question)

    print(f"Question : {question}")
    print(f"Nombre de chunks retenus : {len(results)}")

    for result in results:

        print(f"\nID : {result['id']}")
        print(f"Similarité : {result['score']:.4f}")
        print(f"Source : {result['metadata']['source']}")
        print(result["text"])