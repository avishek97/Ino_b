from src.vector_store import get_vector_store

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