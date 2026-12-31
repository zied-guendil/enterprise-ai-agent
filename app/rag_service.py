from config import TOP_K, SIMILARITY_THRESHOLD

from chroma_retrieval import search_documents
from prompt_builder import build_context, build_system_prompt
from llm_service import generate_answer
from source_tracker import enrich_answer_with_sources


def ask_question(client, embedding_model, question):

    # 1. Rechercher les documents pertinents
    results = search_documents(
        model=embedding_model,
        question=question,
        top_k=TOP_K,
        threshold=SIMILARITY_THRESHOLD
    )

    # 2. Vérifier les résultats
    if not results:
        return "Aucune information pertinente trouvée."

    # 3. Construire le contexte documentaire
    context = build_context(results)

    print(f"\nContexte récupéré :\n{context}")

    # 4. Construire le prompt enrichi
    system_prompt = build_system_prompt(context)

    # 5. Générer la réponse avec le LLM
    answer = generate_answer(
        client=client,
        system_prompt=system_prompt,
        question=question
    )

    # 6. Enrichir la réponse avec les sources documentaires
    return enrich_answer_with_sources(answer, results)