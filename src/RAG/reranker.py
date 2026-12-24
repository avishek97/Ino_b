from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_document(query, documents, top_k):
    pairs = [
        [query, doc.page_content]
        for doc in documents
    ]

    scores = reranker.predict(pairs)

    results = list(zip(documents, scores))
    results.sort(key=lambda x:x[1], reverse=True)

    return [
        {
            "document": doc,
            "score": float(score)
        }
        for doc, score in results[:top_k]
    ]