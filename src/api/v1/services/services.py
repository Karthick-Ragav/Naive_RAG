from src.core.db import get_vector_store

class Services:
    def get_response(self, request):
        vector_store = get_vector_store()
        docs = vector_store.similarity_search(request.query, k=5)

        return{
            "query": request.query,
            "results":[
                {
                "content": doc.page_content,
                "metadata": doc.metadata
                }
                for doc in docs

            ]
        }