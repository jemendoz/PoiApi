"""
Models for internal data and responses.
"""
from pydantic import BaseModel, Field

class Coordenada(BaseModel):
    ident: int = Field(serialization_alias="id")
    latitud: float
    longitud: float

class Poligonal(BaseModel):
    ident: int = Field(serialization_alias="id")
    cerrada: bool

class PoI(BaseModel):
    ident: int = Field(serialization_alias="id")
    nombre: str|None
    coords: Coordenada

class Fuente(PoI):
    potable: bool

class Contenedor(PoI):
    acepta: list[str]

class ZoneType(BaseModel):
    nombre: str

class Zone(BaseModel):
    ident: int = Field(serialization_alias="id")
    nombre: str
    envolvente: Poligonal|None
    tipo: ZoneType
