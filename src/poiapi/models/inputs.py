"""
Models for the user input via POST requests.
"""

from pydantic import BaseModel
from typing import LiteralString

class InputCoord(BaseModel):
    latitud: float
    longitud: float

class InputPoI(BaseModel):
    nombre: str
    tipo: str
    coordenadas: InputCoord
