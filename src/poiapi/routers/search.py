from fastapi import APIRouter, Query
from poiapi.ln import ln

router = APIRouter(prefix="/search")

@router.get("/poi")
async def poi_by_id(ident: int = Query(alias="id")):
    result = ln.search_poi_by_id(ident)
    return str(result)

@router.get("/zone")
async def zone_by_id(ident: int = Query(alias="id")):
    result = ln.search_zone_by_id(ident)
    return str(result)
