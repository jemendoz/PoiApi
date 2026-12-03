from poiapi.persist import handler
from poiapi.models import models, inputs
import json

def search_poi_by_id(ident:int) -> models.PoI|None:
    """
    Search a PoI by its id. Returns the PoI, or None if no such PoI exists
    """
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_poi_by_id(ident)
    return result_obj

def search_zone_by_id(ident:int) -> models.Zone|None:
    """
    Search a zone by its id. Returns the zone, or None if no such zone exists
    """
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_zone_by_id(ident)
    return result_obj

def search_zone_by_name(query:str) -> list[models.Zone]:
    """
    Search zones by a query in its name. Returns a list of zones that match the query. The list
    may be empty.
    """
    return handler.search_zone_by_name(query)

def search_poi_by_zone(zone_id: int) -> list[models.PoI]|None:
    """
    Search PoI by its zone. Takes the zone id, and returns all PoIs in the zone, or None if the zone
    with that id doesn't exist.
    """
    # search the zone
    zone = handler.get_zone_by_id(zone_id)

    if not zone:
        return None
    
    pois = handler.search_poi_by_zone(zone)

    if not pois:
        return None

    return pois

def create_poi(poi: inputs.InputPoI) -> tuple[int,models.PoI|str]:
    """
    Create a new PoI with the data of the InputPoI. Returns a tuple with the response code and
    the created PoI, or the error message.
    """
    if not poi.tipo in ["fuente","buzon","contenedor"]:
        return (400,"Tipo del PoI no válido")
    
    if poi.coordenadas.latitud < -90 or poi.coordenadas.latitud > 90 \
            or poi.coordenadas.longitud < -180 or poi.coordenadas.longitud > 180:
        return (400,"Coordenadas no válidas")

    poi_id = handler.create_poi(poi)
    inserted_poi = handler.get_poi_by_id(poi_id)
    assert not inserted_poi is None
    return (200, inserted_poi)
