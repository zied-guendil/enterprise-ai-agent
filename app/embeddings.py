import numpy as np

from fastembed import TextEmbedding
from config import EMBEDDING_MODEL


def load_embedding_model():

    return TextEmbedding(
        model_name=EMBEDDING_MODEL,
        threads=2
    )


def generate_embeddings(model, texts):

    embeddings = list(model.embed(texts))

    return np.array(embeddings)


if __name__ == "__main__":

    model = load_embedding_model()

    texts = [
        "Une intervention urgente est réalisée en 1 heure.",
        "Le contrat de maintenance dure 12 mois."
    ]

    embeddings = generate_embeddings(model, texts)

    print(f"Modèle : {EMBEDDING_MODEL}")
    print(f"Dimensions : {embeddings.shape}")