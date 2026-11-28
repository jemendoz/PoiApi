import sqlite3
from poiapi.models import models

def create_database() -> None:
    """
    Runs the database creation script
    """
    con: sqlite3.Connection = sqlite3.connect("data/database.db")
    cur: sqlite3.Cursor = con.cursor()
    with open("scripts/commands.sql","r") as script:
        commands = script.read()
    cur.executescript(commands)
    cur.close()
    con.close()

def get_poi_by_id(ident: int) -> models.PoI|None:
    """
    Retrieve a PoI by its id
    """
    con: sqlite3.Connection = sqlite3.connect("data/database.db")
    cur: sqlite3.Cursor = con.cursor()
    res = cur.execute(f"SELECT * FROM pois WHERE id={ident}")
    poi_data = res.fetchone()
    if not poi_data:
        return None
    coords_id = int(poi_data[2])
    res = cur.execute(f"SELECT latitud,longitud FROM coordenadas WHERE id={coords_id}")
    coord_data = res.fetchone()
    return models.PoI(
            ident=int(poi_data[0]), \
            nombre=poi_data[1], \
            coords=models.Coordenada( \
                ident=coords_id, \
                latitud=float(coord_data[0]), \
                longitud=float(coord_data[1])
                )
            )
