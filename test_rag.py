from src.rag import (
    build_vector_store,
    retrieve_documents
)

build_vector_store()

docs = retrieve_documents(
    "password reset issue"
)

for doc in docs:
    print(doc.page_content)
    print("-" * 50)