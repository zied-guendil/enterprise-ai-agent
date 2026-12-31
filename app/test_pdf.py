import pymupdf

file_path = "data/documents/service_contract.pdf"


def split_pdf_sections(text):

    chunks = []
    current_section = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        # Ignorer le pied de page de notre PDF de démonstration
        if line.startswith("Document métier fictif"):
            break

        # Détecter un titre de section
        if line.isupper():

            # Enregistrer la section précédente
            if current_section:
                chunks.append("\n".join(current_section))

            # Commencer une nouvelle section
            current_section = [line]

        elif current_section:

            # Ajouter le contenu à la section actuelle
            current_section.append(line)

    # Enregistrer la dernière section
    if current_section:
        chunks.append("\n".join(current_section))

    return chunks


with pymupdf.open(file_path) as document:

    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        chunks = split_pdf_sections(text)

        print(f"\nPage : {page_number}")
        print(f"Nombre de chunks : {len(chunks)}")

        for index, chunk in enumerate(chunks, start=1):

            print(f"\n--- Chunk {index} ---")
            print(chunk)