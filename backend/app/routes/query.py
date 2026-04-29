from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class QueryRequest(BaseModel):
    rulebook_id: str
    question: str


class QueryResponse(BaseModel):
    answer: str
    citations: list[dict]


@router.post("/query", response_model=QueryResponse, status_code=501)
async def query(request: QueryRequest):
    # Week 1: retrieve chunks, generate answer, validate citations
    raise NotImplementedError
