# Enterprise AI Agent

Assistant IA documentaire et métier destiné aux entreprises,
basé sur une architecture RAG et un workflow agentique.

## Contexte métier

Le projet repose sur TechMaintenance, une entreprise fictive
spécialisée dans la maintenance industrielle.

L'objectif est de faciliter l'accès aux connaissances internes
et d'automatiser certaines actions métier.

## Fonctionnalités

- Chargement de documents TXT et PDF.
- Découpage et vectorisation des documents.
- Recherche sémantique avec ChromaDB.
- Indexation incrémentale basée sur le hashing.
- Génération de réponses avec un LLM via Groq.
- Traçabilité des sources documentaires.
- Classification des intentions avec LangChain.
- Orchestration des workflows avec LangGraph.
- Création et consultation des tickets dans SQLite.
- Interface web Streamlit.
- Tests unitaires et évaluation du retrieval.

## Stack technique

| Composant | Technologie |
|---|---|
| Langage | Python 3.11 |
| LLM | Groq |
| Embeddings | FastEmbed / Multilingual MiniLM |
| Base vectorielle | ChromaDB |
| Orchestration | LangChain, LangGraph |
| Extraction PDF | PyMuPDF |
| Base métier | SQLite |
| Interface web | Streamlit |
| Tests | Pytest |

## Architecture

```mermaid
flowchart TD
    A[Utilisateur] --> B[Streamlit / CLI]
    B --> C[LangGraph]
    C --> D[Classification via LangChain et LLM]
    D -->|RAG| E[RAG Service]
    D -->|TICKET| F[Ticket Service]
    D -->|Hors périmètre| G[Message de refus]
    E --> H[FastEmbed et ChromaDB]
    H --> I[Contexte documentaire]
    I --> J[LLM via Groq]
    F --> K[SQLite]
    J --> L[Réponse avec sources]
    K --> M[Confirmation du ticket]
```

## Installation

Cloner le projet :

```bash
git clone https://github.com/zied-guendil/enterprise-ai-agent.git
cd enterprise-ai-agent
```

Créer un environnement virtuel sous Windows :

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Configuration

Créer un fichier `.env` à la racine du projet :

```env
GROQ_API_KEY=votre_cle_api
GROQ_MODEL=openai/gpt-oss-20b
```

Adapter le modèle à ceux disponibles sur votre compte Groq.

Ne jamais publier le fichier `.env` ni les clés API.

## Indexation documentaire

Les documents fictifs sont disponibles dans `data/documents/`.

```bash
python app/indexing.py
```

Le modèle d'embedding peut être téléchargé automatiquement
lors du premier lancement.

## Lancement de l'application

Interface web :

```bash
python -m streamlit run app/rag_ihm.py
```

Adresse locale : http://localhost:8501

Interface console :

```bash
python app/main.py
```

## Exemples d'utilisation

### Recherche documentaire

- Quelle est la durée du contrat de maintenance ?
- Quel est le délai d'une intervention urgente ?
- Quels sont les équipements de protection obligatoires ?

### Action métier

- Crée-moi un ticket pour une fuite hydraulique.

## Tests

```bash
python -m pytest -q
```

Résultat obtenu : 15 tests unitaires réussis.

## Évaluation du retrieval

```bash
python app/evaluate_rag.py
```

Résultats de l'évaluation initiale sur cinq questions :

| Métrique | Résultat |
|---|---:|
| Mean Precision@5 | 0.24 |
| Mean Recall@5 | 1.00 |
| MRR | 0.90 |



## Auteur

Zied Guendil

Développeur Full Stack Senior — IA générative & Agentic AI.
Docteur en intelligence artificielle et Machine Learning.

## Version

v0.1.0 — MVP fonctionnel en environnement local.