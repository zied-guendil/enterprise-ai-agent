import re


def extract_cited_ids(answer):

    cited_ids = re.findall(r"\[S([1-9]\d*)\]", answer)

    return list(dict.fromkeys(cited_ids))


def resolve_sources(cited_ids, results):

    sources = []
    invalid_sources = []

    for cited_id in cited_ids:

        index = int(cited_id) - 1

        if 0 <= index < len(results):

            metadata = results[index]["metadata"]

            source = metadata.get(
                "source", "Source inconnue"
            )

            page = metadata.get("page", 0)

            source_text = f"[S{cited_id}] {source}"

            if page > 0:
                source_text += f" | Page : {page}"

            sources.append(source_text)

        else:
            invalid_sources.append(f"[S{cited_id}]")

    return sources, invalid_sources


def enrich_answer_with_sources(answer, results):

    cited_ids = extract_cited_ids(answer)

    sources, invalid_sources = resolve_sources(
        cited_ids, results
    )

    if sources:
        answer += "\n\n--- Sources documentaires citées ---"
        answer += "\n" + "\n".join(sources)

    if invalid_sources:
        answer += "\n\nAttention : références invalides : "
        answer += ", ".join(invalid_sources)

    return answer