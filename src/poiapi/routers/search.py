from fastapi import APIRouter, Query
from poiapi.ln import ln

router = APIRouter(prefix="/search")

@router.get("/test")
async def test():
    return "TEST"

@router.get("/")
async def search_by_id(ident: int = Query(alias="id")):
    result = ln.search_poi_by_id(ident)
    return str(result)
