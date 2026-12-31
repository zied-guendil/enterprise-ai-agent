from pathlib import Path

import pymupdf

from config import DOCUMENTS_PATH


# Charger un document TXT
def load_txt(file_path, directory):

    return [{
        "source": file_path.name,
        "path": file_path.relative_to(directory).as_posix(),
        "format": "txt",
        "page": 0,
        "content": file_path.read_text(encoding="utf-8")
    }]


# Charger un document PDF page par page
def load_pdf(file_path, directory):

    documents = []

    with pymupdf.open(file_path) as pdf:

        for page_number, page in enumerate(pdf, start=1):

            content = page.get_text()

            if not content.strip():
                continue

            documents.append({
                "source": file_path.name,
                "path": file_path.relative_to(directory).as_posix(),
                "format": "pdf",
                "page": page_number,
                "content": content
            })

    return documents


# Charger automatiquement tous les documents supportés
def load_documents(directory_path=DOCUMENTS_PATH):

    documents = []

    directory = Path(directory_path)

    for file_path in sorted(directory.rglob("*")):

        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()

        if extension == ".txt":

            documents.extend(
                load_txt(file_path, directory)
            )

        elif extension == ".pdf":

            documents.extend(
                load_pdf(file_path, directory)
            )

    return documents


if __name__ == "__main__":

    documents = load_documents()

    print(f"Nombre d'éléments chargés : {len(documents)}")

    for document in documents:

        print("\n------------------------------")
        print(f"Source : {document['source']}")
        print(f"Chemin : {document['path']}")
        print(f"Format : {document['format']}")
        print(f"Page : {document['page']}")
        print(f"Nombre de caractères : {len(document['content'])}")
        print(f"Aperçu : {document['content'][:100]}")