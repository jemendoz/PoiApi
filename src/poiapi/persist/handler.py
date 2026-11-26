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
    row = res.fetchone()
    if not row:
        return None
    return models.PoI(ident=int(row[0]), nombre=row[1], latitud=float(row[2]), longitud=float(row[3]))
