from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

def get_vector_store():
    vector = Chroma(
        persist_directory='./chroma_db',
        embedding_function=embeddings,
        collection_name='multimodal_rag'
    )
    return vector

def vector_store(documents):
    vector = get_vector_store()
    store=vector.add_documents(
        documents=documents,
        persist_directory = './chroma_db',
        embeddings=embeddings,
        collection_name='multimodal_rag'
    )
    return store