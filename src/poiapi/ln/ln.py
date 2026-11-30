from poiapi.persist import handler
from poiapi.models import models
import json

def search_poi_by_id(ident:int) -> models.PoI|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_poi_by_id(ident)

    return result_obj

def search_poi_by_zone(zone_name: str) -> list[models.PoI]|None:
    # search the zone
    zones = handler.search_zone_by_name(zone_name)
    
    # search for the pois, and join the lists
    pois: list[models.PoI] = []
    for zone in zones:
        for poi in handler.search_poi_by_zone(zone):
            if not poi in pois:
                pois.append(poi)

    if not pois:
        return None

    return pois

def search_zone_by_id(ident:int) -> models.Zone|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    result_obj = handler.get_zone_by_id(ident)

    return result_obj
