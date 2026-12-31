from dotenv import load_dotenv

from embeddings import load_embedding_model
from llm_service import create_llm_client

from agent_service import (
    create_routing_model,
    build_agent_graph
)


def main():

    # 1. Charger la configuration
    load_dotenv()

    # 2. Initialiser les modèles
    client = create_llm_client()
    routing_model = create_routing_model()

    print("Chargement du modèle d'embedding...")
    embedding_model = load_embedding_model()

    # 3. Initialiser le workflow agentique
    agent = build_agent_graph(
        routing_model=routing_model,
        client=client,
        embedding_model=embedding_model
    )

    print("\nBienvenue chez TechMaintenance.")
    print("Enterprise AI Agent")
    print("Tapez 'exit' pour quitter.")

    # 4. Boucle interactive
    while True:

        question = input(
            "\nPosez votre question : "
        ).strip()

        if question.lower() == "exit":
            print("Au revoir !")
            break

        if not question:
            print("Veuillez saisir une demande.")
            continue

        # 5. Exécuter le workflow LangGraph
        result = agent.invoke({
            "question": question
        })

        # 6. Afficher le résultat
        print(f"\nIntention : {result['intent']}")
        print(f"\nAssistant : {result['answer']}")


if __name__ == "__main__":
    main()