from fastapi import APIRouter, UploadFile

router = APIRouter()


@router.post("/upload", status_code=501)
async def upload(file: UploadFile):
    # Week 1: hash file, ingest if new, return rulebook id
    raise NotImplementedError
