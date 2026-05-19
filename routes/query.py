from fastapi import APIRouter, Depends, HTTPException, status

from schemas import QueryRequest, QueryResponse
from services.ollama_service import get_ollama_response
from dependencies import get_current_user

router = APIRouter(prefix="/query", tags=["Query"])


@router.post("/", response_model=QueryResponse)
def query(
    request: QueryRequest,
    current_user = Depends(get_current_user)
):
    response, error = get_ollama_response(request.query)
    if error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=error
        )
    return {"response": response}