from pathlib import Path

from vector_store import get_collection


# Consulter les documents indexés
def list_indexed_documents():

    collection = get_collection()

    results = collection.get(
        include=["metadatas"]
    )

    documents = {}

    for metadata in results["metadatas"] or []:

        if not metadata:
            continue

        source = metadata.get(
            "source", "Source inconnue"
        )

        path = metadata.get("path", source)

        file_format = metadata.get(
            "format",
            Path(source).suffix.lstrip(".")
        )

        if path not in documents:

            documents[path] = {
                "document": source,
                "format": file_format.upper(),
                "chunks": 0
            }

        documents[path]["chunks"] += 1

    return sorted(
        documents.values(),
        key=lambda document: document["document"]
    )


# Test du service
if __name__ == "__main__":

    documents = list_indexed_documents()

    print(f"Nombre de documents : {len(documents)}")

    for document in documents:

        print(
            f"{document['document']} | "
            f"{document['format']} | "
            f"{document['chunks']} chunks"
        )