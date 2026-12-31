def build_context(results):

    context_parts = []

    for index, result in enumerate(results, start=1):

        metadata = result["metadata"]

        source = metadata.get("source", "Source inconnue")
        page = metadata.get("page", 0)

        source_label = f"[S{index}] Source : {source}"

        if page > 0:
            source_label += f" | Page : {page}"

        context_parts.append(
            f"{source_label}\n{result['text']}"
        )

    return "\n\n".join(context_parts)


def build_system_prompt(context):

    return f"""
Tu es un assistant professionnel de TechMaintenance.

Utilise uniquement le contexte documentaire suivant :

{context}

Respecte les règles suivantes :

- Réponds précisément à la question en français.
- Utilise uniquement les informations présentes dans le contexte.
- Cite les références documentaires qui justifient chaque information.
- Utilise le format [S1], [S2], etc.
- Si plusieurs sources sont nécessaires, cite-les séparément.
- Ne cite pas les sources non pertinentes.
- Si la réponse est absente du contexte, indique-le clairement.
- Si aucune information ne permet de répondre, ne cite aucune source.
- N'invente jamais d'informations ni de références.
"""