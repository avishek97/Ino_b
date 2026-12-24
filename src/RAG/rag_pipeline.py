from src.RAG.retriever import get_retriever_result
from src.RAG.generator import generator
from src.RAG.reranker import rerank_document

class RagPipeline:
    top_k=5
    def __init__(self, user_id):
        self.userId = user_id
    def invoke(self, query:str) -> dict:
        docs = get_retriever_result(query, self.userId)
        reranked_doc = rerank_document(query, docs, top_k=self.top_k)
        context = [
            doc["document"].page_content
            for doc in reranked_doc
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



