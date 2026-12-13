from src.RAG.rag_pipeline import RagPipeline


def ask_controller(userQuery):
    rag = RagPipeline(userQuery.userId)
    result =  rag.invoke(userQuery.query)
    return result["answer"]