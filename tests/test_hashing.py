from hashing import compute_hash


def test_identical_texts_have_same_hash():

    text = "Une intervention urgente est réalisée en 1 heure."

    assert compute_hash(text) == compute_hash(text)


def test_different_texts_have_different_hashes():

    text1 = "Intervention urgente : 1 heure."
    text2 = "Intervention urgente : 2 heures."

    assert compute_hash(text1) != compute_hash(text2)


def test_hash_length():

    result = compute_hash("TechMaintenance")

    assert len(result) == 64


def test_empty_text_hash():

    result = compute_hash("")

    expected = (
        "e3b0c44298fc1c149afbf4c8996fb924"
        "27ae41e4649b934ca495991b7852b855"
    )

    assert result == expected