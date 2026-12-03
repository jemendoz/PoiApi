from poiapi.persist import handler
from poiapi.models import models, inputs
import json

def search_poi_by_id(ident:int) -> models.PoI|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_poi_by_id(ident)
    return result_obj

def search_zone_by_id(ident:int) -> models.Zone|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_zone_by_id(ident)
    return result_obj

def search_zone_by_name(query:str) -> list[models.Zone]|None:
    return handler.search_zone_by_name(query)

def search_poi_by_zone(zone_id: int) -> list[models.PoI]|None:
    # search the zone
    zone = handler.get_zone_by_id(zone_id)

    if not zone:
        return None
    
    pois = handler.search_poi_by_zone(zone)

    if not pois:
        return None

    return pois

def create_poi(poi: inputs.InputPoI) -> tuple[int,models.PoI|str]:
    if not poi.tipo in ["fuente","buzon","contenedor"]:
        return (400,"Tipo del PoI no válido")
    
    if poi.coordenadas.latitud < -90 or poi.coordenadas.latitud > 90 \
            or poi.coordenadas.longitud < -180 or poi.coordenadas.longitud > 180:
        return (400,"Coordenadas no válidas")

    poi_id = handler.create_poi(poi)
    inserted_poi = handler.get_poi_by_id(poi_id)
    assert not inserted_poi is None
    return (200, inserted_poi)
