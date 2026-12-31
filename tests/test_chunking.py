from chunking import (
    split_text,
    split_pdf_sections,
    chunk_document,
    load_chunks
)


# =====================================
# Tests du découpage TXT
# =====================================

def test_split_text_multiple_paragraphs():

    text = "Premier paragraphe.\n\nDeuxième paragraphe."

    chunks = split_text(text)

    assert len(chunks) == 2

    assert chunks == [
        "Premier paragraphe.",
        "Deuxième paragraphe."
    ]


def test_split_text_empty():

    assert split_text("") == []


def test_split_text_ignore_empty_chunks():

    text = "Premier paragraphe.\n\n\n\nDeuxième paragraphe."

    chunks = split_text(text)

    assert len(chunks) == 2


def test_split_text_remove_spaces():

    text = "  Premier paragraphe.  \n\n  Deuxième paragraphe.  "

    chunks = split_text(text)

    assert chunks == [
        "Premier paragraphe.",
        "Deuxième paragraphe."
    ]


# =====================================
# Tests du découpage PDF
# =====================================

def test_split_pdf_sections():

    text = (
        "DURÉE DU CONTRAT\n"
        "Le contrat dure 12 mois.\n"
        "CONDITIONS DE PAIEMENT\n"
        "Le paiement doit être effectué sous 30 jours."
    )

    chunks = split_pdf_sections(text)

    assert len(chunks) == 2

    assert chunks[0] == (
        "DURÉE DU CONTRAT\n"
        "Le contrat dure 12 mois."
    )

    assert chunks[1] == (
        "CONDITIONS DE PAIEMENT\n"
        "Le paiement doit être effectué sous 30 jours."
    )


def test_split_pdf_ignore_footer():

    text = (
        "GARANTIE DES INTERVENTIONS\n"
        "La garantie dure 6 mois.\n"
        "Document métier fictif - Démonstration RAG\n"
        "1 / 1"
    )

    chunks = split_pdf_sections(text)

    assert len(chunks) == 1

    assert chunks[0] == (
        "GARANTIE DES INTERVENTIONS\n"
        "La garantie dure 6 mois."
    )


# =====================================
# Tests de sélection de stratégie
# =====================================

def test_chunk_document_txt():

    document = {
        "format": "txt",
        "content": "Premier paragraphe.\n\nDeuxième paragraphe."
    }

    chunks = chunk_document(document)

    assert chunks == [
        "Premier paragraphe.",
        "Deuxième paragraphe."
    ]


def test_chunk_document_pdf():

    document = {
        "format": "pdf",
        "content": (
            "GARANTIE\n"
            "La garantie dure 6 mois."
        )
    }

    chunks = chunk_document(document)

    assert chunks == [
        "GARANTIE\nLa garantie dure 6 mois."
    ]


def test_chunk_document_pdf_fallback():

    document = {
        "format": "pdf",
        "content": "Premier paragraphe.\n\nDeuxième paragraphe."
    }

    chunks = chunk_document(document)

    assert chunks == [
        "Premier paragraphe.",
        "Deuxième paragraphe."
    ]


# =====================================
# Test de chargement depuis un fichier
# =====================================

def test_load_chunks(tmp_path):

    file_path = tmp_path / "test_document.txt"

    file_path.write_text(
        "Premier paragraphe.\n\nDeuxième paragraphe.",
        encoding="utf-8"
    )

    chunks = load_chunks(file_path)

    assert chunks == [
        "Premier paragraphe.",
        "Deuxième paragraphe."
    ]