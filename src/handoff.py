def generate_handoff_summary(persona, query, docs):

    sources = []

    for doc in docs:
        if "source" in doc.metadata:
            sources.append(doc.metadata["source"])

    return f"""
HUMAN HANDOFF SUMMARY

Persona: {persona}

Customer Query:
{query}

Documents Used:
{sources}

Recommendation:
Escalate to human support agent.
"""