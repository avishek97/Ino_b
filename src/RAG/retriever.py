from src.vector_store import get_vector_store
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever

load_dotenv(dotenv_path='/uat.env')

def get_retriever(user_id: int):
    result = get_vector_store().as_retriever(
        search_type="similarity",
        search_kwargs = {
            "k":5,
            "filter": {
                "user_id": user_id
            }
        }
    )
    return result

def bm25(user_id: int):
    result = get_vector_store().get(where={"user_id": user_id}, include=["documents", 'metadatas'])

    documents = [
        Document(
            page_content=document,
            metadata=metadata
        )
        for document, metadata in zip(result['documents'], result['metadatas'])
    ]

    bm25_doc = BM25Retriever.from_documents(documents, k=5)

    return bm25_doc

def get_retriever_result(query: str, userId: int):
    similarity_doc  = get_retriever(userId).invoke(query)
    bm25_doc = bm25(userId).invoke(query)

    combine_doc = similarity_doc + bm25_doc

    unique_doc = {}

    for doc in combine_doc:
        chunk_id = doc.metadata.get('id')

        if chunk_id:
            unique_doc[chunk_id] = doc
        else:
            unique_doc[doc.page_content] = doc
        
    return list(unique_doc.values())[:5]


