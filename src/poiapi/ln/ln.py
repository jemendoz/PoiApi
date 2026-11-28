from poiapi.persist import handler
from poiapi.models import models

def search_poi_by_id(ident:int) -> models.PoI|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None

    return handler.get_poi_by_id(ident)

def search_zone_by_id(ident:int) -> models.Zone|None:
    #ident check
    try:
        ident = int(ident)
    except ValueError:
        return None
    
    return handler.get_zone_by_id(ident)
