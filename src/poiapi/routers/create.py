from fastapi import APIRouter, Query, Response
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from poiapi.ln import ln
from poiapi.models import models, inputs

router = APIRouter(prefix="/create")

@router.post("/poi")
async def create_poi(poi: inputs.InputPoI):
    """
    PoI creation endpoint. Returns a 200 response with the PoI if the creation was successful, or 
    a 4xx with an error message
    """
    response: tuple[int,models.PoI|str] = ln.create_poi(poi)

    if type(response[1]) == models.PoI:
        result_json = jsonable_encoder(response[1])
        return JSONResponse(result_json, response[0])
    else:
        result_json = jsonable_encoder({"message":response[1]})
        return JSONResponse(result_json, response[0])


