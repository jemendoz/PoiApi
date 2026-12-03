from pydantic.v1.errors import NoneIsAllowedError
import sqlite3
from poiapi.models import models, inputs

def _get_connection() -> tuple[sqlite3.Connection, sqlite3.Cursor]:
    """
    Create a connection and cursos to the database, and return them
    """
    con: sqlite3.Connection = sqlite3.connect("data/database.db")
    cur: sqlite3.Cursor = con.cursor()
    return con,cur

def create_database() -> None:
    """
    Runs the database creation script
    """
    con, cur = _get_connection()
    with open("scripts/commands.sql","r") as script:
        commands = script.read()
    cur.executescript(commands)
    cur.close()
    con.close()

def dummy_data_load() -> None:
    """
    Load dummy data from script
    """
    con, cur = _get_connection()
    with open("scripts/dummy.sql","r") as script:
        commands = script.read()
    cur.executescript(commands)
    cur.close()
    con.close()

def get_coordenada_by_id(ident:int) -> models.Coordenada|None:
    """
    Retrieve coordinate by it's id.
    """
    con, cur = _get_connection()
    res = cur.execute(f"SELECT * FROM coordenadas WHERE id={ident}")
    coord_data = res.fetchone()
    cur.close()
    con.close()
    return models.Coordenada(
            ident=coord_data[0],
            latitud=coord_data[1],
            longitud=coord_data[2]
            )

def get_poligonal_by_id(ident:int) -> models.Poligonal|None:
    """
    Retrieve poligonal by it's id
    """
    con, cur = _get_connection()
    res = cur.execute(f"SELECT * FROM poligonales WHERE id={ident}")
    polig_data = res.fetchone()
    cur.close()
    con.close()
    return models.Poligonal(
            ident=polig_data[0],
            cerrada=polig_data[1]
            )


def get_poi_by_id(ident: int) -> models.PoI|None:
    """
    Retrieve a PoI by its id
    """
    con, cur = _get_connection()
    res = cur.execute(f"SELECT * FROM pois WHERE id={ident}")
    poi_data = res.fetchone()
    if not poi_data:
        return None
    coords = get_coordenada_by_id(poi_data[2])
    if not coords:
        return None
    cur.close()
    con.close()
    return models.PoI(
            ident=int(poi_data[0]), \
            nombre=poi_data[1], \
            coords=coords
            )

def get_zone_by_id(ident:int) -> models.Zone|None:
    """
    Retrieve a zone by its id
    """
    con, cur = _get_connection()
    res = cur.execute(f"SELECT * FROM zonas WHERE id={ident}")
    zone_data = res.fetchone()
    if not zone_data:
        return None
    zonetype = models.ZoneType(nombre=zone_data[2])
    if not zone_data[3]:
        envolvente = None
    else:
        envolvente = get_poligonal_by_id(zone_data[3])
    cur.close()
    con.close()
    return models.Zone(
            ident=ident,
            nombre=zone_data[1],
            tipo=zonetype,
            envolvente=envolvente
            )

def search_zone_by_name(name: str) -> list[models.Zone]:
    """
    Retrieve every zone whose's name contains the specified name
    """
    con, cur = _get_connection()
    res = cur.execute(f"SELECT * FROM zonas WHERE instr(lower(nombre), lower('{name}'))")
    res_list = []
    for data in res.fetchall():
        if not data[3]:
            envolvente = None
        else:
            envolvente = get_poligonal_by_id(data[3])

        res_list.append(models.Zone(
            ident=int(data[0]),
            nombre=data[1],
            envolvente=envolvente,
            tipo=models.ZoneType(nombre=data[2])))
    cur.close()
    con.close()
    return res_list

def search_poi_by_zone(zone: models.Zone) -> list[models.PoI]:
    """
    Retrieve all PoIs on a certain zone
    """
    con, cur = _get_connection()
    res = cur.execute(f"""
    SELECT P.id, P.nombre, P.coordenadas
    FROM pois as P
    JOIN poi_zonas as PZ ON PZ.id_poi = P.id
    JOIN zonas as Z ON PZ.id_zona = Z.id
    WHERE Z.id = {zone.ident}
    """)
    res_list = []
    for data in res.fetchall():
        coordenadas = get_coordenada_by_id(int(data[2]))
        assert not coordenadas is None # campo not null :P
        res_list.append(models.PoI(
            ident=int(data[0]),
            nombre=data[1],
            coords=coordenadas))
    cur.close()
    con.close()
    return res_list

def create_coords(coords: inputs.InputCoord) -> int:
    """
    Insert new coordinates into database, and return its id
    """
    con, cur = _get_connection()
    cur.execute(f"""
    INSERT INTO coordenadas (latitud, longitud)
    VALUES ({coords.latitud}, {coords.longitud})
    """)
    res = cur.execute("SELECT last_insert_rowid()")
    return_id = res.fetchone()[0]
    con.commit()
    cur.close()
    con.close()
    return return_id

def create_poi(poi: inputs.InputPoI) -> int:
    """
    Insert new PoI into database, and return its id
    """
    con, cur = _get_connection()
    coords_id = create_coords(poi.coordenadas)
    cur.execute(f"""
    INSERT INTO pois (nombre, coordenadas)
    VALUES ('{poi.nombre}', {coords_id})
    """)
    res = cur.execute("SELECT last_insert_rowid()")
    return_id = res.fetchone()[0]
    con.commit()
    cur.close()
    con.close()
    return return_id

