from document_loader import load_documents
from chunking import chunk_document
from embeddings import load_embedding_model, generate_embeddings
from vector_store import get_collection
from hashing import compute_hash


def index_documents():

    # 1. Charger les documents
    documents = load_documents("data/documents")

    print(f"Nombre d'éléments chargés : {len(documents)}")

    if not documents:
        print("Aucun document chargé. Indexation annulée.")
        return

    # 2. Récupérer les données déjà indexées
    collection = get_collection()

    existing_data = collection.get(
        include=["metadatas"]
    )

    existing_chunks = dict(
        zip(
            existing_data["ids"],
            existing_data["metadatas"]
        )
    )

    # 3. Initialiser les listes
    all_current_ids = set()

    chunks_to_index = []
    ids_to_index = []
    metadatas_to_index = []

    unchanged_count = 0

    # 4. Parcourir les documents
    for document in documents:

        chunks = chunk_document(document)

        for index, chunk in enumerate(chunks, start=1):

            # Construire l'identifiant unique
            if document["format"] == "pdf":

                chunk_id = (
                    f"{document['path']}"
                    f"::page_{document['page']}"
                    f"::chunk_{index}"
                )

            else:

                chunk_id = (
                    f"{document['path']}::chunk_{index}"
                )

            all_current_ids.add(chunk_id)

            # Calculer le hash du contenu
            content_hash = compute_hash(chunk)

            # Vérifier si le chunk existe déjà
            existing_metadata = existing_chunks.get(chunk_id)

            if (
                existing_metadata is not None
                and existing_metadata.get("hash") == content_hash
            ):

                unchanged_count += 1
                continue

            # Préparer les chunks nouveaux ou modifiés
            chunks_to_index.append(chunk)

            ids_to_index.append(chunk_id)

            metadatas_to_index.append({
                "source": document["source"],
                "path": document["path"],
                "format": document["format"],
                "page": document["page"],
                "chunk_id": index,
                "hash": content_hash
            })

    # Protection contre une extraction entièrement vide
    if not all_current_ids:
        print("Aucun chunk extrait. Indexation annulée.")
        return

    # 5. Générer uniquement les embeddings nécessaires
    if chunks_to_index:

        model = load_embedding_model()

        embeddings = generate_embeddings(
            model,
            chunks_to_index
        )

        collection.upsert(
            ids=ids_to_index,
            documents=chunks_to_index,
            embeddings=embeddings.tolist(),
            metadatas=metadatas_to_index
        )

    # 6. Identifier les chunks obsolètes
    obsolete_ids = (
        set(existing_chunks.keys()) - all_current_ids
    )

    if obsolete_ids:

        collection.delete(
            ids=list(obsolete_ids)
        )

    # 7. Afficher le bilan
    print("\n--- Bilan de l'indexation ---")

    print(f"Chunks inchangés : {unchanged_count}")
    print(f"Chunks nouveaux ou modifiés : {len(chunks_to_index)}")
    print(f"Chunks supprimés : {len(obsolete_ids)}")
    print(f"Total dans ChromaDB : {collection.count()}")


if __name__ == "__main__":
    index_documents()