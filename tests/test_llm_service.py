from unittest.mock import MagicMock

from llm_service import generate_answer


def test_generate_answer():

    # 1. Simuler le client Groq
    mock_client = MagicMock()

    # 2. Simuler la réponse du LLM
    mock_client.chat.completions.create.return_value.choices[
        0
    ].message.content = "Le contrat dure 12 mois."

    # 3. Préparer les paramètres
    system_prompt = "Tu es un assistant professionnel."

    question = "Quelle est la durée du contrat ?"

    model = "openai/gpt-oss-20b"

    # 4. Appeler notre véritable fonction
    answer = generate_answer(
        client=mock_client,
        system_prompt=system_prompt,
        question=question,
        model=model
    )

    # 5. Vérifier la réponse
    assert answer == "Le contrat dure 12 mois."

    # 6. Vérifier les paramètres transmis à l'API
    mock_client.chat.completions.create.assert_called_once_with(
        model=model,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )