from fastapi import APIRouter
from src.api.v1.schemas.query_schema import QueryRequest, QueryResponse
from src.api.v1.services.query_services import query_documents

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
def query_endpoint(request: QueryRequest):
    # service = Services()
    # return service.get_response(request)
    results = query_documents(request.query, 5)
    return QueryResponse(query=request.query, results=results)