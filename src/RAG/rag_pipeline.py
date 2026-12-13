from src.RAG.retriever import get_retriever
from src.RAG.generator import generator
from src.vector_store import get_vector_store

class RagPipeline:
    def __init__(self, user_id):
        self.retriever = get_retriever(user_id)
    def invoke(self, query:str) -> dict:
        docs = self.retriever.invoke(query)
        context = [
            doc.page_content
            for doc in docs
        ]

        answer = generator(query, context)

        return {
            "query": query,
            "context": context,
            "answer": answer
        }

# for testing purpose
# if __name__=='__main__':
#     rag = RagPipeline(user_id=1)
#     result = rag.invoke("what is pollination?")
#     print("Query: ", result['query'])
#     print("Answer: ", result['answer'])



