import chromadb

from config import CHROMA_DB_PATH, COLLECTION_NAME


def get_collection():

    client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        configuration={
            "hnsw": {
                "space": "cosine"
            }
        }
    )

    return collection


if __name__ == "__main__":

    collection = get_collection()

    print("Connexion à ChromaDB réussie.")
    print(f"Collection : {collection.name}")
    print(f"Nombre de documents : {collection.count()}")