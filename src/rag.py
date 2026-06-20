from langchain_community.document_loaders import (
    TextLoader,
    PyPDFLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

import os


def build_vector_store():

    
    documents = []

    docs_folder = "docs"

    for file in os.listdir(docs_folder):

        path = os.path.join(
            docs_folder,
            file
        )

        if file.endswith(".txt"):
            loader = TextLoader(path)

            documents.extend(
                loader.load()
            )

        elif file.endswith(".pdf"):
            loader = PyPDFLoader(path)

            documents.extend(
                loader.load()
            )
        # elif file.endswith(".pdf"):
        #     loader = PyPDFLoader(path)
        #
        #     documents.extend(
        #         loader.load()
        #     )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(
        documents
    )

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return vectorstore
def retrieve_documents(query):

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )

    results = vectorstore.similarity_search(
        query,
        k=1
    )

    return results
