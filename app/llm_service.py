from groq import Groq

from config import GROQ_MODEL


# Initialiser le client Groq
def create_llm_client():

    return Groq()


# Générer une réponse avec le LLM
def generate_answer(client, system_prompt, question,
                    model=GROQ_MODEL):

    response = client.chat.completions.create(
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

    return response.choices[0].message.content or ""