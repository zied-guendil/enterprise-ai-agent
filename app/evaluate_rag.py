from config import TOP_K, SIMILARITY_THRESHOLD
from embeddings import load_embedding_model
from chroma_retrieval import search_documents


# Golden Dataset
EVALUATION_DATASET = [
    {
        "question": "Quel est le délai d'une intervention urgente ?",
        "expected": {
            "company_profile.txt::chunk_6"
        }
    },
    {
        "question": "Combien de jours de télétravail sont autorisés pour le personnel administratif ?",
        "expected": {
            "human_resources.txt::chunk_2"
        }
    },
    {
        "question": "Quels sont les équipements de protection obligatoires ?",
        "expected": {
            "security_policy.txt::chunk_1"
        }
    },
    {
        "question": "Quelle est la durée du contrat de maintenance ?",
        "expected": {
            "service_contract.pdf::page_1::chunk_1"
        }
    },
    {
        "question": "Quel est le tarif horaire d'une intervention technique et sa durée de garantie ?",
        "expected": {
            "company_profile.txt::chunk_7",
            "service_contract.pdf::page_1::chunk_3"
        }
    }
]


def evaluate_retrieval():

    model = load_embedding_model()

    precisions = []
    recalls = []
    reciprocal_ranks = []

    for item in EVALUATION_DATASET:

        results = search_documents(
            model=model,
            question=item["question"],
            top_k=TOP_K,
            threshold=SIMILARITY_THRESHOLD
        )

        retrieved_ids = [
            result["id"] for result in results
        ]

        expected_ids = item["expected"]

        # Identifier les chunks pertinents retrouvés
        relevant = set(retrieved_ids) & expected_ids

        # Precision@K : emplacements pertinents parmi K
        precision = len(relevant) / TOP_K

        # Recall@K
        recall = len(relevant) / len(expected_ids)

        # Reciprocal Rank
        reciprocal_rank = 0.0

        for rank, chunk_id in enumerate(
            retrieved_ids, start=1
        ):

            if chunk_id in expected_ids:

                reciprocal_rank = 1 / rank
                break

        precisions.append(precision)
        recalls.append(recall)
        reciprocal_ranks.append(reciprocal_rank)

        print(f"\nQuestion : {item['question']}")
        print(f"Precision@{TOP_K} : {precision:.4f}")
        print(f"Recall@{TOP_K} : {recall:.4f}")
        print(f"Reciprocal Rank : {reciprocal_rank:.4f}")

    total = len(EVALUATION_DATASET)

    print("\n--- ÉVALUATION GLOBALE DU RETRIEVAL ---")

    print(f"Nombre de questions : {total}")

    print(
        f"Mean Precision@{TOP_K} : "
        f"{sum(precisions) / total:.4f}"
    )

    print(
        f"Mean Recall@{TOP_K} : "
        f"{sum(recalls) / total:.4f}"
    )

    print(
        f"MRR : "
        f"{sum(reciprocal_ranks) / total:.4f}"
    )


if __name__ == "__main__":
    evaluate_retrieval()