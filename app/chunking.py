from pathlib import Path
from document_loader import load_documents


# Stratégie 1 : découpage par paragraphes
def split_text(text):

    chunks = text.split("\n\n")

    return [
        chunk.strip()
        for chunk in chunks
        if chunk.strip()
    ]


# Stratégie 2 : découpage PDF par sections
def split_pdf_sections(text):

    chunks = []
    current_section = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        # Ignorer le pied de page de notre PDF fictif
        if line.startswith("Document métier fictif"):
            break

        # Détecter un titre de section
        if line.isupper():

            if current_section:
                chunks.append("\n".join(current_section))

            current_section = [line]

        elif current_section:

            current_section.append(line)

    # Enregistrer la dernière section
    if current_section:
        chunks.append("\n".join(current_section))

    return chunks


# Sélectionner la stratégie de chunking
def chunk_document(document):

    text = document["content"]
    document_format = document["format"]

    if document_format == "pdf":

        chunks = split_pdf_sections(text)

        if chunks:
            return chunks

    # Stratégie par défaut
    return split_text(text)


# Compatibilité avec notre ancien code
def load_chunks(file_path):

    document = Path(file_path).read_text(encoding="utf-8")

    return split_text(document)


# Tester le chunking multiformat
if __name__ == "__main__":

    documents = load_documents("data/documents")

    total_chunks = 0

    for document in documents:

        chunks = chunk_document(document)

        print(f"\nSource : {document['source']}")
        print(f"Format : {document['format']}")
        print(f"Page : {document['page']}")
        print(f"Nombre de chunks : {len(chunks)}")

        total_chunks += len(chunks)

        for index, chunk in enumerate(chunks, start=1):

            print(f"\n--- Chunk {index} ---")
            print(chunk)

    print(f"\nNombre total de chunks : {total_chunks}")