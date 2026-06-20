from src.persona import detect_persona
from src.rag import retrieve_documents
from src.response_generator import generate_response
from src.escalation import should_escalate
from src.handoff import generate_handoff_summary

print("APP STARTED")

query = input("Enter your query: ")

persona = detect_persona(query)

docs = retrieve_documents(query)

context = "\n".join(
    [doc.page_content for doc in docs]
)

response = generate_response(
    query,
    context,
    persona
)

escalate = should_escalate(
    query,
    docs
)

print("\nDetected Persona:")
print(persona)

print("\nRetrieved Sources:")

for doc in docs:
    print(
        doc.metadata.get(
            "source",
            "Unknown"
        )
    )

print("\nResponse:")
print(response)

print("\nEscalation Status:")
print(escalate)

if escalate:

    summary = generate_handoff_summary(
        persona,
        query,
        docs
    )

    print("\nHuman Handoff Summary:")
    print(summary)