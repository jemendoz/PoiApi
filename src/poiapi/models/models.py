from pydantic import BaseModel

class Coordenada(BaseModel):
    ident: int
    latitud: float
    longitud: float

class Poligonal(BaseModel):
    ident: int
    cerrada: bool

class PoI(BaseModel):
    ident: int
    nombre: str|None
    coords: Coordenada

class Fuente(PoI):
    potable: bool

class Contenedor(PoI):
    acepta: list[str]
