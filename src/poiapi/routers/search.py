from fastapi import APIRouter, Query, Response
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from poiapi.ln import ln

router = APIRouter(prefix="/search")

@router.get("/poi_by_id")
async def poi_by_id(ident: int = Query(alias="id")):
    """
    PoI search by id endpoint. Returns a 200 response with the PoI if the search was successful, or 
    a 4xx with an error message.
    """
    result = ln.search_poi_by_id(ident)

    result_json = jsonable_encoder(result)

    if result is None:
        return JSONResponse(result_json,404)
    else:
        return JSONResponse(result_json,200)

@router.get("/zone_by_id")
async def zone_by_id(ident: int = Query(alias="id")):
    """
    Zone search by id endpoint. Returns a 200 response with the zone if the search was successful, or 
    a 4xx with an error message.
    """
    result = ln.search_zone_by_id(ident)

    result_json = jsonable_encoder(result)

    if result is None:
        return JSONResponse(result_json,404)
    else:
        return JSONResponse(result_json,200)

@router.get("/zone_by_name")
async def zone_by_name(query:str):
    """
    Zone search by name endpoint. Returns a 200 response with the zone if the search was successful, or 
    a 4xx with an error message.
    """
    result = ln.search_zone_by_name(query)

    result_json = jsonable_encoder(result)

    if not result:
        return JSONResponse(result_json,404)
    else:
        return JSONResponse(result_json,200)

@router.get("/poi_by_zone")
async def poi_by_zone(zone_id: int):
    """
    PoI search by zone endpoint. Returns a 200 response with the PoI if the search was successful, or 
    a 4xx with an error message.
    """
    result = ln.search_poi_by_zone(zone_id)

    result_json = jsonable_encoder(result)

    if result is None:
        return JSONResponse(result_json,404)
    else:
        return JSONResponse(result_json,200)

