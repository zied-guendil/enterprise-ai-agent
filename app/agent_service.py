from typing import TypedDict, NotRequired

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

from config import GROQ_MODEL
from embeddings import load_embedding_model
from llm_service import create_llm_client
from rag_service import ask_question
from ticket_service import create_ticket


# Etat partagé entre les nœuds
class AgentState(TypedDict):

    question: str
    intent: NotRequired[str]
    answer: NotRequired[str]


# Initialiser le modèle de classification
def create_routing_model():

    load_dotenv()

    return ChatGroq(
        model=GROQ_MODEL,
        temperature=0
    )


# Identifier l'intention
def classify_intent(model, question):

    system_prompt = """
Tu es un routeur intelligent pour l'entreprise TechMaintenance.

Identifie l'intention de l'utilisateur parmi :

- RAG : question concernant l'entreprise,
  ses services, ses documents ou ses procédures.

- TICKET : demande explicite de création d'un ticket
  ou d'une demande d'intervention.

- OUT_OF_SCOPE : demande étrangère aux activités
  de l'entreprise.

Réponds uniquement par une des trois valeurs :
RAG, TICKET ou OUT_OF_SCOPE.
"""

    response = model.invoke([
        ("system", system_prompt),
        ("human", question)
    ])

    intent = str(response.content).strip().upper()

    if intent not in ["RAG", "TICKET", "OUT_OF_SCOPE"]:
        return "UNKNOWN"

    return intent


# Construire le workflow LangGraph
def build_agent_graph(routing_model, client, embedding_model):

    # Nœud 1 : classification
    def classify_node(state):

        intent = classify_intent(
            routing_model,
            state["question"]
        )

        return {"intent": intent}

    # Nœud 2 : recherche documentaire
    def rag_node(state):

        answer = ask_question(
            client=client,
            embedding_model=embedding_model,
            question=state["question"]
        )

        return {"answer": answer}

    # Nœud 3 : création réelle d'un ticket
    def ticket_node(state):

        ticket = create_ticket(
            description=state["question"]
        )

        return {
            "answer": (
                "Votre ticket a été créé avec succès.\n"
                f"Référence : {ticket['id']}\n"
                f"Description : {ticket['description']}\n"
                f"Statut : {ticket['status']}"
            )
        }

    # Nœud 4 : demande hors périmètre
    def out_of_scope_node(state):

        return {
            "answer": (
                "Je peux uniquement traiter les demandes "
                "concernant TechMaintenance."
            )
        }

    # Nœud 5 : intention non reconnue
    def unknown_node(state):

        return {
            "answer": "Veuillez reformuler votre demande."
        }

    # Sélection du parcours
    def route_request(state):

        return state["intent"]

    # Création du graphe
    graph = StateGraph(AgentState)

    graph.add_node("classify", classify_node)
    graph.add_node("rag", rag_node)
    graph.add_node("ticket", ticket_node)
    graph.add_node("out_of_scope", out_of_scope_node)
    graph.add_node("unknown", unknown_node)

    graph.add_edge(START, "classify")

    graph.add_conditional_edges(
        "classify",
        route_request,
        {
            "RAG": "rag",
            "TICKET": "ticket",
            "OUT_OF_SCOPE": "out_of_scope",
            "UNKNOWN": "unknown"
        }
    )

    graph.add_edge("rag", END)
    graph.add_edge("ticket", END)
    graph.add_edge("out_of_scope", END)
    graph.add_edge("unknown", END)

    return graph.compile()


# Test du workflow
if __name__ == "__main__":

    routing_model = create_routing_model()
    client = create_llm_client()

    print("Chargement du modèle d'embedding...")
    embedding_model = load_embedding_model()

    agent = build_agent_graph(
        routing_model,
        client,
        embedding_model
    )

    questions = [
        "Quel est le délai d'une intervention urgente ?",
        "Crée-moi un ticket pour une panne électrique.",
        "Quelle est la capitale du Japon ?"
    ]

    for question in questions:

        result = agent.invoke({
            "question": question
        })

        print(f"\nQuestion : {question}")
        print(f"Intention : {result['intent']}")
        print(f"Assistant : {result['answer']}")