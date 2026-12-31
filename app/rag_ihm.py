import streamlit as st

from dotenv import load_dotenv

from embeddings import load_embedding_model
from llm_service import create_llm_client
from ticket_service import list_tickets
from document_service import list_indexed_documents

from agent_service import (
    create_routing_model,
    build_agent_graph
)


# ==================================================
# Configuration de la page
# ==================================================

st.set_page_config(
    page_title="TechMaintenance - Enterprise AI Agent",
    page_icon="🤖",
    layout="wide"
)


# ==================================================
# Initialisation de l'agent
# ==================================================

def initialize_agent():

    load_dotenv()

    client = create_llm_client()
    routing_model = create_routing_model()
    embedding_model = load_embedding_model()

    return build_agent_graph(
        routing_model=routing_model,
        client=client,
        embedding_model=embedding_model
    )


# Initialiser l'historique de conversation
if "messages" not in st.session_state:

    st.session_state.messages = []


# ==================================================
# Menu de navigation
# ==================================================

with st.sidebar:

    st.header("Enterprise AI Agent")

    page = st.radio(
        "Navigation",
        [
            "Assistant IA",
            "Tickets d'intervention",
            "Base documentaire"
        ]
    )


# ==================================================
# PAGE 1 : Assistant IA
# ==================================================

if page == "Assistant IA":

    st.title("🤖 TechMaintenance")
    st.caption("Assistant documentaire et métier")

    # Initialiser l'agent une fois par session
    if "agent" not in st.session_state:

        with st.spinner("Initialisation de l'assistant IA..."):

            st.session_state.agent = initialize_agent()

    st.sidebar.success("Agent opérationnel")

    # Effacer l'historique
    if st.sidebar.button("Effacer la conversation"):

        st.session_state.messages = []

    # Afficher l'historique
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            if "intent" in message:

                st.caption(
                    f"Intention : {message['intent']}"
                )

            if message.get("intent") == "TICKET":

                st.text(message["content"])

            else:

                st.markdown(message["content"])

    # Saisie utilisateur
    question = st.chat_input(
        "Posez votre question ou demandez une intervention..."
    )

    if question:

        # Enregistrer la question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # Afficher la question
        with st.chat_message("user"):

            st.markdown(question)

        # Exécuter le workflow agentique
        with st.chat_message("assistant"):

            with st.spinner("Traitement de votre demande..."):

                result = st.session_state.agent.invoke({
                    "question": question
                })

            answer = result["answer"]
            intent = result["intent"]

            st.caption(f"Intention : {intent}")

            if intent == "TICKET":

                st.text(answer)

            else:

                st.markdown(answer)

        # Enregistrer la réponse
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "intent": intent
        })


# ==================================================
# PAGE 2 : Tickets d'intervention
# ==================================================

elif page == "Tickets d'intervention":

    st.title("Tickets d'intervention")

    # Récupérer les tickets depuis SQLite
    tickets = list_tickets()

    # Calculer les indicateurs
    open_tickets = sum(
        1 for ticket in tickets
        if ticket["status"] == "OPEN"
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Total des tickets",
        len(tickets)
    )

    col2.metric(
        "Tickets ouverts",
        open_tickets
    )

    # Afficher les tickets
    st.subheader("Liste des tickets")

    if tickets:

        st.dataframe(
            tickets,
            hide_index=True,
            width="stretch"
        )

    else:

        st.info("Aucun ticket enregistré.")


# ==================================================
# PAGE 3 : Base documentaire
# ==================================================

elif page == "Base documentaire":

    st.title("Base documentaire")

    # Récupérer les documents indexés dans ChromaDB
    documents = list_indexed_documents()

    # Calculer le nombre total de chunks
    total_chunks = sum(
        document["chunks"]
        for document in documents
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Documents indexés",
        len(documents)
    )

    col2.metric(
        "Chunks indexés",
        total_chunks
    )

    # Afficher la liste des documents
    st.subheader("Documents disponibles")

    if documents:

        st.dataframe(
            documents,
            hide_index=True,
            width="stretch"
        )

    else:

        st.info("Aucun document indexé.")